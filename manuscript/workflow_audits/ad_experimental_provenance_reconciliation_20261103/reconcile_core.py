"""PR31-pinned bidirectional reconciliation; original checkout/files are read-only."""
from pathlib import Path
import sys,os,csv,json,re,hashlib,base64,subprocess,collections,zipfile,io
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent;EXP=ROOT/'manuscript/latex/exp'
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s43_s45_unified_mechanism_codex_20261103'))
from core_review import h,git,G,sha,command
PIN='bf368c4349c05ac426566841220d8dc249baa5f6';BASE='codex/s43-s45-unified-evidence-20261103';PREFIX='manuscript/latex/exp/'
PRIOR=ROOT/'manuscript/workflow_audits/s43_s45_unified_mechanism_codex_20261103'
CACHE=Path.home()/'.codex/task_sources/hea_ad_reconcile_20261103'

def out(name,text):
    p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
def table(name,rows):
    rows=list(rows)
    if not rows:return
    p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def readcsv(path):return list(csv.DictReader(Path(path).open(encoding='utf-8-sig',newline='')))
def blobid(data):return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
TEXT={'.csv','.txt','.md','.py','.json','.xml','.uxd','.ini','.yaml','.yml','.tex','.log','.svg','.html','.htm','.tsv'}
def textnorm(data,suffix):
    # Some legacy .doc files are actually ANSI RTF, not binary Office containers.
    if suffix.lower() not in TEXT and not (suffix.lower()=='.doc' and data.startswith(b'{\\rtf')):return None
    if b'\0' in data:return None
    try:data.decode('utf-8-sig')
    except UnicodeError:
        try:data.decode('gb18030')
        except UnicodeError:return None
    # Encoding/BOM/spaces/delimiters/values preserved; ONLY newline normalization.
    return data.replace(b'\r\n',b'\n')

