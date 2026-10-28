"""Serialized full XeLaTeX/BibTeX builds and source-scoped protection checks."""
import s34_task as t
import subprocess,time,json,re,csv,shutil,difflib,sys
from pathlib import Path
from pypdf import PdfReader
def build(mode):
    directory=t.L if mode=='formal' else t.A/'remote_build'
    if mode=='formal':
        deadline=time.monotonic()+480
        while True:
            r=subprocess.run(['powershell','-NoProfile','-Command',"@(Get-Process latexmk,xelatex,xdvipdfmx -ErrorAction SilentlyContinue).Count"],capture_output=True,text=True)
            if r.stdout.strip()=='0':break
            if time.monotonic()>deadline:raise RuntimeError('Other compiler active; no concurrent build started')
            time.sleep(6)
        pdf=directory/'main_elsevier.pdf'
        r=subprocess.run(['powershell','-NoProfile','-Command',"try{$f=[System.IO.File]::Open('"+str(pdf)+"',[System.IO.FileMode]::Open,[System.IO.FileAccess]::ReadWrite,[System.IO.FileShare]::None);$f.Dispose();exit 0}catch{exit 1}"],capture_output=True)
        if r.returncode:raise RuntimeError('PDF_READER_LOCKED: owner must close formal PDF')
    flags=['-no-pdf','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex']
    cmds=[['xelatex',*flags],['bibtex','main_elsevier'],['xelatex',*flags],['xelatex',*flags],['latexmk','-xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex']]
    results=[]
    for n,cmd in enumerate(cmds,1):
        with (t.A/f'{mode}_command_{n}.log').open('wb') as f:r=subprocess.run(cmd,cwd=directory,stdout=f,stderr=subprocess.STDOUT)
        results.append({'command':cmd,'exit_code':r.returncode})
        if r.returncode:
            t.js('BUILD_'+mode+'.json',{'commands':results,'success':False});raise RuntimeError(mode+' compile failed at command '+str(n))
    log=(directory/'main_elsevier.log').read_text(encoding='utf-8',errors='replace')
    patterns={'fatal':r'(?im)^!|Fatal error|Emergency stop','undefined_citations':r'(?im)^.*Citation.*undefined.*$','undefined_references':r'(?im)^.*Reference.*undefined.*$','duplicate_labels':r'(?im)^.*(?:multiply defined|duplicate label).*$','overfull_hbox':r'Overfull \\hbox','underfull_hbox':r'Underfull \\hbox','overfull_vbox':r'Overfull \\vbox','missing_characters':r'Missing character'}
    counts={k:len(re.findall(v,log)) for k,v in patterns.items()}
    reader=PdfReader(directory/'main_elsevier.pdf');aux=(directory/'main_elsevier.aux').read_text(encoding='utf-8');bbl=(directory/'main_elsevier.bbl').read_text(encoding='utf-8')
    first=[]
    for group in re.findall(r'\\citation\{([^}]+)\}',aux):
        for key in group.split(','):
            if key not in first:first.append(key)
    keys=re.findall(r'\\bibitem(?:\[[^]]*\])?\{([^}]+)\}',bbl);assert first==keys and len(keys)==len(set(keys))
    for key in ['Li2022_DomainConstrainedHEA','Zeng2022_ConstrainedHEAInverseDesign']:assert key in keys
    labels=re.findall(r'\\newlabel\{((?:eq:vc_|tab:vc_reference_profiles)[^}]*|tab:vc_reference_profiles)\}.*',aux)
    assert len(labels)==8 and len(labels)==len(set(labels)),labels
    result={'mode':mode,'success':not any(counts[k] for k in ['fatal','undefined_citations','undefined_references','duplicate_labels','missing_characters']),'commands':results,'pages':len(reader.pages),'counts':counts,'citation_keys':len(keys),'first_use_order':True,'new_citation_numbers':{k:keys.index(k)+1 for k in ['Li2022_DomainConstrainedHEA','Zeng2022_ConstrainedHEAInverseDesign']},'s34_labels':labels,'pdf_sha256':t.sha(directory/'main_elsevier.pdf'),'pdf_bytes':(directory/'main_elsevier.pdf').stat().st_size,'temporary_jobname':False}
    t.js('BUILD_'+mode+'.json',result)
    for ext in ['log','aux','blg','bbl']:shutil.copy2(directory/('main_elsevier.'+ext),t.A/(mode+'_BUILD_FULL.'+ext))
    t.write(mode+'_WARNING_LINES.txt','\n'.join(f'{i}: {s}' for i,s in enumerate(log.splitlines(),1) if 'Warning' in s or 'full \\hbox' in s or 'full \\vbox' in s))
    t.write(mode+'_PDF_EXTRACTED.txt','\n\f\n'.join(p.extract_text() or '' for p in reader.pages))
    print(json.dumps(result,ensure_ascii=False))
