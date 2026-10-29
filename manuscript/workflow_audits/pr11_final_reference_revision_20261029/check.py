from task import *
import re,collections,difflib,shutil,bibtexparser
from pypdf import PdfReader
from PIL import Image,ImageDraw
L=ROOT/'manuscript/latex';BACK=A/'.local_before/manuscript/latex'
FILES=['01_introduction.tex','02_collaborative_screening_framework.tex','03_materials_methods.tex']
def text(p):return p.read_text(encoding='utf-8-sig')
def cites(s):return list(re.finditer(r'\\cite\w*\*?(?:\[[^]]*\])*\{([^}]+)\}',s))
def counts(s):
    return {k:len(re.findall(rx,s,re.I if k.startswith('undefined') else 0)) for k,rx in {'fatal':r'Fatal error|Emergency stop','undefined_citations':r'Citation .+ undefined','undefined_references':r'Reference .+ undefined','duplicate_labels':r'Label .+ multiply defined','overfull_hbox':r'Overfull \\hbox','underfull_hbox':r'Underfull \\hbox','overfull_vbox':r'Overfull \\vbox','missing_characters':r'Missing character:'}.items()}
def run():
    assert json.loads((A/'BUILD_EXIT.json').read_text())['exit_code']==0
    nums={k:int(v) for k,v in re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',text(L/'main_elsevier.aux'))}
    entries=bibtexparser.loads(text(L/'bib/references.bib')).entries;by={e['ID']:e for e in entries}
    assert len(entries)==len(by)
    dois=[e['doi'].lower() for e in entries if e.get('doi')];assert len(dois)==len(set(dois))
    occurrence=[];oldcount=collections.Counter();oldnums={r['key']:r['number'] for r in csv.DictReader((OLD/'FINAL_REFERENCE_NUMBERS.csv').open(encoding='utf-8-sig'))}
    for f in FILES:
        s=text(L/'sections'/f);b=text(BACK/'sections'/f)
        for m in cites(b):oldcount.update(m[1].split(','))
        for m in cites(s):
            ks=m[1].split(',');ns=[nums[k] for k in ks];assert ns==sorted(ns),(f,ns)
            para=s[s.rfind('\n\n',0,m.start())+2:s.find('\n\n',m.end()) if '\n\n' in s[m.end():] else len(s)]
            for k in ks:occurrence.append({'key':k,'number':nums[k],'file':'sections/'+f,'line':s[:m.start()].count('\n')+1,'doi':by[k].get('doi',''),'sentence_context':para})
    table('CH1_3_CITATION_OCCURRENCES.csv',occurrence)
    newcount=collections.Counter(r['key'] for r in occurrence)
    table('CH1_3_REFERENCE_ORDER.csv',[{'number':nums[k],'key':k,'count':newcount[k],'locations':';'.join(r['file']+':'+str(r['line']) for r in occurrence if r['key']==k),'title':by[k].get('title',''),'doi':by[k].get('doi','')} for k in sorted(newcount,key=nums.get)])
    four=['Chao2017_DirectLaserCladding','Joseph2022_AlTiWindow','Kaspar2023_LaserCladdedAlCoCrFeNiTi','Alvi2025_UncertaintyAwareHEA']
    assert all(oldcount[k]==2 and newcount[k]==1 for k in four)
    table('FOUR_REPEATS_BEFORE_AFTER.csv',[{'key':k,'before_count':oldcount[k],'before_number':oldnums[k],'after_count':newcount[k],'after_number':nums[k],'retained_location':';'.join(r['file']+':'+str(r['line']) for r in occurrence if r['key']==k)} for k in four])
    table('ALL_FINAL_REFERENCE_NUMBERS.csv',[{'number':nums[k],'key':k,'authors':by[k].get('author',''),'title':by[k].get('title',''),'doi':by[k].get('doi','')} for k in sorted(nums,key=nums.get)])
    allowed={'manuscript/latex/sections/01_introduction.tex','manuscript/latex/sections/03_materials_methods.tex','manuscript/latex/bib/references.bib'};protection=[]
    for r in csv.DictReader((A/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')):
        now=digest(ROOT/r['path']);protection.append({**r,'after_sha256':now,'unchanged':now==r['sha256'],'authorized_edit':r['path'] in allowed})
    table('PROTECTED_AFTER.csv',protection);assert all(r['unchanged'] or r['authorized_edit'] for r in protection)
    b=(BACK/'sections/03_materials_methods.tex').read_bytes();s=(L/'sections/03_materials_methods.tex').read_bytes();tag=b'\\subsection{Descriptor construction'
    assert b[b.index(tag):]==s[s.index(tag):],'S3.2-S3.5 changed'
    assert (BACK/'sections/02_collaborative_screening_framework.tex').read_bytes()==(L/'sections/02_collaborative_screening_framework.tex').read_bytes()
    diff=''
    for rel in ['sections/'+f for f in FILES]+['bib/references.bib']:
        diff+=''.join(difflib.unified_diff(text(BACK/rel).splitlines(True),text(L/rel).splitlines(True),fromfile='before/'+rel,tofile='after/'+rel))
    (A/'TEXT_AND_BIB_DIFF.patch').write_text(diff,encoding='utf-8')
    old={e['ID']:e for e in bibtexparser.loads(text(BACK/'bib/references.bib')).entries}
    assert all(by[k]==v for k,v in old.items()),'existing metadata changed'
    table('BIBTEX_CHANGES.csv',[{'action':'ADD','key':k,'doi':by[k].get('doi'),'metadata':json.dumps(by[k],ensure_ascii=False)} for k in sorted(set(by)-set(old))])
    pdf=L/'main_elsevier.pdf';pages=PdfReader(pdf).pages;render=A/'pdf_pages';render.mkdir(exist_ok=True)
    subprocess.run(['pdftoppm','-scale-to','1400','-png',str(pdf),str(render/'page')],check=True,capture_output=True)
    pngs=sorted(render.glob('page-*.png'));pi=[];figs=[]
    for i,p in enumerate(pages,1):
        st=p.extract_text() or '';pi.append({'physical_page':i,'citation_groups':';'.join(re.findall(r'\[(?:\d+[ ,–-]*)+\]',st)),'undefined':bool(re.search(r'\[\s*\?+\s*\]',st))})
        for kind,n in re.findall(r'\b(Fig\.|Figure|Table)\s*(\d+)\s*[:.]',st):figs.append({'physical_page':i,'object':kind+' '+n,'role':'extracted caption; visually confirm'})
    table('PDF_PAGE_CITATIONS.csv',pi);table('FIGURE_TABLE_CAPTION_PAGES.csv',figs)
    for start in range(0,len(pngs),4):
        sh=Image.new('RGB',(1700,2240),'#ddd');d=ImageDraw.Draw(sh)
        for n,p in enumerate(pngs[start:start+4]):
            im=Image.open(p).convert('RGB');im.thumbnail((830,1080));x=n%2*850;y=n//2*1120;sh.paste(im,(x+(850-im.width)//2,y+28));d.text((x+15,y+5),'PDF page '+str(start+n+1),fill='black')
        sh.save(render/f'contact-{start+1:02d}-{min(start+4,len(pngs)):02d}.png')
    log=text(L/'main_elsevier.log');warn=[{'log_line':i,'message':line} for i,line in enumerate(log.splitlines(),1) if re.search(r'Overfull|Underfull|Warning',line)];table('LOG_WARNINGS.csv',warn)
    for ext in ['log','blg','bbl','aux']:shutil.copy2(L/('main_elsevier.'+ext),A/('FINAL_BUILD.'+ext))
    result={'pages':len(pages),'pdf_sha256':digest(pdf),'pdf_bytes':pdf.stat().st_size,'baseline_warnings':json.loads((OLD/'BUILD_RESULTS.json').read_text())['final'],'final_warnings':counts(log),'bibtex_warnings':text(L/'main_elsevier.blg').count('Warning--'),'citation_question_marks':sum(r['undefined'] for r in pi),'ch1_3_occurrences':len(occurrence),'ch1_3_unique':len(newcount),'ch1_3_repeated_keys':[k for k,v in newcount.items() if v>1],'all_reference_entries':len(nums),'protected_files':len(protection),'unauthorized_changes':0,'four_required_keys_once':True,'s32_to_s35_byte_identical':True,'s2_byte_identical':True}
    (A/'QA_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':run()
