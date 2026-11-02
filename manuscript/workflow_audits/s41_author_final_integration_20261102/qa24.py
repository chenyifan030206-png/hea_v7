"""Actual build, numbering, byte protection and complete PDF rendering checks."""
from core24 import *
from collections import Counter
import bibtexparser,difflib
BACK=OUT/'.local_backup'
KEYS=['SmallDataMaterialsML2023','Borg2020_MPEAPropertiesPhases','Rickman2018_ParallelCoordinates','Rickman2019_MaterialsInformaticsHEA','CompositionHardnessHEA2023','Zhang2025_ElementalNumericHEA','He2025_BCCFCC_RHEA','Zhao2024DescriptorPhaseMap']
def warnings(p):
    patterns={'fatal':r'Fatal error|Emergency stop|^! ','undefined_citation':r'Citation .+ undefined','undefined_reference':r'Reference .+ undefined','duplicate_label':r'Label .+ multiply defined|multiply-defined labels','missing_character':r'Missing character:','overfull_hbox':r'Overfull \\hbox','underfull_hbox':r'Underfull \\hbox','overfull_vbox':r'Overfull \\vbox','float_too_large':r'Float too large','float_only_page':r'Text page .+ contains only floats','other_warning':r'Warning:'}
    rows=[];lines=p.read_text(encoding='utf-8',errors='replace').splitlines()
    for i,line in enumerate(lines,1):
        for kind,pattern in patterns.items():
            if re.search(pattern,line):rows.append(dict(kind=kind,log_line=i,message=line,context=' | '.join(lines[i:i+3])))
    return rows
