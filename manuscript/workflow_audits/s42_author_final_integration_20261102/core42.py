"""Source-first author-locked Section4.2 intake, no model/data mutations."""
from pathlib import Path
import sys,os,re,csv,json,hashlib,subprocess,shutil,base64,time
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent;LATEX=ROOT/'manuscript/latex'
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s41_author_final_integration_20261102'))
from core24 import h,git,G,deps,sha,command
PIN='20d5f5e441cdb3855463094fe3826efce8b50d0c';BASE='codex/s42-author-locked-handoff-20261102'
PREFIX='manuscript/workflow_audits/s42_author_locked_codex_handoff_20261102/'
def out(name,text):(OUT/name).write_text(text,encoding='utf-8')
def table(name,rows):
    rows=list(rows)
    if not rows:return
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def readcsv(p):return list(csv.DictReader(Path(p).open(encoding='utf-8-sig',newline='')))
def intake():
    assert not (OUT/'BASELINE.json').exists(),'Do not overwrite initial baseline'
    assert h.gh('')['private'];pr=h.gh('/pulls/27');assert pr['head']['sha']==PIN and not pr['merged']
    dest=OUT/'intake';dest.mkdir(exist_ok=True);traces=[]
    for row in h.gh('/git/trees/'+PIN,params={'recursive':'1'})['tree']:
        if row['type']=='blob' and row['path'].startswith(PREFIX):
            p=dest/Path(row['path']).name;p.write_bytes(base64.b64decode(h.gh('/git/blobs/'+row['sha'])['content']))
            traces.append(dict(source_path=row['path'],revision=PIN,sha256=sha(p),role='Author-approved handoff; read-only'))
    for name,args in [('GIT_STATUS_BEFORE.txt',['git','status','--short','--branch']),('GIT_BRANCH_BEFORE.txt',['git','branch','-vv']),('GIT_LFS_BEFORE.txt',['git','lfs','env'])]:out(name,command(args))
    active,missing=deps();assert not missing,missing
    backup=Path(os.environ['USERPROFILE'])/'.codex/task_backups'/('hea_v7_s42_20261102_'+str(int(time.time())));backup.mkdir(parents=True)
    paths=set(active)|{LATEX/'main_elsevier.pdf',ROOT/'manuscript/PROJECT_HANDOFF_LOG.md'}
    paths.update(LATEX/('main_elsevier.'+x) for x in ['log','aux','bbl','blg','fls','fdb_latexmk'])
    for p in paths:
        if p.exists():q=backup/p.relative_to(ROOT);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    table('RECOVERABLE_BACKUP_MANIFEST.csv',[dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),bytes=p.stat().st_size,backup=str(backup/p.relative_to(ROOT))) for p in sorted(paths) if p.exists()])
    protect=[];prior=ROOT/'manuscript/workflow_audits/fig4_float_placement_fix_20261102/PROTECTED_HASHES.csv'
    for r in readcsv(prior):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
        if p.exists():protect.append(dict(path=r['path'],sha256=sha(p),role='AUTHORIZED_TARGET' if p in [LATEX/'sections/04_results_discussion.tex',LATEX/'main_elsevier.pdf'] else 'PROTECTED'))
    table('PROTECTED_BEFORE.csv',protect)
    pages=int(re.search(r'Pages:\s+(\d+)',command(['pdfinfo',str(LATEX/'main_elsevier.pdf')])).group(1))
    v=dict(date='2026-11-02',handoff_commit=PIN,local_head=command(['git','rev-parse','HEAD']).strip(),index_sha256=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest(),backup_root=str(backup),pdf_sha256=sha(LATEX/'main_elsevier.pdf'),pages=pages,protected_files=len(protect))
    out('BASELINE.json',json.dumps(v,indent=2));table('SOURCE_TRACE_MAP.csv',traces+[dict(source_path=p.relative_to(ROOT).as_posix(),revision='LATEST_LOCAL_FORMAL',sha256=sha(p),role='Active manuscript baseline') for p in sorted(active)])
    pr26=h.gh('/pulls/26');t=h.gh('/git/trees/'+pr26['head']['sha'],params={'recursive':'1'})
    sub=dest/'pr26_provenance_only';sub.mkdir(exist_ok=True)
    for row in t['tree']:
        if row['type']=='blob' and row['path'].startswith('manuscript/workflow_audits/s42_figure_logic_literature_draft_20261102/'):
            if Path(row['path']).suffix.lower() in ['.md','.csv','.py','.json']:
                p=sub/Path(row['path']).name;p.write_bytes(base64.b64decode(h.gh('/git/blobs/'+row['sha'])['content']))
    print(json.dumps(v),flush=True)
if __name__=='__main__':intake()
