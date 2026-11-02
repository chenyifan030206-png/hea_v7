"""Build artifacts, citation crosswalk, scoped byte checks and actual PDF renders."""
from core42 import *
from collections import Counter,defaultdict
import difflib,bibtexparser
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s41_author_final_integration_20261102'))
from qa24 import warnings
from PIL import Image,ImageOps,ImageDraw

def section(s):
    a=s.index('\\subsection{Feature-optimized surrogate performance and final out-of-fold diagnostics}');b=s.index('\\subsection{SHAP-based descriptor attribution',a);return s[:a],s[a:b],s[b:]

def run():
    baseline=json.loads((OUT/'BASELINE.json').read_text());back=Path(baseline['backup_root']);path='manuscript/latex/sections/04_results_discussion.tex'
    old=(back/path).read_bytes();new=(ROOT/path).read_bytes();oa,ob,oc=section(old.decode('utf-8'));na,nb,nc=section(new.decode('utf-8'));assert oa==na and oc==nc,'Protected Results prefix/suffix changed'
    prepared=(OUT/'intake/SECTION_4_2_TEX_READY.tex').read_text(encoding='utf-8').strip();assert nb.replace('\r\n','\n').strip()==prepared
    assert not re.findall(r'\\cite\{',nb)
    assert nb.count('\\input{figures/fig5/fig5}')==nb.count('\\input{figures/fig6/fig6}')==1
    # Compare raw bytes outside target subsection, not just normalized text.
    marker=b'\\subsection{Feature-optimized';suffix=b'\\subsection{SHAP-based descriptor attribution'
    assert old.split(marker,1)[0]==new.split(marker,1)[0]
    assert old.split(suffix,1)[1]==new.split(suffix,1)[1]
    out('SOURCE_DIFF.patch',''.join(difflib.unified_diff(old.decode('utf-8').splitlines(True),new.decode('utf-8').splitlines(True),fromfile='before/'+path,tofile='after/'+path)))
    warningsrows=[]
    for stage,p in [('BEFORE',back/'manuscript/latex/main_elsevier.log'),('AFTER',LATEX/'main_elsevier.log')]:warningsrows.extend(dict(stage=stage,**r) for r in warnings(p))
    table('WARNINGS_BEFORE_AFTER.csv',warningsrows);counts={t:dict(Counter(r['kind'] for r in warningsrows if r['stage']==t)) for t in ['BEFORE','AFTER']}
    aux=(LATEX/'main_elsevier.aux').read_text(encoding='utf-8');oldaux=(back/'manuscript/latex/main_elsevier.aux').read_text(encoding='utf-8');bbl=(LATEX/'main_elsevier.bbl').read_text(encoding='utf-8')
    numbers=lambda s:{k:int(n) for k,n in re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',s)}
    nums=numbers(aux);oldnums=numbers(oldaux);order=re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',bbl);first=list(dict.fromkeys(k.strip() for g in re.findall(r'\\citation\{([^}]+)\}',aux) for k in g.split(',')))
    assert order==first and len(order)==len(nums)==len(set(order));assert all(nums[k]==i+1 for i,k in enumerate(order))
    entries=bibtexparser.loads((LATEX/'bib/references.bib').read_text(encoding='utf-8')).entries;by={e['ID']:e for e in entries};assert len(by)==len(entries) and not set(nums)-set(by)
    citeddoi=defaultdict(list)
    for k in nums:
        if by[k].get('doi'):citeddoi[by[k]['doi'].lower().removeprefix('https://doi.org/').strip()].append(k)
    duplicates={d:ks for d,ks in citeddoi.items() if len(ks)>1};assert not duplicates,duplicates
    table('CITATION_OLD_NEW_CROSSWALK.csv',[dict(key=k,old_number=oldnums.get(k,''),new_number=nums.get(k,''),change='REMOVED_FROM_PRINTED_LIST' if k not in nums else 'UNCHANGED' if nums.get(k)==oldnums.get(k) else 'AUTOMATIC_RENUMBERING',title=by[k].get('title',''),doi=by[k].get('doi','')) for k in sorted(set(oldnums)|set(nums),key=lambda k:oldnums.get(k,999))])
    table('FULL_REFERENCE_ORDER.csv',[dict(number=nums[k],key=k,title=by[k].get('title',''),doi=by[k].get('doi','')) for k in order])
    removed=[k for g in re.findall(r'\\cite\{([^}]+)\}',ob) for k in g.split(',')];table('REMOVED_S42_CITATIONS.csv',[dict(key=k,still_cited_elsewhere=k in nums,old_number=oldnums[k],new_number=nums.get(k,''),action='Citation removed only from replaced subsection; BibTeX entry retained') for k in dict.fromkeys(removed)])
    active,missing=deps();assert not missing;groups=[]
    for p in active:
        if p.suffix!='.tex':continue
        for lineno,line in enumerate(p.read_text(encoding='utf-8',errors='replace').splitlines(),1):
            line=re.split(r'(?<!\\)%',line,1)[0]
            for group in re.findall(r'\\cite\{([^}]+)\}',line):
                ks=[k.strip() for k in group.split(',')];ns=[nums[k] for k in ks];groups.append(dict(path=p.relative_to(ROOT).as_posix(),line=lineno,keys=group,numbers=','.join(map(str,ns)),ascending=ns==sorted(ns),action='UNMODIFIED_OUTSIDE_S42' if ns!=sorted(ns) else 'PASS'))
    table('ALL_CITATION_GROUP_ORDER.csv',groups)
    for suffix in ['log','aux','bbl','blg','fls','fdb_latexmk']:
        p=OUT/'build_artifacts'/('main_elsevier.'+suffix);p.parent.mkdir(exist_ok=True);shutil.copy2(LATEX/p.name,p)
    text=command(['pdftotext','-layout',str(LATEX/'main_elsevier.pdf'),'-']);out('FORMAL_PDF_TEXT.txt',text);pages=text.split('\f');pages=pages[:-1] if not pages[-1].strip() else pages
    oldtext=command(['pdftotext','-layout',str(back/'manuscript/latex/main_elsevier.pdf'),'-']);oldpages=oldtext.split('\f');oldpages=oldpages[:-1] if not oldpages[-1].strip() else oldpages
    probes={'S4.1':'4.1. Data adequacy','S4.2':'4.2. Feature-optimized','S4.3':'4.3. SHAP-based','Figure4':'Fig. 4.','Figure5':'Fig. 5.','Figure6':'Fig. 6.','Table3':'Table 3.','Table4':'Table 4.','References':'References'}
    positions={name:dict(before=[i for i,p in enumerate(oldpages,1) if probe in p],after=[i for i,p in enumerate(pages,1) if probe in p]) for name,probe in probes.items()}
    table('PDF_POSITIONS_BEFORE_AFTER.csv',[dict(item=k,before_physical_pages=str(v['before']),after_physical_pages=str(v['after'])) for k,v in positions.items()])
    renders=OUT/'pdf_pages';renders.mkdir(exist_ok=True);subprocess.run(['pdftoppm','-png','-r','95',str(LATEX/'main_elsevier.pdf'),str(renders/'page')],check=True,capture_output=True)
    files=sorted(renders.glob('page-*.png'));assert len(files)==len(pages)
    for start in range(0,len(files),4):
        canvas=Image.new('RGB',(1240,1720),'#e6e6e6');draw=ImageDraw.Draw(canvas)
        for j,p in enumerate(files[start:start+4]):
            im=Image.open(p).convert('RGB');im.thumbnail((600,810));x=(j%2)*620+(620-im.width)//2;y=(j//2)*860+30;canvas.paste(im,(x,y));draw.text(((j%2)*620+15,(j//2)*860+10),'Physical page '+str(start+j+1),fill='black')
        canvas.save(renders/('contact_%02d_%02d.jpg'%(start+1,min(start+4,len(files)))),quality=90)
    protection=[]
    for r in readcsv(OUT/'PROTECTED_BEFORE.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p;current=sha(p) if p.exists() else 'MISSING';protection.append(dict(**r,sha256_after=current,unchanged=current==r['sha256']))
    assert all(x['unchanged'] for x in protection if x['role']=='PROTECTED');table('PROTECTED_SHA256.csv',protection)
    q=dict(pages=len(pages),old_pages=baseline['pages'],pdf_sha256=sha(LATEX/'main_elsevier.pdf'),pdf_bytes=(LATEX/'main_elsevier.pdf').stat().st_size,old_references=len(oldnums),references=len(nums),bib_entries=len(entries),removed_printed=[k for k in oldnums if k not in nums],new_printed=[k for k in nums if k not in oldnums],warnings=counts,descending_groups=sum(not g['ascending'] for g in groups),doi_duplicates=duplicates,positions=positions,protected_files=len(protection),protected_unchanged=sum(r['unchanged'] for r in protection if r['role']=='PROTECTED'),results_outside_s42_raw_bytes_unchanged=True,bib_unchanged=sha(LATEX/'bib/references.bib')==sha(back/'manuscript/latex/bib/references.bib'))
    out('QA_RESULTS.json',json.dumps(q,ensure_ascii=False,indent=2));print(json.dumps(q,ensure_ascii=False,indent=2))
if __name__=='__main__':run()