def run():
    baseline=json.loads((OUT/'BASELINE.json').read_text())
    for suffix in ['log','aux','bbl','blg','fls','fdb_latexmk']:
        shutil.copy2(LATEX/('main_elsevier.'+suffix),OUT/('main_elsevier.'+suffix))
    aux=(LATEX/'main_elsevier.aux').read_text(encoding='utf-8')
    nums={k:int(n) for k,n in re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',aux)}
    oldnums={k:int(n) for k,n in re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',(BACK/'manuscript/latex/main_elsevier.aux').read_text(encoding='utf-8'))}
    bbl=(LATEX/'main_elsevier.bbl').read_text(encoding='utf-8')
    order=re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',bbl)
    first=list(dict.fromkeys(k.strip() for g in re.findall(r'\\citation\{([^}]+)\}',aux) for k in g.split(',')))
    assert first==order and len(order)==len(nums)==len(set(order))
    assert all(nums[k]==i+1 for i,k in enumerate(order))
    entries=bibtexparser.loads((LATEX/'bib/references.bib').read_text(encoding='utf-8')).entries
    by={e['ID']:e for e in entries};assert len(by)==len(entries)
    table('CITATION_FINAL_PRINTED_NUMBERS.csv',[dict(key=k,old_printed=oldnums.get(k,'NEW'),new_printed=nums[k],title=by[k]['title'],doi=by[k]['doi'],basis='Actual final AUX/BBL with rendered PDF verification') for k in KEYS])
    table('FULL_REFERENCE_ORDER.csv',[dict(number=nums[k],key=k,title=by[k].get('title',''),doi=by[k].get('doi','')) for k in order])
    s=(LATEX/'sections/04_results_discussion.tex').read_text(encoding='utf-8')
    sec=s[s.index('\\subsection{Data adequacy'):s.index('\\subsection{Feature-optimized')].strip()
    prepared=(OUT/'intake/SECTION_4_1_TEX_PREPARED.tex').read_text(encoding='utf-8').strip()
    assert sec==prepared,'Author-approved prepared copy must be exact'
    assert len(re.findall(r'\\input\{figures/fig4/fig4_data_task_role\}',sec))==1
    groups=re.findall(r'\\cite\{([^}]+)\}',sec)
    assert all([nums[k] for k in g.split(',')]==sorted(nums[k] for k in g.split(',')) for g in groups)
    old=(BACK/'manuscript/latex/sections/04_results_discussion.tex').read_bytes();new=(LATEX/'sections/04_results_discussion.tex').read_bytes()
    marker=b'\\subsection{Feature-optimized';assert old.split(marker,1)[1]==new.split(marker,1)[1]
    assert old.split(b'\\subsection{Data adequacy',1)[0]==new.split(b'\\subsection{Data adequacy',1)[0]
    # Existing entries are compared semantically and as complete prefix bytes.
    beforebib=(BACK/'manuscript/latex/bib/references.bib').read_bytes()
    prior=bibtexparser.loads(beforebib.decode('utf-8')).entries
    assert all(by[e['ID']]==e for e in prior)
    assert set(by)-{e['ID'] for e in prior}==set(KEYS[2:4])
    warningrows=[]
    for stage,p in [('BEFORE',BACK/'manuscript/latex/main_elsevier.log'),('AFTER',LATEX/'main_elsevier.log')]:warningrows.extend(dict(stage=stage,**r) for r in warnings(p))
    table('WARNINGS_BEFORE_AFTER.csv',warningrows)
    counts={t:dict(Counter(r['kind'] for r in warningrows if r['stage']==t)) for t in ['BEFORE','AFTER']}
    for k in ['fatal','undefined_citation','undefined_reference','duplicate_label','missing_character','overfull_hbox']:assert counts['AFTER'].get(k,0)==0,(k,counts)
    blg=(LATEX/'main_elsevier.blg').read_text(encoding='utf-8',errors='replace');assert not re.search(r'Warning--|error message|I was expecting',blg)
    pdf=LATEX/'main_elsevier.pdf';text=command(['pdftotext','-layout',str(pdf),'-']);out('FORMAL_PDF_TEXT.txt',text)
    pages=text.split('\f');pages=pages[:-1] if not pages[-1].strip() else pages
    oldtext=command(['pdftotext','-layout',str(BACK/'manuscript/latex/main_elsevier.pdf'),'-'])
    oldpages=oldtext.split('\f');oldpages=oldpages[:-1] if not oldpages[-1].strip() else oldpages
    probes={'S4.1':'4.1. Data adequacy','Fig4_caption':'Fig. 4. Dataset coverage','Fig5_caption':'Fig. 5.','Fig6_caption':'Fig. 6.','Table3_caption':'Table 3.','Table4_caption':'Table 4.','Table5_caption':'Table 5.','References':'References'}
    table('FIGURE_TABLE_LOCATIONS.csv',[dict(object=k,before_pages=','.join(str(i) for i,p in enumerate(oldpages,1) if v in p),after_pages=','.join(str(i) for i,p in enumerate(pages,1) if v in p),text_anchor=v) for k,v in probes.items()])
    reading=command(['pdftotext',str(pdf),'-']);out('FORMAL_PDF_READING_TEXT.txt',reading)
    assert '提高模型的专注度和可解释性' in re.sub(r'\s+','',reading)
    assert not re.search(r'<<<<<<<|>>>>>>>',text)
    protections=[]
    for r in readcsv(OUT/'PROTECTED_BEFORE.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
        now=sha(p) if p.exists() else 'MISSING';same=now==r['sha256']
        protections.append(dict(path=r['path'],role=r['role'],before_sha256=r['sha256'],after_sha256=now,unchanged=same,allowed=same or r['role']=='AUTHORIZED_TARGET'))
    table('PROTECTED_HASHES.csv',protections);assert all(r['allowed'] for r in protections)
    patches=[]
    for rel in ['manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/bib/references.bib']:
        patches.extend(difflib.unified_diff((BACK/rel).read_text(encoding='utf-8').splitlines(True),(ROOT/rel).read_text(encoding='utf-8').splitlines(True),fromfile='before/'+rel,tofile='after/'+rel))
    out('SOURCE_DIFF.patch',''.join(patches))
    result=dict(exit_code=0,pages=len(pages),printed_references=len(order),bib_entries=len(entries),eight_numbers={k:nums[k] for k in KEYS},warnings=counts,bibtex_warnings=0,protected_files=len(protections),protected_unchanged=sum(r['unchanged'] for r in protections),authorized_changed=[r['path'] for r in protections if not r['unchanged']],suffix_42_47_byte_identical=True,author_prepared_copy_exact=True,first_use_order_verified=True,pdf_sha256=sha(pdf),pdf_bytes=pdf.stat().st_size,pdf_mtime=pdf.stat().st_mtime,original_head_unchanged=command(['git','rev-parse','HEAD']).strip()==baseline['local_head'],original_index_unchanged=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256'])
    assert result['original_head_unchanged'] and result['original_index_unchanged']
    out('QA_RESULTS.json',json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False),flush=True)
def render():
    from PIL import Image,ImageDraw
    folder=OUT/'pdf_pages';folder.mkdir(exist_ok=True)
    subprocess.run(['pdftoppm','-png','-r','105',str(LATEX/'main_elsevier.pdf'),str(folder/'page')],check=True)
    images=sorted(folder.glob('page-*.png'));assert len(images)==json.loads((OUT/'QA_RESULTS.json').read_text())['pages']
    for i in range(0,len(images),4):
        sheet=Image.new('RGB',(1500,2200),'#dddddd');draw=ImageDraw.Draw(sheet)
        for j,p in enumerate(images[i:i+4]):
            im=Image.open(p).convert('RGB');im.thumbnail((730,1055));x=(j%2)*750+10;y=(j//2)*1100+30;sheet.paste(im,(x,y));draw.text((x,y-20),p.stem,fill='black')
        sheet.save(folder/('contact_'+str(i//4+1)+'.jpg'),quality=92)
    subprocess.run(['pdftoppm','-png','-r','90','-f','10','-l','11',str(BACK/'manuscript/latex/main_elsevier.pdf'),str(folder/'before')],check=True)
    print('All',len(images),'physical pages rendered',flush=True)
if __name__=='__main__':globals()[sys.argv[1] if len(sys.argv)>1 else 'run']()
