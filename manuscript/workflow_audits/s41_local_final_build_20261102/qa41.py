"""Actual AUX/BBL/PDF and source protection checks plus full-page raster output."""
from task41 import *
from collections import Counter
import bibtexparser

def numbers(p):return {k:int(n) for k,n in re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',p.read_text(encoding='utf-8',errors='replace'))}
def warnings(p):
    s=p.read_text(encoding='utf-8',errors='replace');lines=s.splitlines();result=[]
    patterns={'fatal':r'Fatal error|Emergency stop|^! ', 'undefined_citation':r'Citation .+ undefined','undefined_reference':r'Reference .+ undefined','duplicate_label':r'Label .+ multiply defined|multiply-defined labels','missing_glyph':r'Missing character:','overfull_hbox':r'Overfull \\hbox','underfull_hbox':r'Underfull \\hbox','overfull_vbox':r'Overfull \\vbox','other_warning':r'Warning:'}
    for i,line in enumerate(lines,1):
        for k,v in patterns.items():
            if re.search(v,line):result.append(dict(kind=k,log_line=i,message=line,context=' | '.join(lines[i:min(len(lines),i+3)])))
    return result
def run():
    assert json.loads((OUT/'BUILD_EXIT.json').read_text())['exit_code']==0
    before=numbers(BACK/'manuscript/latex/main_elsevier.aux');after=numbers(LATEX/'main_elsevier.aux')
    bbl=(LATEX/'main_elsevier.bbl').read_text(encoding='utf-8');order=re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',bbl)
    assert len(order)==len(set(order))==len(after)
    assert all(after[k]==i+1 for i,k in enumerate(order))
    by={e['ID']:e for e in bibtexparser.loads((LATEX/'bib/references.bib').read_text(encoding='utf-8')).entries}
    oldkeys=['SmallDataMaterialsML2023','Alvi2025_UncertaintyAwareHEA','CompositionHardnessHEA2023','Liu2025_MLCladdingStrengthDuctility','Guo2025MLPhaseFramework','Wu2025GANPhasePrediction','B2AnalyticalParameterHEA2025']
    rows=[]
    for k in dict.fromkeys(list(SIX)+oldkeys):
        rows.append(dict(key=k,doi=by[k].get('doi',''),old_actual_pdf_number=before.get(k,'NOT_IN_OLD_BBL'),new_actual_pdf_number=after.get(k,'NOT_CITED_AFTER'),in_old_41='YES' if k in oldkeys else 'NO',in_new_41='YES' if k in SIX else 'NO',basis='Actual saved local-before AUX/BBL and final formal AUX/BBL; rendered PDF checked separately'))
    table('CITATION_OLD_NEW_PRINTED_NUMBERS.csv',rows)
    oldg=[oldkeys[:2],oldkeys[2:4],oldkeys[4:]];newg=[list(SIX)[:2],list(SIX)[2:4],list(SIX)[4:]]
    table('CITATION_GROUPS_BEFORE_AFTER.csv',[dict(paragraph=p,old_keys=','.join(a),old_printed=','.join(str(before[k]) for k in a),new_keys=','.join(b),new_printed=','.join(str(after[k]) for k in b),new_ascending='YES' if [after[k] for k in b]==sorted(after[k] for k in b) else 'NO') for p,a,b in zip([1,3,4],oldg,newg)])
    allcite=re.findall(r'\\citation\{([^}]+)\}',(LATEX/'main_elsevier.aux').read_text(encoding='utf-8'))
    first=list(dict.fromkeys(k.strip() for group in allcite for k in group.split(',')))
    assert first==order,'First-use order must match automatically generated BBL'
    table('FULL_BIBLIOGRAPHY_NUMBERING.csv',[dict(number=after[k],key=k,title=by[k].get('title',''),doi=by[k].get('doi','')) for k in order])
    warn=[]
    for tag,p in [('BEFORE',BACK/'manuscript/latex/main_elsevier.log'),('AFTER',LATEX/'main_elsevier.log')]:
        warn.extend(dict(stage=tag,**r) for r in warnings(p))
    table('WARNINGS_BEFORE_AFTER.csv',warn)
    counts={tag:dict(Counter(r['kind'] for r in warn if r['stage']==tag)) for tag in ['BEFORE','AFTER']}
    for k in ['fatal','undefined_citation','undefined_reference','duplicate_label','missing_glyph','overfull_hbox']:assert counts['AFTER'].get(k,0)==0,(k,counts)
    blg=(LATEX/'main_elsevier.blg').read_text(encoding='utf-8',errors='replace');assert not re.search(r'Warning--|error message|I was expecting',blg)
    pdf=LATEX/'main_elsevier.pdf';text=command(['pdftotext','-layout',str(pdf),'-']);out('FORMAL_PDF_TEXT.txt',text)
    oldtext=command(['pdftotext','-layout',str(BACK/'manuscript/latex/main_elsevier.pdf'),'-']);(CACHE/'old_pdf_text.txt').write_text(oldtext,encoding='utf-8')
    pages=text.split('\f');pages=pages[:-1] if not pages[-1].strip() else pages
    oldpages=oldtext.split('\f');oldpages=oldpages[:-1] if not oldpages[-1].strip() else oldpages
    probes={'S4.1':'4.1. Data adequacy','Fig4':'Fig. 4. Dataset coverage','Fig5':'Fig. 5.','Fig6':'Fig. 6.','Table3':'Table 3','Table4':'Table 4','References':'References'}
    locations=[]
    for obj,q in probes.items():
        a=[i for i,p in enumerate(oldpages,1) if q in p];b=[i for i,p in enumerate(pages,1) if q in p]
        locations.append(dict(object=obj,old_physical_pages=','.join(map(str,a)),new_physical_pages=','.join(map(str,b)),search_text=q))
    table('PDF_OBJECT_LOCATIONS.csv',locations)
    reading=command(['pdftotext',str(pdf),'-']);out('FORMAL_PDF_READING_TEXT.txt',reading)
    assert '仍有样本分布' in re.sub(r'\s+','',reading)
    assert '为后续多目标筛选提供依据' in re.sub(r'\s+','',reading)
    assert not re.search(r'<<<<<<<|>>>>>>>',text)
    protect=[]
    for r in read(OUT/'PROTECTED_BEFORE.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
        d=sha(p) if p.exists() else 'MISSING';ok=d==r['sha256']
        protect.append(dict(path=r['path'],role=r['role'],before_sha256=r['sha256'],after_sha256=d,unchanged='YES' if ok else 'NO',permitted='YES' if ok or r['role']=='AUTHORIZED_TARGET' else 'NO'))
    table('PROTECTED_HASHES.csv',protect);assert all(r['permitted']=='YES' for r in protect)
    old=(BACK/'manuscript/latex/sections/04_results_discussion.tex').read_bytes();new=(LATEX/'sections/04_results_discussion.tex').read_bytes();marker=b'\\subsection{Feature-optimized'
    assert old.split(marker,1)[1]==new.split(marker,1)[1]
    assert (LATEX/'bib/references.bib').read_bytes().startswith((BACK/'manuscript/latex/bib/references.bib').read_bytes())
    result=dict(pdf_pages=len(pages),printed_references=len(order),bib_pool_entries=len(by),six_actual_numbers={k:after[k] for k in SIX},warning_counts=counts,all_first_use_order_correct=True,protected_files=len(protect),unchanged_protected=sum(r['unchanged']=='YES' for r in protect),authorized_changed=[r['path'] for r in protect if r['unchanged']=='NO'],other_results_suffix_byte_identical=True,pdf_sha256=sha(pdf),pdf_bytes=pdf.stat().st_size,bibtex_warnings=0)
    out('QA_RESULTS.json',json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False),flush=True)

def render():
    from PIL import Image,ImageOps,ImageDraw
    folder=OUT/'pdf_pages';folder.mkdir(exist_ok=True)
    subprocess.run(['pdftoppm','-png','-r','110',str(LATEX/'main_elsevier.pdf'),str(folder/'page')],check=True)
    images=sorted(folder.glob('page-*.png'));assert len(images)==json.loads((OUT/'QA_RESULTS.json').read_text())['pdf_pages']
    for i in range(0,len(images),4):
        sheet=Image.new('RGB',(1500,2200),'#dddddd');draw=ImageDraw.Draw(sheet)
        for j,p in enumerate(images[i:i+4]):
            im=Image.open(p).convert('RGB');im.thumbnail((730,1055));x=(j%2)*750+10;y=(j//2)*1100+30
            sheet.paste(im,(x,y));draw.text((x,y-20),p.stem,fill='black')
        sheet.save(folder/('contact_'+str(i//4+1)+'.jpg'),quality=90)
    subprocess.run(['pdftoppm','-png','-r','110','-f','10','-l','10',str(BACK/'manuscript/latex/main_elsevier.pdf'),str(folder/'before')],check=True)
    print('Rendered all',len(images),'pages and five contact sheets; old physical p10 added for real before/after check.',flush=True)
if __name__=='__main__':globals()[sys.argv[1] if len(sys.argv)>1 else 'run']()
