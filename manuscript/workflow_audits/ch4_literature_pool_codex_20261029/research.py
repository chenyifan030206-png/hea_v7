"""Planning-only public literature retrieval; GitHub auth stays inside h.gh."""
import base64, csv, hashlib, json, re, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'manuscript/workflow_audits/ch1_3_citation_local_final_20261029'))
from task import h
PIN = 'f0653285b20a2d14c051d8d3d16167b71725060e'
CACHE = OUT/'.local_sources'
CACHE.mkdir(exist_ok=True)
def dump(name, rows):
    rows=list(rows)
    if not rows: return
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def read(path):
    with Path(path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def norm(d):return re.sub(r'^https?://(?:dx\.)?doi.org/','',d.strip(),flags=re.I).lower()
def public(url, tag):
    p=CACHE/(hashlib.sha256(url.encode()).hexdigest()+'.json')
    if p.exists():return json.loads(p.read_text(encoding='utf-8'))
    try:
        r=h.public_get(url);r.raise_for_status();v=r.json()
        p.write_text(json.dumps(v,ensure_ascii=False),encoding='utf-8');return v
    except Exception as e:
        with (CACHE/'errors.txt').open('a',encoding='utf-8') as f:f.write(tag+' '+url+' '+str(e)+'\n')
        return None
def intake():
    intake=OUT/'intake';intake.mkdir(exist_ok=True)
    for n in ['README.md','SECTION_CLAIM_CHAIN_AND_POOL_PLAN.md','CODEX_DISCOVERY_AND_FULLTEXT_BRIEF.md','CANDIDATE_PUBLISHER_VERIFIED_27.csv']:
        p='manuscript/workflow_audits/ch4_literature_pool_plan_20261029/'+n
        b=base64.b64decode(h.gh('/contents/'+p,params={'ref':PIN})['content'])
        (intake/n).write_bytes(b)
    paths=[ROOT/'manuscript/latex/main_elsevier.pdf',ROOT/'manuscript/latex/bib/references.bib']
    paths+=list((ROOT/'manuscript/latex/sections').glob('*.tex'))
    for d in ['manuscript/latex/figures','models','datasets','dataset','reports']:
        q=ROOT/d
        if q.exists():paths.extend(p for p in q.rglob('*') if p.is_file() and '.git' not in p.parts)
    dump('PROTECTED_BEFORE.csv',({'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size} for p in paths))
    cross=read(ROOT/'manuscript/workflow_audits/ch1_3_citation_local_final_20261029/CITATION_OLD_NEW_CROSSWALK.csv')
    dump('CH1_3_EXCLUSION_34.csv',cross)
    print('intake complete; protected',len(paths),'exclusions',len(cross),flush=True)
def metadata():
    rows=read(OUT/'intake/CANDIDATE_PUBLISHER_VERIFIED_27.csv')
    extra=OUT/'ADDITIONAL_DISCOVERY.csv'
    if extra.exists():rows+=read(extra)
    result=[]
    for row in rows:
        d=norm(row['doi']);v=public('https://api.crossref.org/works/'+d,d)
        if not v:continue
        m=v['message'];(CACHE/(row['id']+'_crossref.json')).write_text(json.dumps(m,ensure_ascii=False),encoding='utf-8')
        result.append(dict(row,doi=d,crossref_title=m.get('title',[''])[0],authors='; '.join(a.get('given','')+' '+a.get('family','') for a in m.get('author',[])),crossref_journal=m.get('container-title',[''])[0],crossref_type=m.get('type',''),volume=m.get('volume',''),page=m.get('page',m.get('article-number','')),publisher_url=m.get('resource',{}).get('primary',{}).get('URL',''),abstract=re.sub('<[^>]+>',' ',m.get('abstract','')),metadata_status='CROSSREF_CONFIRMED',fulltext_status='NOT_YET_REVIEWED'))
        dump('METADATA_VERIFIED.csv',result);print(row['id'],m.get('title',[''])[0],flush=True)
def fulltexts():
    from bs4 import BeautifulSoup
    import subprocess
    def pdftext(p):
        text=subprocess.check_output(['pdftotext','-layout',str(p),'-'],stderr=subprocess.DEVNULL).decode('utf-8',errors='replace')
        pages=text.split('\f')
        return '\n'.join('PDF_PAGE '+str(i+1)+'\n'+page for i,page in enumerate(pages)),len(pages)
    inventory=read(ROOT/'manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029/LOCAL_PDF_INVENTORY.csv')
    preferred=['10.1038/s41524-025-01597-3','10.1038/s41524-025-01811-2','10.1016/j.msea.2025.148788','10.1016/j.msea.2026.149938','10.1038/s41524-025-01568-8','10.1038/s41529-025-00709-0','10.1038/s41524-026-02071-4','10.1016/j.addma.2020.101455','10.1016/j.matchemphys.2024.130282','10.1016/j.triboint.2025.110907','10.1038/s41524-024-01457-6','10.1038/s41586-025-09160-2']
    inventory.sort(key=lambda r:preferred.index(norm(r['doi'])) if norm(r['doi']) in preferred else 99)
    seeds=[];seen=set()
    for r in inventory:
        if r['sha256'] in seen or 'CAPTCHA' in str(r):continue
        seen.add(r['sha256']);p=Path(r['local_path'])
        if not p.exists():continue
        if len(seeds)>=12:break
        d=norm(r['doi']);text,pages=pdftext(p)
        (CACHE/('SEED_'+str(len(seeds)+1)+'.txt')).write_text(text,encoding='utf-8')
        seeds.append(dict(seed_doi=d,local_path=str(p),sha256=sha(p),pages=pages,access='USER_PROVIDED_LOCAL_ONLY',text_cache='SEED_'+str(len(seeds)+1)+'.txt'))
    dump('SOURCE_SEEDS.csv',seeds)
    rows=read(OUT/'METADATA_VERIFIED.csv');acq=[]
    for r in rows:
        id=r['id'];d=r['doi'];existing=next((x for x in inventory if norm(x['doi'])==d and Path(x['local_path']).exists()),None)
        if existing:
            p=Path(existing['local_path']);text,pages=pdftext(p)
            (CACHE/(id+'_fulltext.txt')).write_text(text,encoding='utf-8')
            acq.append(dict(id=id,doi=d,status='USER_PDF_ACQUIRED_NOT_YET_REVIEWED',source=str(p),sha256=sha(p),characters=len(text)))
        elif d.startswith('10.1038/'):
            url='https://www.nature.com/articles/'+d.split('/',1)[1]
            try:
                cachehtml=CACHE/(id+'_page.html')
                response=h.public_get(url+'?error=cookies_not_supported') if not cachehtml.exists() else None
                if response is not None:response.raise_for_status()
                content=response.content if response is not None else cachehtml.read_bytes()
                soup=BeautifulSoup(content,'html.parser')
                article=soup.find('article') or soup
                text=article.get_text('\n',strip=True)
                (CACHE/(id+'_fulltext.txt')).write_text(text,encoding='utf-8')
                (CACHE/(id+'_page.html')).write_bytes(content)
                acq.append(dict(id=id,doi=d,status='PUBLISHER_HTML_ACQUIRED_NOT_YET_REVIEWED' if len(text)>15000 else 'HTML_INCOMPLETE',source=url,sha256=hashlib.sha256(content).hexdigest(),characters=len(text)))
            except Exception as e:acq.append(dict(id=id,doi=d,status='ACCESS_FAILED',source=url,error=str(e)))
        else:acq.append(dict(id=id,doi=d,status='FULLTEXT_PENDING',source=r['publisher_url']))
        dump('FULLTEXT_ACQUISITION.csv',acq);print(id,acq[-1]['status'],flush=True)
def graph():
    from urllib.parse import quote
    seeds=read(OUT/'SOURCE_SEEDS.csv');edges=[];log=[]
    for seed in seeds:
        d=seed['seed_doi'];cr=public('https://api.crossref.org/works/'+d,'seed references')
        refs=(cr or {}).get('message',{}).get('reference',[])
        for i,r in enumerate(refs):
            if r.get('DOI'):edges.append(dict(seed_doi=d,target_doi=norm(r['DOI']),direction='BACKWARD',reference_locator='Crossref publisher deposited reference '+str(r.get('key',i+1)),source_url='https://api.crossref.org/works/'+d))
        work=public('https://api.openalex.org/works/https://doi.org/'+d,'OpenAlex seed')
        citations=[]
        if work:
            query='https://api.openalex.org/works?filter=cites:'+work['id'].split('/')[-1]+'&per-page=25&sort=publication_date:desc'
            response=public(query,'OpenAlex forward');citations=(response or {}).get('results',[])
            for r in citations:
                if r.get('doi'):edges.append(dict(seed_doi=d,target_doi=norm(r['doi']),direction='FORWARD',reference_locator='OpenAlex citing work '+r['id'],source_url=query))
        log.append(dict(date='2026-10-29',service='Crossref + OpenAlex',query=d,backward_edges=sum(x['seed_doi']==d and x['direction']=='BACKWARD' for x in edges),forward_edges=len(citations),limit='One hop; latest 25 citing works; API failures not zero-citation evidence'))
        dump('REFERENCE_GRAPH.csv',edges);dump('NETWORK_SEARCH_LOG.csv',log);print(d,len(edges),flush=True)
def forward_fallback():
    edges=read(OUT/'REFERENCE_GRAPH.csv');seeds=read(OUT/'SOURCE_SEEDS.csv');seedset={r['seed_doi'] for r in seeds}
    for p in CACHE.glob('*_crossref.json'):
        m=json.loads(p.read_text(encoding='utf-8'));d=norm(m['DOI'])
        for i,ref in enumerate(m.get('reference',[])):
            t=norm(ref.get('DOI',''))
            if t in seedset and t!=d:
                edges.append(dict(seed_doi=t,target_doi=d,direction='FORWARD',reference_locator='Verified citing paper publisher-deposited reference '+str(ref.get('key',i+1)),source_url='https://api.crossref.org/works/'+d))
    for seed in seeds[:3]:
        url='https://api.semanticscholar.org/graph/v1/paper/DOI:'+seed['seed_doi']+'/citations?limit=50&fields=title,externalIds,year'
        v=public(url,'SemanticScholar forward')
        if v:
            for r in v.get('data',[]):
                p=r.get('citingPaper',{});d=p.get('externalIds',{}).get('DOI','')
                if d:edges.append(dict(seed_doi=seed['seed_doi'],target_doi=norm(d),direction='FORWARD',reference_locator='Semantic Scholar citation relation',source_url=url))
    unique={tuple(r.get(k,'') for k in ['seed_doi','target_doi','direction']):r for r in edges}
    dump('REFERENCE_GRAPH.csv',unique.values());print('edges',len(unique),'forward',sum(r['direction']=='FORWARD' for r in unique.values()))
if __name__=='__main__':globals()[sys.argv[1]]()
