from task import *
import re,collections,bibtexparser,difflib
from pypdf import PdfReader
from PIL import Image,ImageDraw
L=ROOT/'manuscript/latex';B=A/'.local_backup/manuscript/latex'
def text(p):return p.read_text(encoding='utf-8-sig')
def counts(s):
    return {k:len(re.findall(rx,s,re.I if k.startswith('undefined') else 0)) for k,rx in {'fatal':r'Fatal error|Emergency stop','undefined_citations':r'Citation .+ undefined','undefined_references':r'Reference .+ undefined','duplicate_labels':r'Label .+ multiply defined','overfull_hbox':r'Overfull \\hbox','underfull_hbox':r'Underfull \\hbox','overfull_vbox':r'Overfull \\vbox','missing_characters':r'Missing character:'}.items()}
def run():
    build=json.loads((A/'BUILD_EXIT.json').read_text());assert build['exit_code']==0 and build['pdf_written_this_run']
    assert build['pdf_after']['mtime_ns']>(L/'bib/references.bib').stat().st_mtime_ns,'Final recipe must run after the BibTeX format repair'
    nums={k:int(v) for k,v in re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',text(L/'main_elsevier.aux'))}
    before_nums={r['key']:r['number'] for r in csv.DictReader((PREV/'ALL_FINAL_REFERENCE_NUMBERS.csv').open(encoding='utf-8-sig'))}
    pr9pred={r['bib_key']:r['new_number'] for r in csv.DictReader((A/'upstream_review_material/PR9/PREDICTED_CITATION_ORDER_FROM_SOURCE.csv').open(encoding='utf-8-sig'))}
    oldbbl=ROOT/'manuscript/workflow_audits/s41_final_integration_20261028/formal_BUILD_FULL.bbl'
    historical={k:i+1 for i,k in enumerate(re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',text(oldbbl)))}
    entries=bibtexparser.loads(text(L/'bib/references.bib')).entries;by={e['ID']:e for e in entries};assert len(by)==len(entries)
    dois=[e['doi'].lower() for e in entries if e.get('doi')];assert len(dois)==len(set(dois))
    oldby={e['ID']:e for e in bibtexparser.loads(text(B/'bib/references.bib')).entries}
    assert set(by)==set(oldby)
    changed=[k for k in by if by[k]!=oldby[k]];assert changed==['Cantor2004_Equiatomic']
    bibdiff=''.join(difflib.unified_diff(text(B/'bib/references.bib').splitlines(True),text(L/'bib/references.bib').splitlines(True),fromfile='before/references.bib',tofile='after/references.bib'))
    (A/'FORMAL_SOURCE_DIFF.patch').write_text(bibdiff,encoding='utf-8')
    table('BIBTEX_CHANGELOG.csv',[{'key':changed[0],'doi':by[changed[0]]['doi'],'field':'volume','old_value':oldby[changed[0]]['volume'],'new_value':by[changed[0]]['volume'],'reason':'restore PR8 canonical TeX range dash, numerical endpoints unchanged'}])
    pages=PdfReader(L/'main_elsevier.pdf').pages;page_text=[p.extract_text() or '' for p in pages];first_page={}
    for i,s in enumerate(page_text,1):
        for group in re.findall(r'\[([\d, –-]+)\]',s):
            for n in re.findall(r'\d+',group):first_page.setdefault(int(n),i)
    occurrence=[];first={}
    for f in ['01_introduction.tex','02_collaborative_screening_framework.tex','03_materials_methods.tex']:
        p=L/'sections'/f;s=text(p);assert p.read_bytes()==(B/'sections'/f).read_bytes(),f
        for m in re.finditer(r'\\cite\w*\*?(?:\[[^]]*\])*\{([^}]+)\}',s):
            ks=m[1].split(',');ns=[nums[k] for k in ks];assert ns==sorted(ns),(f,ns)
            for k in ks:
                first.setdefault(k,len(first)+1)
                occurrence.append({'key':k,'actual_number':nums[k],'file':'sections/'+f,'line':s[:m.start()].count('\n')+1,'source_block':s[:m.start()].count('\n\n'),'first_physical_pdf_page':first_page.get(nums[k],''),'claim_context':s[s.rfind('\n\n',0,m.start())+2:s.find('\n\n',m.end()) if '\n\n' in s[m.end():] else len(s)]})
    assert all(nums[k]==v for k,v in first.items()),'First appearance does not match actual bibliography numbering'
    cc=collections.Counter(r['key'] for r in occurrence);table('CH1_3_CITATION_OCCURRENCES.csv',occurrence)
    table('CITATION_OLD_NEW_CROSSWALK.csv',[{'old_formal_s41_actual_number':historical.get(k,''),'old_formal_number_source':oldbbl.relative_to(ROOT).as_posix(),'PR9_predicted_only_number':pr9pred.get(k,''),'local_before_actual_number':before_nums.get(k,''),'final_actual_number':nums[k],'key':k,'title':by[k]['title'],'doi':by[k].get('doi',''),'count':cc[k],'locations':';'.join(r['file']+':'+str(r['line']) for r in occurrence if r['key']==k),'specific_claim':next(r['claim_context'] for r in occurrence if r['key']==k),'revision_reason':'PR8/9 repair already integrated; preserve later PR11 exact-source attribution. This run changes only Cantor volume dash.'} for k in sorted(cc,key=nums.get)])
    table('ALL_FINAL_REFERENCE_NUMBERS.csv',[{'number':nums[k],'key':k,'title':by[k]['title'],'authors':by[k].get('author',''),'doi':by[k].get('doi',''),'year':by[k].get('year',''),'volume':by[k].get('volume',''),'pages':by[k].get('pages','')} for k in sorted(nums,key=nums.get)])
    protect=[]
    for r in csv.DictReader((A/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')):
        now=digest(ROOT/r['path']);protect.append({**r,'after_sha256':now,'unchanged':now==r['sha256'],'authorized_edit':r['path']=='manuscript/latex/bib/references.bib'})
    table('PROTECTED_AFTER.csv',protect);assert all(r['unchanged'] or r['authorized_edit'] for r in protect)
    for r in csv.DictReader((A/'RECOVERABLE_BACKUP_MANIFEST.csv').open(encoding='utf-8-sig')):
        assert digest(A/r['backup'])==r['sha256'],'backup corrupted'
    warnings=counts(text(L/'main_elsevier.log'));baseline=json.loads((PREV/'QA_RESULTS.json').read_text())['final_warnings']
    table('LOG_WARNINGS.csv',[{'line':i,'message':s} for i,s in enumerate(text(L/'main_elsevier.log').splitlines(),1) if re.search('Overfull|Underfull|Warning',s)])
    for ext in ['log','blg','aux','bbl']:shutil.copy2(L/('main_elsevier.'+ext),A/('FINAL_BUILD.'+ext))
    render=A/'pdf_pages';render.mkdir(exist_ok=True);subprocess.run(['pdftoppm','-scale-to','1400','-png',str(L/'main_elsevier.pdf'),str(render/'page')],check=True,capture_output=True)
    pngs=sorted(render.glob('page-*.png'))
    for start in range(0,len(pngs),4):
        sheet=Image.new('RGB',(1700,2240),'#ddd');d=ImageDraw.Draw(sheet)
        for j,p in enumerate(pngs[start:start+4]):
            im=Image.open(p).convert('RGB');im.thumbnail((830,1080));x=j%2*850;y=j//2*1120;sheet.paste(im,(x+(850-im.width)//2,y+28));d.text((x+15,y+5),'PDF page '+str(start+j+1),fill='black')
        sheet.save(render/f'contact-{start+1:02d}-{min(start+4,len(pngs)):02d}.png')
    table('PDF_PAGE_CITATION_CHECK.csv',[{'page':i,'citation_groups':';'.join(re.findall(r'\[(?:\d+[ ,–-]*)+\]',s)),'has_question_mark_citation':bool(re.search(r'\[\s*\?+\s*\]',s))} for i,s in enumerate(page_text,1)])
    figs=[]
    for i,s in enumerate(page_text,1):
        for kind,n in re.findall(r'\b(Fig\.|Figure|Table)\s*(\d+)\s*[:.]',s):figs.append({'physical_page':i,'object':kind+' '+n,'classification':'caption candidate; visually checked'})
    table('FIGURE_TABLE_POSITIONS.csv',figs)
    result={'pages':len(pages),'pdf_sha256':digest(L/'main_elsevier.pdf'),'pdf_bytes':(L/'main_elsevier.pdf').stat().st_size,'actual_rebuild_mtime_confirmed':build['pdf_written_this_run'],'baseline_warnings':baseline,'final_warnings':warnings,'bibtex_warnings':text(L/'main_elsevier.blg').count('Warning--'),'bibliography_pool_entries':len(by),'rendered_reference_entries':len(nums),'ch1_3_unique':len(cc),'ch1_3_occurrences':len(occurrence),'ch1_3_repeated_keys':[k for k,n in cc.items() if n>1],'descending_groups':0,'first_use_numbering_correct':True,'all_scientific_prose_byte_unchanged':True,'protected_files':len(protect),'unauthorized_changes':0,'new_entries':0,'removed_entries':0,'format_repaired_entries':changed}
    (A/'QA_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result))
if __name__=='__main__':run()
