"""Actual PDF extraction, whole-document rendering and citation/protection audit."""
from core39 import *
from pypdf import PdfReader
from PIL import Image,ImageDraw,ImageFont
import bibtexparser

def warnings(s):
    pats={'fatal':r'Fatal error|^! |^.*?:\d+: .*Error','undefined_citations':r'Citation .*undefined','undefined_references':r'Reference .*undefined','duplicate_labels':r'multiply defined','overfull_hbox':r'Overfull \\hbox','underfull_hbox':r'Underfull \\hbox','overfull_vbox':r'Overfull \\vbox','missing_characters':r'Missing character'}
    return {k:[dict(log_line=i+1,message=l) for i,l in enumerate(s.splitlines()) if re.search(p,l)] for k,p in pats.items()}

def analyze():
    pdf=ROOT/PDF;p=PdfReader(pdf);pages=[pg.extract_text() for pg in p.pages]
    (OUT/'pdf_pages').mkdir(exist_ok=True)
    out('PDF_EXTRACTED_TEXT.txt','\n\f\n'.join(pages))
    log=(LATEX/'main_elsevier.log').read_text(encoding='utf-8',errors='replace');old=backup_path('manuscript/latex/main_elsevier.log').read_text(encoding='utf-8',errors='replace');w=warnings(log);before=warnings(old)
    table('WARNING_LINES.csv',[dict(kind=k,**r) for k,rs in w.items() for r in rs])
    for k in ['fatal','undefined_citations','undefined_references','duplicate_labels','missing_characters']:assert not w[k],k
    aux=(LATEX/'main_elsevier.aux').read_text(encoding='utf-8');nums={k:int(n) for k,n in re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',aux)}
    oldaux=backup_path('manuscript/latex/main_elsevier.aux').read_text(encoding='utf-8');oldnums={k:int(n) for k,n in re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',oldaux)}
    ids=readcsv(OUT/'REFERENCE_IDENTITIES_USED.csv');idmap={r['key']:r for r in ids};claims=readcsv(OUT/'CLAIM_TO_SOURCE.csv')
    cross=[]
    for r in ids:
        k=r['key'];claim=next(x for x in claims if x['author_key']==k)
        cross.append(dict(author_key=k,actual_bib_key=k,doi=r.get('doi',''),old_pdf_number=oldnums.get(k,''),final_pdf_number=nums[k],grade=claim['grade'],evidence_locator=claim['evidence_locator'],pre43_appearance='YES' if k=='Varvenne2016_StrengtheningFCC' else 'NO in active pre4.3 expanded input audit',text_occurrences=sum(x['author_key']==k for x in claims)))
    table('CITATION_CROSSWALK.csv',cross)
    table('FULL_BIB_NUMBER_CHANGES.csv',[dict(key=k,old=oldnums.get(k,''),new=nums.get(k,''),status='RETAINED' if k in nums and k in oldnums else 'ADDED_PRINTED' if k in nums else 'NO_LONGER_PRINTED') for k in sorted(set(nums)|set(oldnums),key=lambda k:nums.get(k,10000+oldnums.get(k,0)))])
    db=bibtexparser.loads((ROOT/BIB).read_text(encoding='utf-8')).entries;by={e['ID']:e for e in db};d=collections.defaultdict(list)
    for e in db:
        if e.get('doi'):d[e['doi'].lower()].append(e['ID'])
    assert len(by)==len(db) and not any(len(x)>1 for x in d.values())
    # Check actual aux first-use sequence and citation-group ordering. Never alter protected sections.
    used=[k for g in re.findall(r'\\citation\{([^}]+)\}',aux) for k in g.split(',')];first=list(dict.fromkeys(used));assert [nums[k] for k in first]==list(range(1,len(nums)+1))
    groups=[]
    for path in (LATEX/'sections').glob('*.tex'):
        source=path.read_text(encoding='utf-8')
        for n,line in enumerate(source.splitlines(),1):
            for g in re.findall(r'\\cite\{([^}]+)\}',line):
                ns=[nums.get(k) for k in g.split(',')]
                if len(ns)>1:groups.append(dict(path=path.relative_to(ROOT).as_posix(),line=n,keys=g,numbers=','.join(str(x) for x in ns),ascending=ns==sorted(ns),inside_s43=(path==ROOT/S4 and g in re.findall(r'\\cite\{([^}]+)\}',split_s43((ROOT/S4).read_bytes())[1].decode('utf-8')))))
    assert all(r['ascending'] for r in groups if r['inside_s43']);table('CITATION_GROUP_ORDER_AUDIT.csv',groups)
    positions=[]
    for i,t in enumerate(pages,1):
        captions=re.findall(r'(?:Fig\.|Table)\s*\d+\.',t)
        headings=[x for x in ['4.3. SHAP','SHAP-based descriptor attribution','Applicability-aware candidate','References'] if x in t]
        positions.append(dict(page=i,text_characters=len(t),captions=';'.join(captions),headings=';'.join(headings),text_extraction_checked=True,visual_status='PENDING_RENDER_INSPECTION'))
    table('PDF_PAGE_INVENTORY.csv',positions)
    figure_pages=[i+1 for i,t in enumerate(pages) if re.search(r'Fig\.\s*7\.',t)];heading_pages=[i+1 for i,t in enumerate(pages) if '4.3. SHAP' in t]
    b=dict(pdf_sha256=sha(pdf),pdf_bytes=pdf.stat().st_size,pages=len(pages),printed_references=len(nums),bib_entries=len(db),s43_references=len(ids),s43_start_pages=heading_pages,figure7_pages=figure_pages,warnings={k:len(v) for k,v in w.items()},before_warnings={k:len(v) for k,v in before.items()},outside_s43_unsorted_groups=[r for r in groups if not r['ascending'] and not r['inside_s43']],first_use_order_valid=True,s43_group_order_valid=True)
    out('QA_RESULTS.json',json.dumps(b,ensure_ascii=False,indent=2));print(json.dumps(b,ensure_ascii=False,indent=2),flush=True)

def render():
    # Native Poppler rendering of every physical page; no figure or PDF pixels overwritten.
    dest=OUT/'pdf_pages/final';dest.mkdir(parents=True,exist_ok=True)
    proc=subprocess.run(['pdftoppm','-png','-r','100',str(ROOT/PDF),str(dest/'page')],capture_output=True)
    (OUT/'build_logs/render_stdout.txt').write_bytes(proc.stdout+proc.stderr);assert proc.returncode==0
    ims=sorted(dest.glob('page-*.png'));assert len(ims)==json.loads((OUT/'QA_RESULTS.json').read_text())['pages']
    for offset in range(0,len(ims),6):
        batch=ims[offset:offset+6];sheet=Image.new('RGB',(1530,2*760),'#d9d9d9');draw=ImageDraw.Draw(sheet)
        for j,p in enumerate(batch):
            im=Image.open(p).convert('RGB');im.thumbnail((490,710));x=(j%3)*510+10;y=(j//3)*760+30;sheet.paste(im,(x,y));draw.text((x,y-22),p.stem,fill='black')
        sheet.save(dest/f'contact_{offset+1:02d}_{offset+len(batch):02d}.png')
    print('Rendered',len(ims),'physical pages plus contact sheets',flush=True)
if __name__=='__main__':analyze();render()
