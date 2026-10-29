from integrate_audit import *
import shutil
from pypdf import PdfReader
from PIL import Image,ImageDraw
def run():
    pdf=L/'main_elsevier.pdf';pages=PdfReader(pdf).pages
    log=text(L/'main_elsevier.log');blg=text(L/'main_elsevier.blg');aux=text(L/'main_elsevier.aux')
    nums=dict(re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',aux))
    entries={e['ID']:e for e in bibtexparser.loads(text(L/'bib/references.bib')).entries}
    table('FINAL_REFERENCE_NUMBERS.csv',[{'number':v,'key':k,'doi':entries.get(k,{}).get('doi',''),'title':entries.get(k,{}).get('title','')} for k,v in sorted(nums.items(),key=lambda x:int(x[1]))])
    rendered=A/'pdf_pages';rendered.mkdir(exist_ok=True)
    subprocess.run(['pdftoppm','-scale-to','1400','-png',str(pdf),str(rendered/'page')],check=True,capture_output=True)
    pngs=sorted(rendered.glob('page-*.png'));pageindex=[]
    for i,page in enumerate(pages,1):
        s=page.extract_text()
        pageindex.append({'pdf_page':i,'characters':len(s),'citation_groups':';'.join(re.findall(r'\[(?:\d+[ ,–-]*)+\]',s)[:100]),'has_reference_list':bool(re.search(r'\[1\].{0,50}Jiang',s,re.S)),'possible_undefined_citation':bool(re.search(r'\[\s*\?+\s*\]',s)),'png':pngs[i-1].name})
    table('PDF_PAGE_CITATION_INDEX.csv',pageindex)
    for start in range(0,len(pngs),4):
        sheet=Image.new('RGB',(1700,2240),'#d7d7d7');d=ImageDraw.Draw(sheet)
        for n,p in enumerate(pngs[start:start+4]):
            im=Image.open(p).convert('RGB');im.thumbnail((830,1080));x=(n%2)*850;y=(n//2)*1120
            sheet.paste(im,(x+(850-im.width)//2,y+28));d.text((x+15,y+5),f'PDF page {start+n+1}',fill='black')
        sheet.save(rendered/f'contact-{start+1:02d}-{min(start+4,len(pngs)):02d}.png')
    def counts(s):
        return {k:len(re.findall(rx,s,re.I if k.startswith('undefined') else 0)) for k,rx in {'fatal':r'Fatal error|Emergency stop','undefined_citations':r'Citation .+ undefined','undefined_references':r'Reference .+ undefined','duplicate_labels':r'Label .+ multiply defined','overfull_hbox':r'Overfull \\hbox','underfull_hbox':r'Underfull \\hbox','overfull_vbox':r'Overfull \\vbox','missing_characters':r'Missing character:'}.items()}
    prior=A.parent/'ch01_ch03_reference_review_20261029'
    prior_manifest={r['path']:r['sha256'] for r in readcsv(prior/'SOURCE_PROTECTION_BEFORE.csv')}
    assert all(prior_manifest['manuscript/latex/'+rel]==digest(BACK/rel) for rel in FILES+['bib/references.bib'])
    before=counts(text(prior/'baseline/main_elsevier.log'));after=counts(log)
    warn=[{'log_line':i,'message':line} for i,line in enumerate(log.splitlines(),1) if re.search(r'Overfull|Underfull|Warning',line)]
    table('FINAL_LOG_WARNINGS.csv',warn)
    for n in ['log','blg','bbl']:shutil.copy2(L/('main_elsevier.'+n),A/('FINAL_BUILD.'+n))
    allowed={'manuscript/latex/'+x for x in FILES+['bib/references.bib']};protection=[]
    for r in readcsv(A/'PROTECTED_BEFORE.csv'):
        p=ROOT/r['path'];now=digest(p) if p.exists() else 'MISSING';protection.append({**r,'after_sha256':now,'unchanged':now==r['sha256'],'authorized_edit':r['path'] in allowed})
    table('PROTECTED_AFTER.csv',protection)
    bad=[r for r in protection if not r['unchanged'] and not r['authorized_edit']];assert not bad,bad
    for label,nextlabel in [('\\subsection{Data curation','\\subsection{Descriptor construction'),('\\subsection{Surrogate-model','\\subsection{Candidate prioritization'),('\\subsection{Candidate prioritization',None)]:
        b=(BACK/'sections/03_materials_methods.tex').read_bytes();a=(L/'sections/03_materials_methods.tex').read_bytes();start=label.encode();end=nextlabel.encode() if nextlabel else None
        assert b[b.index(start):b.index(end) if end else None]==a[a.index(start):a.index(end) if end else None],label
    result={'pdf_pages':len(pages),'pdf_sha256':digest(pdf),'pdf_bytes':pdf.stat().st_size,'baseline':before,'final':after,'aux_bibliography_entries':len(nums),'pdf_citation_question_marks':sum(r['possible_undefined_citation'] for r in pageindex),'bibtex_warnings':len(re.findall(r'Warning--',blg)),'protected_hashed_files':len(protection),'unauthorized_changes':len(bad),'formal_intro_paragraphs':len([x for x in text(L/FILES[0]).split('\n\n') if '\\section' not in x and x.strip()]),'build_command':'latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex','build_exit_code':0,'concurrent_build_interruption':'First build collided with LaTeX Workshop auto-build; identified manuscript build processes cancelled; final standalone retry succeeded','temporary_jobname':False}
    (A/'BUILD_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':run()
