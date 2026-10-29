"""Source-first PR8/9 reconciliation without rolling back later PR11 fixes."""
from pathlib import Path
import sys,json,csv,hashlib,subprocess,shutil,base64,os
ROOT=Path(__file__).resolve().parents[3];A=Path(__file__).resolve().parent
OLD=ROOT/'manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029'
PREV=ROOT/'manuscript/workflow_audits/pr11_final_reference_revision_20261029'
sys.path.insert(0,str(OLD));from execution import h
G=OLD/'.local_publication.git'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def table(name,rows):
    with (A/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def git(*args,data=None,env=None):
    p=subprocess.run(['git','--git-dir='+str(G),*args],cwd=ROOT,input=data,capture_output=True,env=env)
    if p.returncode:raise RuntimeError(p.stderr.decode(errors='replace')[-1500:])
    return p.stdout.decode('utf-8',errors='replace').strip()
def intake():
    assert h.gh('')['private'];info={};intake=[]
    (A/'GIT_STATUS_BEFORE.txt').write_text(subprocess.check_output(['git','status','--short','--branch'],cwd=ROOT).decode('utf-8',errors='replace'),encoding='utf-8')
    (A/'GIT_BRANCHES_BEFORE.txt').write_text(subprocess.check_output(['git','branch','-vv'],cwd=ROOT).decode('utf-8',errors='replace'),encoding='utf-8')
    backup=[];L=ROOT/'manuscript/latex'
    paths=[L/'main_elsevier.tex',L/'main_elsevier.pdf',L/'bib/references.bib',L/'supplementary_information.tex',ROOT/'manuscript/PROJECT_HANDOFF_LOG.md']
    for d in ['sections','figures','tables','styles']:
        if (L/d).exists():paths.extend(p for p in (L/d).rglob('*') if p.is_file() and p.suffix in ['.tex','.cls','.sty','.bib'])
    for p in dict.fromkeys(paths):
        if not p.exists():continue
        rel=p.relative_to(ROOT);dest=A/'.local_backup'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
        assert digest(dest)==digest(p);backup.append({'path':rel.as_posix(),'sha256':digest(p),'bytes':p.stat().st_size,'backup':dest.relative_to(A).as_posix()})
    table('RECOVERABLE_BACKUP_MANIFEST.csv',backup)
    protect=[]
    for r in csv.DictReader((PREV/'PROTECTED_AFTER.csv').open(encoding='utf-8-sig')):
        p=ROOT/r['path'];protect.append({'path':r['path'],'sha256':digest(p)})
    table('PROTECTED_BEFORE.csv',protect)
    for n in [8,9,11]:
        pr=h.gh('/pulls/'+str(n));info[str(n)]={'branch':pr['head']['ref'],'sha':pr['head']['sha'],'merged':pr['merged'],'draft':pr['draft']}
        print('PR',n,info[str(n)],flush=True)
        if n in [8,9]:
            print(git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+pr['head']['ref']+':refs/remotes/origin/'+pr['head']['ref']),flush=True)
    (A/'REMOTE_REVISIONS.json').write_text(json.dumps(info,indent=2),encoding='utf-8')
    dirs={8:('manuscript/workflow_audits/ch1_3_bibliography_global_20261029/',['AUDIT_REPORT.md','CITED_REFERENCE_IDENTITY_MATRIX.csv']),9:('manuscript/workflow_audits/ch1_3_citation_sequence_pdf_review_20261029/',['README.md','PDF_AND_CITATION_QA.md','FORMAL_PDF_LOCAL_APPLY.md','TWO_PDF_VERSIONS_REUSE_AND_REPLACEMENT_MATRIX.csv','PREDICTED_CITATION_ORDER_FROM_SOURCE.csv','PROPOSED_FORMAL_NEW_SOURCES.bib'])}
    for n,(prefix,files) in dirs.items():
        for name in files:
            p=prefix+name;d=h.gh('/contents/'+p,params={'ref':info[str(n)]['sha']});data=base64.b64decode(d['content']);out=A/'upstream_review_material'/('PR'+str(n))/name;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(data)
            intake.append({'pr':n,'source_commit':info[str(n)]['sha'],'source_path':p,'local_path':out.relative_to(A).as_posix(),'sha256':digest(out)})
    table('UPSTREAM_REVIEW_SOURCE_MAP.csv',intake)
    print('Backup and intake completed',len(backup),len(intake))
if __name__=='__main__':intake()
