"""Validate new formal PDF proximity, warnings, unchanged science and image hash."""
from layout_fix import *
from collections import Counter
import difflib
def run():
    prior=ROOT/'manuscript/workflow_audits/s41_author_final_integration_20261102'
    sys.path.insert(0,str(prior));from qa24 import warnings
    assert json.loads((OUT/'BUILD_RESULT.json').read_text())['exit_code']==0
    text=command(['pdftotext','-layout',str(LATEX/'main_elsevier.pdf'),'-']);(OUT/'FORMAL_PDF_TEXT.txt').write_text(text,encoding='utf-8')
    pages=text.split('\f');pages=pages[:-1] if not pages[-1].strip() else pages
    probes={'S4.1':'4.1. Data adequacy','Fig4':'Fig. 4. Dataset coverage','Fig5':'Fig. 5.','Fig6':'Fig. 6.','Table3':'Table 3.','Table4':'Table 4.'}
    loc={k:[i for i,p in enumerate(pages,1) if s in p] for k,s in probes.items()}
    assert loc['Fig4']==[11] and loc['S4.1']==[10],loc
    table('FIGURE_TABLE_LOCATIONS.csv',[dict(object=k,before_page={'S4.1':10,'Fig4':18,'Fig5':19,'Fig6':20,'Table3':9,'Table4':9}[k],after_pages=','.join(map(str,v))) for k,v in loc.items()])
    w=warnings(LATEX/'main_elsevier.log');counts=dict(Counter(r['kind'] for r in w));table('WARNINGS.csv',w)
    for k in ['fatal','undefined_citation','undefined_reference','duplicate_label','missing_character','overfull_hbox','float_too_large']:assert counts.get(k,0)==0,(k,counts)
    rows=[]
    for r in csv.DictReader((OUT/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p;now=sha(p);same=now==r['sha256']
        rows.append(dict(path=r['path'],role=r['role'],before_sha256=r['sha256'],after_sha256=now,unchanged=same,allowed=same or r['role']=='AUTHORIZED_TARGET'))
    table('PROTECTED_HASHES.csv',rows);assert all(r['allowed'] for r in rows)
    baseline=json.loads((OUT/'BASELINE.json').read_text());assert sha(LATEX/'figures/fig4/fig4.png')==baseline['image_sha256']
    rel='manuscript/latex/figures/fig4/fig4_data_task_role.tex'
    before=(OUT/'.local_backup'/rel).read_text(encoding='utf-8');after=(ROOT/rel).read_text(encoding='utf-8')
    assert after.replace(',height=0.85\\textheight,keepaspectratio','')==before
    (OUT/'WRAPPER_DIFF.patch').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='before/'+rel,tofile='after/'+rel)),encoding='utf-8')
    oldnums=re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',(prior/'main_elsevier.aux').read_text(encoding='utf-8'))
    nums=re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',(LATEX/'main_elsevier.aux').read_text(encoding='utf-8'));assert oldnums==nums
    result=dict(pages=len(pages),pdf_sha256=sha(LATEX/'main_elsevier.pdf'),pdf_bytes=(LATEX/'main_elsevier.pdf').stat().st_size,image_sha256=baseline['image_sha256'],positions=loc,warnings=counts,printed_references=len(nums),protected_files=len(rows),protected_unchanged=sum(r['unchanged'] for r in rows),authorized_changed=[r['path'] for r in rows if not r['unchanged']],text_and_reference_numbers_unchanged=True)
    (OUT/'QA_RESULTS.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result),flush=True)
    folder=OUT/'pdf_pages';folder.mkdir(exist_ok=True)
    subprocess.run(['pdftoppm','-png','-r','110','-f','10','-l','13',str(LATEX/'main_elsevier.pdf'),str(folder/'page')],check=True)
if __name__=='__main__':run()
