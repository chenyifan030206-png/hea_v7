"""Issue39 source-first integration; preserve the dirty author's checkout and source bytes."""
from pathlib import Path
import sys,os,re,csv,json,hashlib,base64,subprocess,collections,difflib,shutil
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent;LATEX=ROOT/'manuscript/latex'
PRIOR=ROOT/'manuscript/workflow_audits/s43_citation_evidence_codex_result_20261104'
sys.path.insert(0,str(PRIOR))
from core43 import h,git,G,sha,command,blobid,readcsv
PIN='a9f3864bd710c68491ba3b015dd979bf23f5afe4';REF='handoff/s43-author-approved-20261104';BRANCH='codex/s43-final-integration-20261104'
PREFIX='manuscript/workflow_audits/s43_author_approved_handoff_20261104/'
CACHE=Path.home()/'.codex/task_sources/hea_s43_integration_20261104'
S4='manuscript/latex/sections/04_results_discussion.tex';BIB='manuscript/latex/bib/references.bib';WRAP='manuscript/latex/figures/fig7/fig7.tex';PDF='manuscript/latex/main_elsevier.pdf';HAND='manuscript/PROJECT_HANDOFF_LOG.md'
ALLOWED={S4,BIB,WRAP,PDF,HAND}
def out(n,s):
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def table(n,rows):
    rows=list(rows);p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
    if rows:
        with p.open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def backup_path(rel):return OUT/'backups'/rel
def split_s43(data):
    a=data.index(b'\\subsection{SHAP-based descriptor attribution of task-wise surrogate responses}')
    b=data.index(b'\\subsection{',a+12);return data[:a],data[a:b],data[b:]
def intake():
    assert not (OUT/'BASELINE.json').exists();assert h.gh('')['private'];assert h.gh('/git/ref/heads/'+REF)['object']['sha']==PIN
    CACHE.mkdir(parents=True,exist_ok=True)
    out('ISSUE39.md',h.gh('/issues/39')['body']);tree=h.gh('/git/trees/'+PIN,params={'recursive':'1'});assert not tree.get('truncated');out('PINNED_TREE.json',json.dumps(tree))
    for n in ['README.md','CODEX_FORMAL_INTEGRATION_INSTRUCTIONS.md','SECTION_4_3_AUTHOR_APPROVED_ZH.md']:
        p=OUT/'intake'/n;expected=next(r['sha'] for r in tree['tree'] if r['path']==PREFIX+n)
        if p.exists() and blobid(p.read_bytes())==expected:continue
        r=h.gh('/contents/'+PREFIX+n,params={'ref':PIN});d=base64.b64decode(r['content']);assert blobid(d)==expected;p.parent.mkdir(exist_ok=True);p.write_bytes(d)
    source=OUT/'intake/SECTION_4_3_AUTHOR_APPROVED_ZH.md';out('AUTHOR_APPROVED_SOURCE_SHA256.txt',sha(source)+'  '+PREFIX+source.name+' @ '+PIN+'\n')
    protected=[]
    for r in readcsv(PRIOR/'PROTECTED_BEFORE.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
        if p.exists():
            try:rel=p.relative_to(ROOT).as_posix()
            except ValueError:rel=str(p)
            protected.append(dict(path=rel,sha256_before=sha(p),bytes=p.stat().st_size,allowed_change=rel in ALLOWED))
    table('PROTECTED_HASHES_BEFORE.csv',protected)
    extra=['manuscript/latex/main_elsevier.tex','manuscript/latex/sections/01_introduction.tex','manuscript/latex/sections/02_collaborative_screening_framework.tex','manuscript/latex/sections/03_materials_methods.tex','manuscript/REPOSITORY_MANAGEMENT.md']
    extras=[str(p.relative_to(ROOT)).replace('\\','/') for p in LATEX.glob('main_elsevier.*') if p.suffix in ['.log','.aux','.bbl','.blg','.out','.fdb_latexmk','.fls']]
    backs=[]
    for rel in sorted(ALLOWED|set(extra)|set(extras)):
        p=ROOT/rel
        if p.exists():q=backup_path(rel);q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q);assert sha(p)==sha(q);backs.append(dict(source=rel,backup=q.relative_to(OUT).as_posix(),sha256=sha(q),bytes=q.stat().st_size))
    table('RECOVERY_BACKUP_MANIFEST.csv',backs)
    out('GIT_STATUS_BEFORE.txt',command(['git','status','--short','--branch']));out('GIT_BRANCH_BEFORE.txt',command(['git','branch','-vv']))
    b=dict(head=command(['git','rev-parse','HEAD']).strip(),branch=command(['git','branch','--show-current']).strip(),index_sha256=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest(),pin=PIN,date='2026-11-04',allowed=sorted(ALLOWED),protected_count=len(protected))
    out('BASELINE.json',json.dumps(b,indent=2));out('BASELINE_STATUS.md','# Source-first baseline\n\n'+json.dumps(b,indent=2)+'\n\nOriginal dirty status and moved/missing experiment paths retained; do not stage them. Current4.3 is the old formal version, so replacing only that subsection is an authorized update, not a rollback of local4.1/4.2/4.4. Recoverable exact-byte snapshots are in local-only backups/.\n')
    print(json.dumps(b),flush=True)
if __name__=='__main__':intake()
