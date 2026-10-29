"""Read-only scientific retrieval and PPT source intake for Section4.5 planning."""
import base64,csv,hashlib,json,re,sys,subprocess,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
OLD=ROOT/'manuscript/workflow_audits/ch4_literature_pool_codex_20261029'
sys.path.insert(0,str(OLD));from research import h
PIN='04eff0e07c6a45ebdc387dc5138adba188a4d68d'
PREFIX='manuscript/workflow_audits/ch4_5_ppt_four_subsections_literature_20261029/'
CACHE=OUT/'.local_sources';CACHE.mkdir(exist_ok=True)
PPT=Path('C:/Users/user/Desktop/汇报ppt/10.08.pptx')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def norm(d):return re.sub(r'^https?://(?:dx\.)?doi.org/','',d.strip(),flags=re.I).lower()
def read(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def table(n,rows):
    rows=list(rows)
    if not rows:return
    with (OUT/n).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def public(url,label):
    p=CACHE/(hashlib.sha256(url.encode()).hexdigest()+'.json')
    if p.exists():return json.loads(p.read_text(encoding='utf-8'))
    try:
        r=h.public_get(url);r.raise_for_status();v=r.json();p.write_text(json.dumps(v,ensure_ascii=False),encoding='utf-8');return v
    except Exception as e:
        with (CACHE/'errors.txt').open('a',encoding='utf-8') as f:f.write(label+' '+url+' '+str(e)+'\n')
        return None
def intake():
    dest=OUT/'intake';dest.mkdir(exist_ok=True);sources=[]
    for n in ['README.md','PPT_SOURCE_MAPPING_AND_DATA_GATES.md','FOUR_SUBSECTIONS_EVIDENCE_AND_CITATION_PLAN.md','NEW_16_NONOVERLAPPING_LITERATURE_CANDIDATES.csv','CODEX_SUPPLEMENTAL_LITERATURE_TASK.md']:
        b=base64.b64decode(h.gh('/contents/'+PREFIX+n,params={'ref':PIN})['content']);p=dest/n;p.write_bytes(b)
        sources.append(dict(source=PREFIX+n,commit=PIN,sha256=sha(p)))
    table('INTAKE_SOURCE_TRACE.csv',sources)
    protected=[]
    for r in read(OLD/'PROTECTED_BEFORE.csv'):
        p=ROOT/r['path'];protected.append(dict(path=r['path'],sha256=sha(p)))
    for r in read(OLD/'INHERITED_PROTECTED_RECHECK.csv'):
        p=ROOT/r['path']
        if not any(str(Path(x['path']))==str(Path(r['path'])) for x in protected):protected.append(dict(path=r['path'],sha256=sha(p)))
    protected.append(dict(path=str(PPT),sha256=sha(PPT)))
    table('PROTECTED_BEFORE.csv',protected)
    from pptx import Presentation
    prs=Presentation(PPT);slides=[];cells=[]
    for i,s in enumerate(prs.slides,1):
        texts=[]
        for j,shape in enumerate(s.shapes):
            if shape.has_text_frame:texts.append(shape.text)
            if shape.has_table:
                for ri,row in enumerate(shape.table.rows):
                    line=[]
                    for ci,c in enumerate(row.cells):
                        cells.append(dict(slide=i,shape=j,row=ri,column=ci,text=c.text));line.append(c.text)
                    texts.append(' | '.join(line))
        slides.append(dict(slide=i,text='\n'.join(texts)))
    table('PPT_NATIVE_TEXT.csv',slides);table('PPT_NATIVE_TABLE_CELLS.csv',cells)
    (OUT/'PPT_PROVENANCE.json').write_text(json.dumps(dict(path=str(PPT),sha256=sha(PPT),slides=len(prs.slides),bytes=PPT.stat().st_size),ensure_ascii=False,indent=2),encoding='utf-8')
    print('intake',len(protected),'protected;',len(prs.slides),'slides',flush=True)
def metadata():
    source=read(OUT/'intake/NEW_16_NONOVERLAPPING_LITERATURE_CANDIDATES.csv');old=read(OLD/'VERIFIED_LIBRARY.csv');ex=read(OLD/'CH1_3_EXCLUSION_34.csv');excluded={norm(r['doi']) for r in old+ex};out=[]
    for r in source:
        d=norm(r['doi']);assert d not in excluded
        v=public('https://api.crossref.org/works/'+d,'Crossref')
        if not v:continue
        m=v['message'];(CACHE/(r['candidate_id']+'_crossref.json')).write_text(json.dumps(m,ensure_ascii=False),encoding='utf-8')
        authors='; '.join(a.get('given','')+' '+a.get('family','') for a in m.get('author',[]))
        out.append(dict(r,doi=d,verified_title=m.get('title',[''])[0],all_authors=authors,verified_journal=m.get('container-title',[''])[0],verified_year=m.get('published',m.get('issued',{})).get('date-parts',[['']])[0][0],volume=m.get('volume',''),pages=m.get('page',m.get('article-number','')),publisher_url=m.get('resource',{}).get('primary',{}).get('URL',''),abstract=re.sub('<[^>]+>',' ',m.get('abstract','')),type=m.get('type','')))
        table('METADATA_VERIFIED.csv',out);print(r['candidate_id'],out[-1]['verified_title'],flush=True)
def acquire():
    from bs4 import BeautifulSoup
    rows=read(OUT/'METADATA_VERIFIED.csv');results=[]
    for row in rows:
        id=row['candidate_id'];d=row['doi'];status='NOT_ACQUIRED';url=row['publisher_url'];paths=[]
        work=public('https://api.openalex.org/works/https://doi.org/'+d,id+' OA lookup')
        if work:
            for loc in [work.get('best_oa_location')]+work.get('locations',[]):
                if loc and loc.get('is_oa') and loc.get('pdf_url'):paths.append(loc['pdf_url'])
        if d.startswith('10.1038/'):
            url='https://www.nature.com/articles/'+d.split('/',1)[1]
            try:
                r=h.public_get(url+'?error=cookies_not_supported');r.raise_for_status();soup=BeautifulSoup(r.content,'html.parser');article=soup.find('article') or soup;t=article.get_text('\n',strip=True)
                if len(t)>15000:
                    (CACHE/(id+'_page.html')).write_bytes(r.content);(CACHE/(id+'_fulltext.txt')).write_text(t,encoding='utf-8');status='PUBLISHER_HTML_ACQUIRED_NOT_REVIEWED'
            except Exception:pass
        if status=='NOT_ACQUIRED':
            for u in dict.fromkeys(paths):
                try:
                    r=h.public_get(u);r.raise_for_status()
                    if not r.content.startswith(b'%PDF'):continue
                    p=CACHE/(id+'.pdf');p.write_bytes(r.content);t=subprocess.check_output(['pdftotext','-layout',str(p),'-'],stderr=subprocess.DEVNULL).decode('utf-8',errors='replace')
                    if len(t)<10000:continue
                    (CACHE/(id+'_fulltext.txt')).write_text('\n'.join('PDF_PAGE '+str(i+1)+'\n'+part for i,part in enumerate(t.split('\f'))),encoding='utf-8');status='LEGAL_OA_PDF_ACQUIRED_NOT_REVIEWED';url=u;break
                except Exception as e:
                    with (CACHE/'access_errors.txt').open('a',encoding='utf-8') as f:f.write(id+' '+u+' '+str(e)+'\n')
        p=CACHE/(id+'_page.html' if 'HTML' in status else id+'.pdf')
        results.append(dict(id=id,doi=d,status=status,source=url,sha256=sha(p) if p.exists() else '',oa_pdf_locations='; '.join(paths)))
        table('FULLTEXT_ACQUISITION.csv',results);print(id,status,flush=True)
def recover():
    from bs4 import BeautifulSoup
    rows=read(OUT/'FULLTEXT_ACQUISITION.csv');byid={r['id']:r for r in rows}
    attempts=[]
    urls=[('N08','https://mdr.nims.go.jp/filesets/61598edd-c348-4c4b-a680-46202b67cfff/download','INSTITUTIONAL_ACCEPTED_MANUSCRIPT'),('N01','https://zhugroup.gatech.edu/paper/NM18.pdf','AUTHOR_HOSTED_PUBLISHED_PDF'),('N10','https://pure.mpg.de/rest/items/item_3613973','INSTITUTIONAL_METADATA')]
    for id,url,kind in urls:
        try:
            r=h.public_get(url);r.raise_for_status();p=CACHE/(id+'_recovery.pdf' if r.content.startswith(b'%PDF') else id+'_recovery_response.txt');p.write_bytes(r.content)
            status='PDF_ACQUIRED' if r.content.startswith(b'%PDF') else 'NON_PDF_RESPONSE'
            if status=='PDF_ACQUIRED':
                t=subprocess.check_output(['pdftotext','-layout',str(p),'-'],stderr=subprocess.DEVNULL).decode('utf-8',errors='replace')
                (CACHE/(id+'_fulltext.txt')).write_text('\n'.join('PDF_PAGE '+str(i+1)+'\n'+part for i,part in enumerate(t.split('\f'))),encoding='utf-8')
                byid[id].update(status='LEGAL_OA_PDF_ACQUIRED_NOT_REVIEWED',source=url,sha256=sha(p))
            attempts.append(dict(id=id,url=url,kind=kind,status=status,bytes=len(r.content)))
        except Exception as e:attempts.append(dict(id=id,url=url,kind=kind,status='ACCESS_FAILED',error=str(e)))
        print(id,attempts[-1]['status'],flush=True)
    for id,pii in [('N03','S0921509325013206'),('N15','S2238785425026146')]:
        url='https://api.elsevier.com/content/article/pii/'+pii+'?httpAccept=text/xml'
        try:
            r=h.public_get(url);r.raise_for_status();p=CACHE/(id+'_elsevier_response.xml');p.write_bytes(r.content);text=BeautifulSoup(r.content,'xml').get_text('\n',strip=True)
            complete=len(text)>18000 and ('Materials and' in text or 'Experimental' in text or 'experiment' in text.lower())
            if complete:
                (CACHE/(id+'_fulltext.txt')).write_text(text,encoding='utf-8');byid[id].update(status='PUBLISHER_FULL_XML_ACQUIRED_NOT_REVIEWED',source=url,sha256=sha(p))
            attempts.append(dict(id=id,url=url,kind='OFFICIAL_OA_ARTICLE_API_NO_AUTH',status='FULLTEXT_ACQUIRED' if complete else 'METADATA_ONLY_NOT_FULLTEXT',bytes=len(r.content)))
        except Exception as e:attempts.append(dict(id=id,url=url,kind='OFFICIAL_OA_ARTICLE_API_NO_AUTH',status='ACCESS_FAILED',error=str(e)))
        print(id,attempts[-1]['status'],flush=True)
    table('LEGAL_ACCESS_ATTEMPTS.csv',attempts);table('FULLTEXT_ACQUISITION.csv',byid.values())
if __name__=='__main__':globals()[sys.argv[1]]()
