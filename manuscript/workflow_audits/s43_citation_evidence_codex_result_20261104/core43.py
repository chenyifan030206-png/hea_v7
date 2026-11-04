"""Issue36 research-copy only; auth confined to GitHub, public sources unauthenticated."""
from pathlib import Path
import sys,os,re,csv,json,hashlib,base64,subprocess,collections,difflib
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/ad_experimental_provenance_reconciliation_20261103'))
from reconcile_core import h,git,G,sha,command,blobid
PIN='51b2efbc6a5f6e52ea30e6543a1591924c359dab';BASE='research/s43-citation-claim-gate-20261104';BRANCH='codex/s43-full-citation-validation-20261104'
PREFIX='manuscript/workflow_audits/s43_citation_evidence_codex_request_20261104/'
CACHE=Path.home()/'.codex/task_sources/hea_s43_citations_20261104'
def out(n,s):
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def table(n,rows):
    rows=list(rows)
    if not rows:return
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def readcsv(p):return list(csv.DictReader(Path(p).open(encoding='utf-8-sig',newline='')))
def intake():
    assert not (OUT/'BASELINE.json').exists();assert h.gh('')['private'];pr=h.gh('/pulls/37');assert pr['head']['sha']==PIN and pr['draft'] and not pr['merged']
    out('ISSUE36.md',h.gh('/issues/36')['body']);out('PR37.md',pr['body']);tree=h.gh('/git/trees/'+PIN,params={'recursive':'1'});assert not tree.get('truncated');out('PINNED_TREE.json',json.dumps(tree))
    for r in tree['tree']:
        if r['type']=='blob' and r['path'].startswith(PREFIX):
            data=base64.b64decode(h.gh('/git/blobs/'+r['sha'])['content']);assert blobid(data)==r['sha'];p=OUT/'intake'/Path(r['path']).name;p.parent.mkdir(exist_ok=True);p.write_bytes(data)
    paths=[]
    for r in readcsv(ROOT/'manuscript/workflow_audits/ad_experimental_provenance_reconciliation_20261103/PROTECTED_HASHES.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
        if p.exists():paths.append(dict(path=r['path'],sha256_before=sha(p),bytes=p.stat().st_size))
    table('PROTECTED_BEFORE.csv',paths);out('GIT_STATUS_BEFORE.txt',command(['git','status','--short','--branch']))
    b=dict(date='2026-11-04',pin=PIN,source_baseline='3051ca2b90e9b0af4f4b2577fd0b5de53419c66d',head=command(['git','rev-parse','HEAD']).strip(),index_sha256=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest(),protected_files=len(paths),scope='New audit/research author copy only; no build or formal writes');out('BASELINE.json',json.dumps(b,indent=2));CACHE.mkdir(parents=True,exist_ok=True)
    print(json.dumps(b),flush=True)
if __name__=='__main__':intake()
