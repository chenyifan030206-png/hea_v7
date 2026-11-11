"""Read-only scientific audit; all output confined to this literature pool."""
from pathlib import Path
import sys,json,base64,csv,hashlib,re,subprocess,time,zipfile,xml.etree.ElementTree as ET
import requests
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s44_approved_integration_20261109'))
from integrate44 import h
BRANCH='research/s45-experiment-overview-litpool-20261111'
BASE='1821084a70197f80d8db8dc703b6aae340e9544a'
SKILL='docs/cn-materials-writing-skill-20261111'
PREFIX=OUT.relative_to(ROOT).as_posix()
SESSION=requests.Session();SESSION.trust_env=False;SESSION.auth=None
SESSION.headers.update({'User-Agent':'HEA-v7-source-evidence-audit/1.0','Accept':'application/json,text/html,application/pdf;q=0.9,*/*;q=0.8'})
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,s):
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
    if isinstance(s,bytes):p.write_bytes(s)
    else:p.write_text(s,encoding='utf-8')
def table(n,rows):
    rows=list(rows);p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def public(url):
    assert not any(x in url.lower() for x in ['api.github.com','github_pat_','token='])
    return SESSION.get(url,timeout=55)
def intake():
    assert not (OUT/'CODEX_BASELINE.json').exists()
    assert h.gh('/pulls/46')['head']['sha']==BASE
    manifest=[]
    def get(p,ref,folder):
        data=base64.b64decode(h.gh('/contents/'+p+'?ref='+ref)['content'])
        cache=folder+'/'+hashlib.sha256(p.encode()).hexdigest()[:8]+'_'+Path(p).name
        save(cache,data);manifest.append(dict(path=p,ref=ref,sha256=hashlib.sha256(data).hexdigest(),local_cache=cache))
        return data
    for x in h.gh('/contents/'+PREFIX+'?ref='+BASE):
        if x['type']=='file':
            data=get(x['path'],BASE,'.local_inputs')
            dest=OUT/x['name']
            if not dest.exists():dest.write_bytes(data)
    for p in ['README.md','manuscript/README.md','AGENTS.md','manuscript/PROJECT_HANDOFF_LOG.md']:
        get(p,BASE,'.local_inputs')
    skillroot='local_skills/cn-materials-top-journal-writing'
    for x in h.gh('/git/trees/'+SKILL+'?recursive=1')['tree']:
        if x['type']=='blob' and x['path'].startswith(skillroot+'/') and x['path'].endswith('.md'):get(x['path'],SKILL,'.local_rules')
    get('manuscript/latex/sections/04_results_discussion.tex','86d5bd7264d006a8c25f088df772b0a1d92bfecc','.local_inputs/approved44')
    table('CODEX_INTAKE_MANIFEST.csv',manifest)
    protected=set()
    prev=ROOT/'manuscript/workflow_audits/s44_approved_integration_20261109/PROTECTED_BEFORE.csv'
    for r in csv.DictReader(prev.open(encoding='utf-8-sig')):
        p=ROOT/r['path']
        if p.is_file():protected.add(p)
    for p in (ROOT/'manuscript/latex/exp').rglob('*'):
        if p.is_file():protected.add(p)
    for p in (ROOT/'manuscript/latex/figures').rglob('*'):
        if p.is_file():protected.add(p)
    records=[dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(protected)]
    table('CODEX_PROTECTED_BEFORE.csv',records)
    git=lambda *a:subprocess.check_output(['git',*a],cwd=ROOT,text=True,encoding='utf-8').strip()
    save('CODEX_BASELINE.json',json.dumps(dict(remote_base=BASE,branch=BRANCH,original_HEAD=git('rev-parse','HEAD'),original_index=sha(ROOT/'.git/index'),protected_count=len(records),formal_write=False),indent=2))
    print('INTAKE',len(manifest),'sources; protection files',len(records))
