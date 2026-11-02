"""Bound Figure4 float height; preserve scientific image and all manuscript text."""
from pathlib import Path
import sys,subprocess,shutil,json,csv,hashlib,time,re
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent;LATEX=ROOT/'manuscript/latex'
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s41_author_final_integration_20261102'))
from core24 import sha,table as oldtable,command,h,git,G
def table(name,rows):
    rows=list(rows)
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def intake():
    assert not (OUT/'BASELINE.json').exists()
    paths=['manuscript/latex/figures/fig4/fig4_data_task_role.tex','manuscript/latex/main_elsevier.pdf','manuscript/latex/main_elsevier.log','manuscript/PROJECT_HANDOFF_LOG.md']
    for rel in paths:
        p=ROOT/rel;q=OUT/'.local_backup'/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    prior=ROOT/'manuscript/workflow_audits/s41_author_final_integration_20261102/PROTECTED_HASHES.csv'
    protected=[]
    for r in csv.DictReader(prior.open(encoding='utf-8-sig')):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
        role='AUTHORIZED_TARGET' if r['path'] in paths[:2] else 'PROTECTED'
        protected.append(dict(path=r['path'],sha256=sha(p),role=role))
    table('PROTECTED_BEFORE.csv',protected)
    v=dict(head=command(['git','rev-parse','HEAD']).strip(),index_sha256=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest(),pdf_sha256=sha(LATEX/'main_elsevier.pdf'),image_sha256=sha(LATEX/'figures/fig4/fig4.png'),parent_commit='b9da3757bc93674e3d7d42136a06f6c563af1754')
    (OUT/'BASELINE.json').write_text(json.dumps(v,indent=2),encoding='utf-8');print(json.dumps(v))
def build():
    args=['latexmk','-g','-xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error','main_elsevier.tex'];started=time.time()
    with (OUT/'BUILD_CONSOLE.log').open('wb') as f:r=subprocess.run(args,cwd=LATEX,stdout=f,stderr=subprocess.STDOUT)
    for ext in ['log','blg','aux','bbl','fls','fdb_latexmk']:shutil.copy2(LATEX/('main_elsevier.'+ext),OUT/('main_elsevier.'+ext))
    v=dict(command=' '.join(args),exit_code=r.returncode,start_unix=started,finish_unix=time.time(),pdf_sha256=sha(LATEX/'main_elsevier.pdf'),pdf_bytes=(LATEX/'main_elsevier.pdf').stat().st_size,fresh=(LATEX/'main_elsevier.pdf').stat().st_mtime>=started)
    (OUT/'BUILD_RESULT.json').write_text(json.dumps(v,indent=2),encoding='utf-8');print(json.dumps(v),flush=True);assert r.returncode==0 and v['fresh']
if __name__=='__main__':globals()[sys.argv[1]]()
