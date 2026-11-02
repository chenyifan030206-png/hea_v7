"""Author-locked S4.1 intake and protected local integration support (PR24)."""
from pathlib import Path
import sys, os, re, csv, json, hashlib, subprocess, shutil, base64
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
LATEX=ROOT/'manuscript/latex'
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s41_local_final_build_20261102'))
from task41 import h, git, G, deps
PIN='b3725bdc0ce480794df2e5142f9b196365d9dae8'
BASE='codex/s41-author-approved-integration-handoff-20261102'
PREFIX='manuscript/workflow_audits/s41_author_text_cold_handoff_20261102/'
def sha(p):
    d=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):d.update(b)
    return d.hexdigest()
def table(name,rows):
    rows=list(rows)
    if not rows:return
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def out(name,text):(OUT/name).write_text(text,encoding='utf-8')
def readcsv(p):return list(csv.DictReader(Path(p).open(encoding='utf-8-sig',newline='')))
def command(args):return subprocess.check_output(args,cwd=ROOT,stderr=subprocess.STDOUT).decode('utf-8',errors='replace')
def intake():
    assert not (OUT/'BASELINE.json').exists(),'Do not overwrite the initial baseline'
    assert h.gh('')['private']
    pr=h.gh('/pulls/24');assert pr['head']['sha']==PIN and not pr['merged']
    dest=OUT/'intake';dest.mkdir(exist_ok=True)
    traces=[]
    for row in h.gh('/git/trees/'+PIN,params={'recursive':'1'})['tree']:
        if row['type']=='blob' and row['path'].startswith(PREFIX):
            data=base64.b64decode(h.gh('/contents/'+row['path'],params={'ref':PIN})['content'])
            p=dest/Path(row['path']).name;p.write_bytes(data)
            traces.append(dict(source_path=row['path'],revision=PIN,sha256=sha(p),used_for='PR24 author approval and complete execution instructions'))
    for name,args in [('GIT_STATUS_BEFORE.txt',['git','status','--short','--branch']),('GIT_BRANCH_BEFORE.txt',['git','branch','-vv']),('GIT_LFS_BEFORE.txt',['git','lfs','env'])]:out(name,command(args))
    active,missing=deps();assert not missing,missing
    backups=set(active)|{LATEX/'main_elsevier.pdf',ROOT/'manuscript/PROJECT_HANDOFF_LOG.md'}
    backups.update(LATEX/('main_elsevier'+x) for x in ['.aux','.bbl','.blg','.log','.fls','.fdb_latexmk'])
    for p in sorted(backups):
        if p.exists():
            q=OUT/'.local_backup'/p.relative_to(ROOT);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    table('RESTORABLE_BACKUP_MANIFEST.csv',[dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),bytes=p.stat().st_size) for p in sorted(backups) if p.exists()])
    protect=set(active)
    prior=ROOT/'manuscript/workflow_audits/s41_local_final_build_20261102/PROTECTED_BEFORE.csv'
    for r in readcsv(prior):
        p=ROOT/r['path']
        if p.exists():protect.add(p)
    for d in ['models','data/releases','manuscript/latex/exp']:
        protect.update(p for p in (ROOT/d).rglob('*') if p.is_file())
    allowed={LATEX/'sections/04_results_discussion.tex',LATEX/'bib/references.bib',LATEX/'main_elsevier.pdf'}
    table('PROTECTED_BEFORE.csv',[dict(path=p.relative_to(ROOT).as_posix() if p.is_relative_to(ROOT) else str(p),sha256=sha(p),role='AUTHORIZED_TARGET' if p in allowed else 'PROTECTED') for p in sorted(protect)])
    table('SOURCE_TRACE_MAP.csv',traces+[dict(source_path=p.relative_to(ROOT).as_posix(),revision='LATEST_LOCAL_FORMAL',sha256=sha(p),used_for='Source-first dependency and baseline') for p in sorted(active)])
    pages=int(re.search(r'Pages:\s+(\d+)',command(['pdfinfo',str(LATEX/'main_elsevier.pdf')])).group(1))
    baseline=dict(pr24_commit=PIN,local_head=command(['git','rev-parse','HEAD']).strip(),index_sha256=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest(),pdf_sha256=sha(LATEX/'main_elsevier.pdf'),pages=pages,dependencies=len(active),protected_count=len(protect))
    out('BASELINE.json',json.dumps(baseline,indent=2));print(json.dumps(baseline),flush=True)
if __name__=='__main__':intake()