def intake():
    assert not (OUT/'BASELINE.json').exists(),'Keep original baseline'
    assert h.gh('')['private'];pr=h.gh('/pulls/31');assert pr['head']['sha']==PIN and pr['draft'] and not pr['merged']
    tree=h.gh('/git/trees/'+PIN,params={'recursive':'1'});assert not tree.get('truncated');out('PINNED_GIT_TREE.json',json.dumps(tree));by={r['path']:r for r in tree['tree']}
    records=[]
    for name in ['EXPERIMENT_ALL_FILE_INVENTORY.csv','AD_PRIMARY_EVIDENCE_LEDGER.csv','DOCX_NATIVE_TEXT.csv','ORIGINAL_MICROGRAPH_VIEW_MAP.csv','HARDNESS_TENSILE_VERSION_CROSSWALK.csv','FRACTOGRAPHY_A_B_C_D_REVIEW.md']:
        p=PRIOR/name;data=p.read_bytes();path=p.relative_to(ROOT).as_posix();assert blobid(data)==by[path]['sha'],name
        q=OUT/'pr31_intake'/name;q.parent.mkdir(exist_ok=True);q.write_bytes(data);n=len(readcsv(q)) if q.suffix=='.csv' else len(data.decode('utf-8').splitlines());records.append(dict(path=path,pinned_git_blob=by[path]['sha'],sha256=sha(q),rows_or_lines_read=n,read='FULL_FILE; Git blob identity verified against pinned tree'))
    table('PR31_REQUIRED_FILES_READ.csv',records)
    out('GIT_STATUS_BEFORE.txt',command(['git','status','--short','--branch']));out('GIT_BRANCH_BEFORE.txt',command(['git','branch','-vv']))
    protected=[]
    for r in readcsv(PRIOR/'PROTECTED_HASHES.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
        if p.exists():protected.append(dict(path=r['path'],sha256_before=sha(p),bytes=p.stat().st_size))
    # Also protect every current original, including files never staged/tracked.
    already={r['path'] for r in protected}
    for p in EXP.rglob('*'):
        if p.is_file() and p.relative_to(ROOT).as_posix() not in already:protected.append(dict(path=p.relative_to(ROOT).as_posix(),sha256_before=sha(p),bytes=p.stat().st_size))
    table('PROTECTED_BEFORE.csv',protected)
    state=dict(pin=PIN,base=BASE,head=command(['git','rev-parse','HEAD']).strip(),index_sha256=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest(),date='2026-11-03',protected_paths=len(protected),scope='New audit and additive original-evidence sync only; never overwrite protected local originals/formal manuscript')
    out('BASELINE.json',json.dumps(state,indent=2));CACHE.mkdir(parents=True,exist_ok=True);print(json.dumps(state),flush=True)

def reconcile():
    tree=json.loads((OUT/'PINNED_GIT_TREE.json').read_text());remote=[r for r in tree['tree'] if r['type']=='blob' and r['path'].startswith(PREFIX)]
    local=[];byblob={};byraw={}
    for p in sorted(EXP.rglob('*')):
        if not p.is_file():continue
        data=p.read_bytes();norm=textnorm(data,p.suffix);r=dict(path=p.relative_to(ROOT).as_posix(),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),git_blob=blobid(data),normalized_sha256=hashlib.sha256(norm).hexdigest() if norm is not None else '',normalized_git_blob=blobid(norm) if norm is not None else '',crlf_count=data.count(b'\r\n') if norm is not None else '',office_lock=p.name.startswith('~$'),suffix=p.suffix.lower())
        local.append(r);byblob.setdefault(r['git_blob'],[]).append(r);byraw.setdefault(r['sha256'],[]).append(r)
        if norm is not None:byblob.setdefault(r['normalized_git_blob'],[]).append(dict(r,normalized_content=True))
    table('LOCAL_EXPERIMENT_MANIFEST.csv',local);bylocal={r['path']:r for r in local};rm=[]
    bynormalized={}
    for r in local:
        if r['normalized_sha256']:bynormalized.setdefault(r['normalized_sha256'],[]).append(r)
    for i,r in enumerate(remote):
        path=r['path'];suffix=Path(path).suffix;oid=r['sha'];matches=byblob.get(oid,[]);same=bylocal.get(path);q=CACHE/(oid+'.blob')
        if matches:
            m=next((m for m in matches if m['path']==path),matches[0]);p=ROOT/m['path'];data=p.read_bytes();data=textnorm(data,p.suffix) if m.get('normalized_content') else data;method='GIT_BLOB_IDENTICAL_LOCAL_CONTENT';cache=''
        else:
            if q.exists():data=q.read_bytes()
            else:
                o=h.gh('/git/blobs/'+oid);assert o.get('encoding')=='base64',path;data=base64.b64decode(o['content']);assert blobid(data)==oid,path;q.write_bytes(data)
            method='REMOTE_BLOB_FETCHED_AND_HASHED';cache=str(q)
        assert blobid(data)==oid,path
        pointer=re.fullmatch(rb'version https://git-lfs.github.com/spec/v1\noid sha256:([0-9a-f]{64})\nsize (\d+)\n?',data)
        norm=textnorm(data,suffix);rawsha=hashlib.sha256(data).hexdigest();actualsha=pointer[1].decode() if pointer else rawsha;actualbytes=int(pointer[2]) if pointer else len(data)
        aliases=byraw.get(actualsha,[])
        if same:
            status='SAME_BYTES' if same['sha256']==actualsha else ('CRLF_ONLY' if not pointer and same['normalized_sha256'] and same['normalized_sha256']==(hashlib.sha256(norm).hexdigest() if norm is not None else '') else 'SAME_PATH_CONTENT_CONFLICT')
        else:
            normalized_aliases=bynormalized.get(hashlib.sha256(norm).hexdigest(),[]) if norm is not None and not pointer else []
            status='REMOTE_PATH_ONLY_DUPLICATE_LOCAL_CONTENT' if aliases else ('REMOTE_PATH_ONLY_NEWLINE_EQUIVALENT_LOCAL_CONTENT' if normalized_aliases else 'REMOTE_ONLY_DISTINCT_CONTENT')
        rm.append(dict(path=path,git_blob=oid,git_tree_bytes=r.get('size',''),actual_bytes=actualbytes,content_sha256=actualsha,git_blob_sha256=rawsha,is_lfs=bool(pointer),normalized_sha256=hashlib.sha256(norm).hexdigest() if norm is not None and not pointer else '',local_same_path_sha256=same['sha256'] if same else '',local_same_path_bytes=same['bytes'] if same else '',status=status,local_content_aliases=';'.join(m['path'] for m in aliases),local_newline_equivalent_aliases=';'.join(m['path'] for m in (bynormalized.get(hashlib.sha256(norm).hexdigest(),[]) if norm is not None and not pointer else [])),verification=method,remote_cache=cache))
        if i%40==0:print('Remote reconciled',i+1,'/',len(remote),flush=True)
    table('REMOTE_EXPERIMENT_MANIFEST.csv',rm);byremote={r['path']:r for r in rm};two=[]
    for r in local:
        rr=byremote.get(r['path']);aliases=[x['path'] for x in rm if x['content_sha256']==r['sha256']]
        normalized_aliases=[x['path'] for x in rm if r['normalized_sha256'] and x['normalized_sha256']==r['normalized_sha256']]
        status=rr['status'] if rr else ('LOCAL_PATH_ONLY_ALREADY_REMOTE_CONTENT' if aliases else ('LOCAL_PATH_ONLY_NEWLINE_EQUIVALENT_REMOTE_CONTENT' if normalized_aliases else 'LOCAL_ONLY_DISTINCT_CONTENT'))
        two.append(dict(path=r['path'],presence='BOTH' if rr else 'LOCAL_ONLY',status=status,local_bytes=r['bytes'],local_sha256=r['sha256'],remote_bytes=rr['actual_bytes'] if rr else '',remote_sha256=rr['content_sha256'] if rr else '',normalized_local_sha256=r['normalized_sha256'],normalized_remote_sha256=rr['normalized_sha256'] if rr else '',remote_content_aliases=';'.join(aliases),office_lock=r['office_lock'],action='PRESERVE; sync decision separately registered'))
    for r in rm:
        if r['path'] not in bylocal:two.append(dict(path=r['path'],presence='REMOTE_ONLY',status=r['status'],local_bytes='',local_sha256='',remote_bytes=r['actual_bytes'],remote_sha256=r['content_sha256'],remote_content_aliases=r['local_content_aliases'],action='RETAIN_REMOTE; do not delete historical paths'))
    table('BIDIRECTIONAL_RECONCILIATION.csv',two)
    table('DUPLICATE_CONTENT_GROUPS.csv',[dict(sha256=s,bytes=v[0]['bytes'],local_copies=len(v),paths=';'.join(r['path'] for r in v)) for s,v in byraw.items() if len(v)>1])
    counts=dict(local_files=len(local),remote_files=len(rm),local_only_paths=sum(r['presence']=='LOCAL_ONLY' for r in two),remote_only_paths=sum(r['presence']=='REMOTE_ONLY' for r in two),both_paths=sum(r['presence']=='BOTH' for r in two),same_path_byte_count_difference=sum(r['presence']=='BOTH' and int(r['local_bytes'])!=int(r['remote_bytes']) for r in two),status=dict(collections.Counter(r['status'] for r in two)))
    out('RECONCILIATION_COUNTS.json',json.dumps(counts,indent=2));print(json.dumps(counts),flush=True)
if __name__=='__main__':
    if sys.argv[-1]=='intake':intake()
    elif sys.argv[-1]=='reconcile':reconcile()
