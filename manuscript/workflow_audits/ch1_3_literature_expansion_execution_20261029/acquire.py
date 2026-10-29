"""Public metadata requests are explicitly unauthenticated; copyrighted PDFs stay local."""
from execution import *
import time, concurrent.futures, urllib.parse, collections
P=ROOT/PREFIX;C=A/'.local_cache';C.mkdir(exist_ok=True)
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def public_json(url,suffix):
    p=C/(hashlib.sha256((url+suffix).encode()).hexdigest()+'.json')
    if p.exists():return json.loads(p.read_text(encoding='utf-8')),'cached'
    for attempt in range(2):
        try:
            r=h.public_get(url)
            if r.status_code==429:
                time.sleep(3+attempt*4);continue
            if r.status_code!=200:return None,'http_'+str(r.status_code)
            obj=r.json();p.write_text(json.dumps(obj,ensure_ascii=False),encoding='utf-8');return obj,'online'
        except Exception as e:
            if attempt:return None,type(e).__name__
    return None,'rate_limited'
def verify_all():
    s=ROOT/'.agents/skills/hea-v7-literature-discovery/scripts/verify_and_expand.py'
    spec=importlib.util.spec_from_file_location('verifier',s);v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
    # Run the supplied verifier unchanged except its HTTP transport: isolate credentials,
    # use the configured public proxy, and bound retries. Preserve raw registry responses.
    v.get_json=lambda url,cache,suffix:public_json(url,suffix)
    rows=[]
    for p in P.glob('*.csv'):
        if p.name.startswith('STATIC'):continue
        data=readcsv(p)
        for row in data:
            d=row.get('doi') or row.get('doi_if_transcribed') or row.get('proposed_source_doi') or ''
            if d.startswith('10.'):
                rows.append({'doi':d,'seed_source':p.name,'input_row':json.dumps(row,ensure_ascii=False)})
    import bibtexparser
    bib=bibtexparser.loads((ROOT/'manuscript/latex/bib/references.bib').read_text(encoding='utf-8-sig'))
    rows.extend({'doi':e['doi'],'seed_source':'formal_references.bib','input_row':e['ID']} for e in bib.entries if e.get('doi'))
    by=collections.defaultdict(list)
    for r in rows:by[v.normalise_doi(r['doi'])].append(r)
    merged=[{'doi':d,'seed_source':';'.join(sorted(set(x['seed_source'] for x in rs)))} for d,rs in by.items()]
    table('SOURCE_SEEDS.csv',rows)
    reports=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        for i,result in enumerate(pool.map(lambda r:v.verify(r,C),merged),1):
            reports.append(result)
            if i%20==0:table('REGISTRY_VERIFICATION.csv',reports);print('verified registry requests',i,'/',len(merged),flush=True)
    table('REGISTRY_VERIFICATION.csv',reports)
    for name in ['EXCEL_51_PROPOSALS_SEED.csv','BACKWARD_DOI_NETWORK_DISCOVERY_ONLY.csv']:
        subprocess.run([sys.executable,str(s),'--input',str(P/name),'--output',str(A/('SCRIPT_'+name)),'--cache',str(C)],check=True)
    print(collections.Counter(r['identity_gate'] for r in reports),flush=True)
def local_files():
    targets={r['sha256']:r for r in readcsv(P/'UPLOADED_PDF_SEEDS_SHA256.csv')}
    paths=[]
    for root in [Path.home()/'Downloads',ROOT/'manuscript',ROOT.parent/'summary',Path.home()/'.codex/attachments']:
        paths.extend(root.rglob('*.pdf'))
    found=[];textdir=A/'.local_fulltext';textdir.mkdir(exist_ok=True)
    for p in paths:
        if '.local_backups' in p.parts or 'review_copy' in p.parts or p.stat().st_size>35_000_000:continue
        sh=digest(p)
        if sh in targets:
            t=targets[sh];out=textdir/(t['seed_id']+'.txt')
            subprocess.run(['pdftotext','-layout',str(p),str(out)],capture_output=True)
            found.append({**t,'local_path':str(p),'text_path':str(out),'text_characters':len(out.read_text(encoding='utf-8',errors='replace')) if out.exists() else 0})
    table('LOCAL_PDF_INVENTORY.csv',found)
    print('matching supplied PDF files',len(found),'unique',len(set(r['sha256'] for r in found)),flush=True)
    # Read every supplied CSV, retaining exact contents rather than treating each suggestion as evidence.
    table('CSV_READ_LOG.csv',[{'path':str(p.relative_to(ROOT)),'rows':len(readcsv(p)),'columns':';'.join(readcsv(p)[0]) if readcsv(p) else '', 'sha256':digest(p)} for p in P.glob('*.csv')])
if __name__=='__main__':{'verify':verify_all,'local':local_files}[sys.argv[1]]()