def metadata():
    seed=list(csv.DictReader((OUT/'LITERATURE_POOL.csv').open(encoding='utf-8-sig')))
    extra=json.loads((OUT/'CODEX_NEW_DOIS.json').read_text()) if (OUT/'CODEX_NEW_DOIS.json').exists() else []
    rows=[]
    for d in [x['doi'] for x in seed]+extra:
        path='.local_metadata/'+d.replace('/','_')+'.json'
        try:
            r=public('https://api.crossref.org/works/'+d);r.raise_for_status();m=r.json()['message']
            clean={k:m.get(k) for k in ['DOI','title','author','container-title','published','published-print','published-online','volume','issue','page','article-number','type','URL','link','license','abstract','relation','reference']}
            save(path,json.dumps(clean,ensure_ascii=False,indent=2))
            authors='; '.join(' '.join([a.get('given',''),a.get('family','')]).strip() for a in m.get('author',[]))
            row=dict(doi=d,title=m.get('title',[''])[0],authors=authors,journal=m.get('container-title',[''])[0],year=m.get('published',{}).get('date-parts',[[]])[0],volume=m.get('volume',''),issue=m.get('issue',''),pages_or_article=m.get('page',m.get('article-number','')),publication_type=m.get('type',''),source='https://api.crossref.org/works/'+d,status='CROSSREF_IDENTITY_CONFIRMED')
            rows.append(row);print(d,row['title'],flush=True)
        except Exception as e:
            rows.append(dict(doi=d,status='METADATA_REQUEST_FAILED',error=type(e).__name__+': '+str(e)[:180]));print(d,type(e).__name__,flush=True)
    table('CODEX_METADATA_VERIFICATION.csv',rows)
