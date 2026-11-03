"""Research-only intake and hash protection. No formal manuscript/science writes."""
from pathlib import Path
import os,sys,re,csv,json,hashlib,subprocess,base64,time
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent;LATEX=ROOT/'manuscript/latex'
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s42_author_final_integration_20261102'))
from core42 import h,git,G,sha,command
PIN='53b2295793cfc68b9b3dfa6de49a05ef1817e513';BASE='planning/s43-s45-unified-mechanism-lit-search-20261103'
PREFIX='manuscript/workflow_audits/s43_s45_unified_mechanism_literature_20261103/'
CACHE=Path(os.environ['USERPROFILE'])/'.codex/task_sources/hea_s43_20261103'
def out(name,text):
    p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
def table(name,rows):
    rows=list(rows)
    if not rows:return
    p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def readcsv(p):return list(csv.DictReader(Path(p).open(encoding='utf-8-sig',newline='')))
def intake():
    assert not (OUT/'BASELINE.json').exists();assert h.gh('')['private'];p=h.gh('/pulls/30');assert p['head']['sha']==PIN and not p['merged']
    for row in h.gh('/git/trees/'+PIN,params={'recursive':'1'})['tree']:
        if row['type']=='blob' and row['path'].startswith(PREFIX):
            dest=OUT/'intake'/Path(row['path']).name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(base64.b64decode(h.gh('/git/blobs/'+row['sha'])['content']))
    out('GIT_STATUS_BEFORE.txt',command(['git','status','--short','--branch']));out('GIT_BRANCH_BEFORE.txt',command(['git','branch','-vv']))
    paths=set()
    prior=ROOT/'manuscript/workflow_audits/s42_author_final_integration_20261102/PROTECTED_BEFORE.csv'
    for r in readcsv(prior):
        x=Path(r['path']);x=x if x.is_absolute() else ROOT/x
        if x.exists():paths.add(x)
    for d in [LATEX/'exp',LATEX/'sections',LATEX/'figures',LATEX/'bib',ROOT/'models',ROOT/'data/releases']:
        if d.exists():paths.update(p for p in d.rglob('*') if p.is_file())
    paths.update([ROOT/'manuscript/PROJECT_HANDOFF_LOG.md',ROOT/'manuscript/REPOSITORY_MANAGEMENT.md',LATEX/'main_elsevier.tex',LATEX/'main_elsevier.pdf'])
    table('PROTECTED_BEFORE.csv',[dict(path=p.relative_to(ROOT).as_posix() if p.is_relative_to(ROOT) else str(p),sha256_before=sha(p),bytes=p.stat().st_size) for p in sorted(paths) if p.exists()])
    b=dict(date='2026-11-03',head=command(['git','rev-parse','HEAD']).strip(),index_sha256=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest(),handoff_pin=PIN,protected_count=len(paths),scope='New audit directory only; no formal build or handoff edits',external_fulltext_cache=str(CACHE));out('BASELINE.json',json.dumps(b,indent=2));CACHE.mkdir(parents=True,exist_ok=True);print(json.dumps(b),flush=True)
if __name__=='__main__':intake()