def render(mode):
    from PIL import Image,ImageDraw
    directory=t.L if mode=='formal' else t.A/'remote_build';reader=PdfReader(directory/'main_elsevier.pdf');dest=reader.named_destinations
    aux=(directory/'main_elsevier.aux').read_text(encoding='utf-8');sections=[]
    for label,tail in re.findall(r'\\newlabel\{([^}]+)\}(.*)',aux):
        if label in ['subsec:vc_prioritization','subsec:laser_validation','tab:vc_reference_profiles'] or label.startswith('eq:vc_'):
            anchor=re.search(r'\}\{([^{}]+)\}\{\}\}',tail)
            if anchor and anchor[1] in dest:sections.append({'label':label,'physical_page':reader.get_destination_page_number(dest[anchor[1]])+1,'aux':tail})
    t.table(mode+'_LABEL_PAGES.csv',sections)
    selected=set()
    for row in sections:selected.update([row['physical_page']-1,row['physical_page'],row['physical_page']+1])
    selected|={len(reader.pages)-2,len(reader.pages)-1,len(reader.pages)};selected={p for p in selected if 1<=p<=len(reader.pages)}
    out=t.A/('pdf_'+mode);out.mkdir(exist_ok=True)
    for n in sorted(selected):subprocess.run(['pdftoppm','-f',str(n),'-l',str(n),'-singlefile','-r','150','-png',str(directory/'main_elsevier.pdf'),str(out/f'page-{n:02d}')],check=True,capture_output=True)
    nums=sorted(selected)
    for start in range(0,len(nums),4):
        sheet=Image.new('RGB',(1600,2240),'#ddd');d=ImageDraw.Draw(sheet)
        for j,n in enumerate(nums[start:start+4]):
            im=Image.open(out/f'page-{n:02d}.png');im.thumbnail((780,1080));x=(j%2)*800+(800-im.width)//2;y=(j//2)*1120+30;sheet.paste(im,(x,y));d.text(((j%2)*800+15,(j//2)*1120+8),f'{mode} physical page {n}',fill='black')
        sheet.save(out/f'contact-{start//4+1}.png')
    print(mode,'rendered',sorted(selected),'labels',sections)
def check():
    old=(t.A/'.local_backups/formal/manuscript/latex/sections/03_materials_methods.tex').read_bytes();new=(t.L/'sections/03_materials_methods.tex').read_bytes()
    oi=old.index(t.START);oj=old.index(t.END);i=new.index(t.START);j=new.index(t.END)
    assert old[:oi]==new[:i] and old[oj:]==new[j:]
    assert new[i:j].decode('utf-8').replace('\r\n','\n').strip()==(t.A/'FINAL_SECTION_3_4.tex').read_text(encoding='utf-8-sig').strip()
    rows=list(csv.DictReader((t.A/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')))
    allowed={'manuscript/latex/sections/03_materials_methods.tex','manuscript/latex/bib/references.bib'}
    for r in rows:
        r['after_sha256']=t.sha(t.ROOT/r['path']);r['unchanged']=r['sha256']==r['after_sha256'];assert r['unchanged'] or r['path'] in allowed,r['path']
    t.table('PROTECTED_AFTER.csv',rows)
    t.write('FORMAL_SECTION_DIFF.patch',''.join(difflib.unified_diff(old.decode('utf-8-sig').splitlines(True),new.decode('utf-8-sig').splitlines(True),fromfile='formal_before/Methods',tofile='formal_after/Methods')))
    baseline=(t.A/'handoff_package/USER_APPROVED_BASELINE_3_4.tex').read_text(encoding='utf-8-sig');final=(t.A/'FINAL_SECTION_3_4.tex').read_text(encoding='utf-8-sig')
    t.write('AUTHOR_BASELINE_DIFF.md','# Departures from author baseline\n\nOnly evidence-backed clarifications: D outside the narrower window (ductility-preserving role); exact source window-deviation clipping/normalization and OOD fallback; numbered perturbation/consensus equations and equation cross-references; full-width booktabs table formatting. Original counts, weights, coefficients, objective formulas, seed and scope retained.\n\n```diff\n'+''.join(difflib.unified_diff(baseline.splitlines(True),final.splitlines(True),fromfile='approved_baseline',tofile='integrated_final'))+'\n```')
    print('Formal other-subsection bytes and protected files verified',len(rows))
if __name__=='__main__':
    {'build':build,'render':render,'check':lambda x:check()}[sys.argv[1]](sys.argv[2] if len(sys.argv)>2 else 'formal')
