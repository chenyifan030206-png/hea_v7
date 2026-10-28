"""Scoped transport and publication receipt; never stage the author workspace."""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys,base64
from s34_task import A,T,BASE,BRANCH,START,END,gh,sha

REL='manuscript/workflow_audits/s34_final_integration_20261028'
def git(*args):
    return subprocess.check_output(['git',*args],cwd=T)

def prepare():
    assert git('branch','--show-current').decode().strip()==BRANCH
    dest=T/REL
    shutil.copytree(A,dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.local_backups','_sync_runtime','remote_build','__pycache__'))
    pdf=A/'remote_build/main_elsevier.pdf'
    target=T/'manuscript/latex/main_elsevier.pdf'
    shutil.copy2(pdf,target)
    assert sha(target)=='4d8abecc95c412c55b715199b3e87bd0bc4628bc45a48b739292af7830063039'
    print('Copied scoped audit and exact-PR PDF, not the distinct formal-author PDF.')

def staged():
    p='manuscript/latex/sections/03_materials_methods.tex'
    old=git('show',BASE+':'+p);new=git('show',':'+p)
    assert old.split(START)[0]==new.split(START)[0]
    assert old.split(END)[1]==new.split(END)[1]
    p='manuscript/latex/bib/references.bib'
    old=git('show',BASE+':'+p);new=git('show',':'+p)
    assert new.startswith(old)
    allowed=['manuscript/PROJECT_HANDOFF_LOG.md',p,'manuscript/latex/sections/03_materials_methods.tex','manuscript/latex/main_elsevier.pdf']
    files=git('diff','--cached','--name-only').decode().splitlines()
    assert all(x in allowed or x.startswith(REL+'/') for x in files)
    assert not any(any(s in x.split('/') for s in ['.local_backups','remote_build','__pycache__','_sync_runtime']) for x in files)
    print(json.dumps({'staged_files':len(files),'other_subsections_byte_identical_in_git_blobs':True,'old_bib_bytes_preserved':True,'paths_scope_passed':True}))

def pr():
    body='''## Scope
Source-first Methods 3.4 integration from the author-approved handoff, with two verified bibliography additions. No other scientific subsection, figure, dataset, frozen score/rank/profile or experimental source changed.

## Evidence and checks
- Frozen pool: 75,884 grid entries + one quaternary baseline = 75,885. Narrow review-window intersection: 30,271, using the approved Ni lower bound 23 at.%. A/B/C satisfy both; D remains in the frozen pool but exceeds the narrow Ni/(Al+Ti) upper bound (34/6 = 5.67 > 5).
- Source weights, penalties, T1–T5, 200-draw sensitivity protocol and seed verified read-only. No training, candidate screening, SHAP or sensitivity rerun.
- Li 2022 (10.1016/j.matdes.2022.111186) and Zeng 2022 (10.1063/5.0109491) support constrained-space methodology, not the project's numeric limits. Publisher/Crossref checks and access limitations recorded.
- Complete XeLaTeX/BibTeX build of this exact PR: 20 pages; fatal/undefined citation/undefined reference/duplicate labels = 0. Existing 0.22649 pt overflow in unchanged S3.5 retained; no added overflow. Formula and Table 3 pages rendered and checked.

## Baseline distinction / open issues
Original repository master predates the author's P04–P08 source. Other subsections are preserved byte-for-byte against this repository's baseline; they are not replaced from the separate review repository. The formal local source builds to 21 pages; the uploaded 20-page PDF corresponds exactly to this PR. Existing S4 seven-VC wording, S3.5 placeholder and an old Zhang DOI alias remain outside scope. No CI workflow exists in the base repository; do not interpret missing CI as passing CI.

## Deliverables
Audit and complete final section: `manuscript/workflow_audits/s34_final_integration_20261028/`. PDF: `manuscript/latex/main_elsevier.pdf` (LFS). Detailed citation, numeric, hash, render and full build-log records included.

Draft for author review only. Do not merge automatically.
'''
    found=gh('/pulls',params={'state':'open','head':'chenyifan030206-png:'+BRANCH})
    if found: out=found[0]
    else: out=gh('/pulls',method='POST',json={'title':'Methods 3.4: author baseline integration and verified constrained-design references','head':BRANCH,'base':'master','draft':True,'body':body})
    assert out['draft'] and not out.get('merged',False)
    receipt={'pr_url':out['html_url'],'number':out['number'],'head_sha':out['head']['sha'],'base':out['base']['ref'],'draft':out['draft'],'merged':out.get('merged',False)}
    (A/'PUBLICATION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt))

def verify():
    commit=git('rev-parse','HEAD').decode().strip()
    receipt=json.loads((A/'PUBLICATION_RECEIPT.json').read_text())
    pull=gh('/pulls/'+str(receipt['number']))
    assert pull['head']['sha']==commit and pull['draft'] and not pull['merged']
    assert gh('')['private']
    path='manuscript/latex/main_elsevier.pdf'
    blob=git('rev-parse','HEAD:'+path).decode().strip()
    obj=gh('/git/blobs/'+blob)
    pointer=base64.b64decode(obj['content']).decode()
    expected=sha(A/'remote_build/main_elsevier.pdf')
    assert 'oid sha256:'+expected in pointer
    assert 'size '+str((A/'remote_build/main_elsevier.pdf').stat().st_size) in pointer
    checks=gh('/commits/'+commit+'/check-runs')
    receipt.update({'head_sha':commit,'repository_private':True,'remote_pdf_lfs_oid':expected,'remote_pdf_size':(A/'remote_build/main_elsevier.pdf').stat().st_size,'remote_git_blob_matches':True,'remote_full_pdf_redownloaded':False,'ci_check_runs':len(checks['check_runs']),'ci_status':'No configured workflow/check run; local executed build checks passed','formal_local_pdf_pages':21,'exact_pr_pdf_pages':20})
    (A/'PUBLICATION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt))

if __name__=='__main__':{'prepare':prepare,'staged':staged,'pr':pr,'verify':verify}[sys.argv[1]]()