def ppt():
    p=Path(r'C:\Users\user\Desktop\汇报ppt\10.08.pptx')
    with zipfile.ZipFile(p) as z:
        rows=[]
        for n in sorted([x for x in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',x)],key=lambda n:int(re.search(r'(\d+)\.xml',n)[1])):
            root=ET.fromstring(z.read(n));text='\n'.join(x.text or '' for x in root.iter() if x.tag.endswith('}t'))
            rows.append(dict(slide=int(re.search(r'(\d+)\.xml',n)[1]),text=text))
        table('CODEX_PPT_SLIDE_TEXT.csv',rows)
        for n in z.namelist():
            if n.startswith('ppt/media/') and n.lower().endswith(('.png','.jpg','.jpeg')):save('.local_inputs/ppt/'+Path(n).name,z.read(n))
    save('CODEX_PPT_SOURCE.json',json.dumps(dict(path=str(p),sha256=sha(p),bytes=p.stat().st_size,text_extracted_without_editing=True),ensure_ascii=False,indent=2))
    print(json.dumps(rows,ensure_ascii=False,indent=2))
def fetchtext():
    sources=json.loads((OUT/'CODEX_FULLTEXT_URLS.json').read_text())
    rows=[]
    for item in sources:
        doi,url=item['doi'],item['url'];stem=doi.replace('/','_')
        try:
            r=public(url);r.raise_for_status();kind='pdf' if r.content.startswith(b'%PDF') else 'html'
            dest=OUT/'.local_fulltext'/(stem+'.'+kind);dest.parent.mkdir(exist_ok=True);dest.write_bytes(r.content)
            if kind=='pdf':subprocess.run(['pdftotext','-layout',str(dest),str(dest.with_suffix('.txt'))],check=True)
            else:
                from bs4 import BeautifulSoup
                soup=BeautifulSoup(r.text,'html.parser')
                for x in soup(['script','style','nav','footer']):x.decompose()
                dest.with_suffix('.txt').write_text(soup.get_text('\n',strip=True),encoding='utf-8')
            rows.append(dict(doi=doi,requested_url=url,final_url=r.url,status=r.status_code,format=kind,bytes=len(r.content),sha256=sha(dest),private_cache_only=True));print(doi,kind,len(r.content),flush=True)
        except Exception as e:rows.append(dict(doi=doi,requested_url=url,status='FAILED',error=str(e)[:180]));print('FAILED',doi,str(e)[:100],flush=True)
    table('CODEX_FULLTEXT_ACQUISITION.csv',rows)
def protect():
    before=list(csv.DictReader((OUT/'CODEX_PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')));changed=[]
    for r in before:
        p=ROOT/r['path']
        if not p.exists() or sha(p)!=r['sha256']:changed.append(r['path'])
    b=json.loads((OUT/'CODEX_BASELINE.json').read_text());head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert not changed,changed
    assert head==b['original_HEAD'] and sha(ROOT/'.git/index')==b['original_index']
    save('CODEX_PROTECTED_ARTIFACT_CHECK.json',json.dumps(dict(checked=len(before),changed=changed,original_HEAD_unchanged=True,original_index_unchanged=True,no_formal_latex_bib_pdf_figure_data_changes=True,no_training_scoring_shap_or_ranking_rerun=True),indent=2));print('PROTECTION PASS',len(before))
def discover():
    from urllib.parse import quote
    rows=[];edges=[]
    targets={r['doi'].lower() for r in csv.DictReader((OUT/'CODEX_METADATA_VERIFICATION.csv').open(encoding='utf-8-sig'))}
    for d in sorted(targets):
        try:
            r=public('https://api.openalex.org/works/https://doi.org/'+d);r.raise_for_status();m=r.json()
            record=dict(doi=d,openalex_id=m.get('id'),open_access=m.get('open_access'),locations=[{k:x.get(k) for k in ['landing_page_url','pdf_url','license','version']} for x in m.get('locations',[])],referenced_works=m.get('referenced_works'),cited_by_count=m.get('cited_by_count'))
            save('.local_metadata/OPENALEX_'+d.replace('/','_')+'.json',json.dumps(record,ensure_ascii=False,indent=2))
            rows.append(dict(doi=d,service='OpenAlex',status=r.status_code,oa_status=m.get('open_access',{}).get('oa_status'),fulltext_locator=m.get('open_access',{}).get('oa_url'),reference_count=len(m.get('referenced_works',[]))))
        except Exception as e:rows.append(dict(doi=d,service='OpenAlex',status='FAILED',error=str(e)[:160]))
        m=json.loads((OUT/'.local_metadata'/(d.replace('/','_')+'.json')).read_text())
        for x in m.get('reference') or []:
            if x.get('DOI'):
                target=x['DOI'].lower();edges.append(dict(seed_doi=d,cited_doi=target,direction='BACKWARD',source='Crossref deposited reference list',within_reviewed_pool=target in targets))
    doi='10.1038/s43246-024-00542-z'
    try:
        r=public('https://api.semanticscholar.org/graph/v1/paper/DOI:'+doi+'?fields=title,openAccessPdf,references.externalIds,citations.externalIds');rows.append(dict(doi=doi,service='SemanticScholar',status=r.status_code))
        if r.status_code==200:save('.local_metadata/SEMANTIC_SCHOLAR_MOORAJ.json',json.dumps(r.json(),ensure_ascii=False,indent=2))
    except Exception as e:rows.append(dict(doi=doi,service='SemanticScholar',status='FAILED',error=str(e)[:160]))
    table('CODEX_DISCOVERY_API_LOG.csv',rows);table('CODEX_REFERENCE_GRAPH.csv',edges)
    print('API observations',len(rows),'reference edges',len(edges))
def publish():
    protect();pr=h.gh('/pulls/46');assert pr['draft'] and not pr['merged'] and pr['head']['sha']==BASE
    entries=[]
    for p in OUT.rglob('*'):
        if not p.is_file() or any(x.startswith('.local') or x=='__pycache__' for x in p.relative_to(OUT).parts):continue
        if p.name in ['CODEX_PUBLICATION.json']:continue
        content=p.read_text(encoding='utf-8-sig')
        assert not re.search(r'(?:ghp_|github_pat_)[A-Za-z0-9_]{20,}|githubusercontent[^\s]*[?&]token=',content)
        entries.append(dict(path=p.relative_to(ROOT).as_posix(),mode='100644',type='blob',content=content))
    parent=h.gh('/git/commits/'+BASE);tree=h.gh('/git/trees',method='POST',json={'base_tree':parent['tree']['sha'],'tree':entries})
    commit=h.gh('/git/commits',method='POST',json={'message':'research: audit S4.5 literature, experimental versions and frozen phase-risk lineage','tree':tree['sha'],'parents':[BASE]})
    h.gh('/git/refs/heads/'+BRANCH,method='PATCH',json={'sha':commit['sha'],'force':False})
    after=h.gh('/git/trees/'+commit['sha']+'?recursive=1');old=h.gh('/git/trees/'+BASE+'?recursive=1')
    a={x['path']:x['sha'] for x in old['tree'] if x['type']=='blob'};b={x['path']:x['sha'] for x in after['tree'] if x['type']=='blob'}
    changes=[p for p in set(a)|set(b) if a.get(p)!=b.get(p)];assert all(p.startswith(PREFIX+'/') for p in changes),changes
    save('CODEX_PUBLICATION.json',json.dumps(dict(commit=commit['sha'],pr=pr['html_url'],branch=BRANCH,changed_files=changes,only_literature_pool_changed=True,unmerged=True),indent=2));print('PUBLISHED',commit['sha'],len(changes),pr['html_url'])
if __name__=='__main__':{'intake':intake,'metadata':metadata,'ppt':ppt,'fetchtext':fetchtext,'discover':discover,'protect':protect,'publish':publish}[sys.argv[1]]()
