"""Publish only audit/build results on a PR2 child branch; no merges."""
import s35_sync as t
import sys,subprocess,json,shutil,base64
BRANCH='codex/methods-s35-final-sync-20261028'
REL='manuscript/workflow_audits/s35_final_sync_20261028'
def git(*args):return subprocess.check_output(['git',*args],cwd=t.T)

def prepare():
    assert git('branch','--show-current').decode().strip()==BRANCH
    p='manuscript/latex/sections/03_materials_methods.tex'
    assert git('show',t.REF+':'+p).replace(b'\r\n',b'\n')==(t.T/p).read_bytes().replace(b'\r\n',b'\n')
    shutil.copytree(t.A,t.T/REL,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.local_backups','remote_build','__pycache__'))
    shutil.copy2(t.A/'remote_build/main_elsevier.pdf',t.T/'manuscript/latex/main_elsevier.pdf')
    print('Copied scoped audit and exact PR-source PDF; PR2 approved Methods bytes unchanged.')

def check():
    changed=git('diff','--cached','--name-only').decode().splitlines()
    assert all(p in ['manuscript/PROJECT_HANDOFF_LOG.md','manuscript/latex/main_elsevier.pdf'] or p.startswith(REL+'/') for p in changed)
    assert not any(any(s in p.split('/') for s in ['.local_backups','remote_build','__pycache__']) for p in changed)
    p='manuscript/latex/sections/03_materials_methods.tex'
    assert git('show',t.REF+':'+p)==git('show',':'+p)
    print('Staged scope passed:',len(changed),'files; no approved scientific source diff against PR2.')

def pr():
    body='''## Approved Section3.5 synchronization and verification
Stacked on unmerged PR2; PR1 and PR2 remain unmerged. PR2 already contains the exact approved3.5, so this PR adds build/audit/handoff results without another Methods rewrite. Formal Windows source was patched only within3.5, preserving the entire3.1-3.4 prefix byte-for-byte.

Preserved A-D,3layers,thickness>=6mm,wire-cut dogbone and all approved method values. Table4 is automatic full-width booktabs with the approved unique label.

Read-only sources: A20/B10 registered valid HV0.2 rows confirmed; C/D point tables/counts not located. P01 A10-point selected statistic remains a distinct historical scope, not overwritten. XRD native settings checked for all four; Jiangxi files contain one completed slot each, not two completed replicates. Nominal machining dimensions are distinguished in the audit from actual report measurements. No raw/native evidence, models, figures or frozen outputs modified.

Full formal source compiled to21pages with0 fatal/undefined citations/undefined references/duplicate labels/overfullhbox;19 underfullhbox/2 overfullvbox preexisting. Default formal PDF is currently reader-locked: fresh source was converted to an audit-local temporary PDF; final default-file update is explicitly pending. Exact PR2 source separately compiles to21pages with0 fatal/undefined/duplicate/overfullhbox;27 underfullhbox/2 overfullvbox. Uploaded PDF matches this PR's source, not the distinct local newer preceding sections.

Full diff,source trace,count audit,protection hashes,build logs and renders: manuscript/workflow_audits/s35_final_sync_20261028/. Missing C/D counts and unconfirmed instrument/protocol fields remain visible; no invented metadata or new experiments. No CI workflow configured; local checks are not reported as CI success. Draft only; do not merge automatically.
'''
    found=t.api.gh('/pulls',params={'state':'open','head':'chenyifan030206-png:'+BRANCH})
    out=found[0] if found else t.api.gh('/pulls',method='POST',json={'title':'Section 3.5: formal-source sync, experimental provenance and compiled PDF review','head':BRANCH,'base':'review/s35-polish-20261028','draft':True,'body':body})
    receipt={'pr_url':out['html_url'],'number':out['number'],'draft':out['draft'],'merged':out.get('merged',False),'head_sha':out['head']['sha'],'base':out['base']['ref']}
    t.js('PUBLICATION_RECEIPT.json',receipt);print(json.dumps(receipt))

def verify():
    rec=json.loads((t.A/'PUBLICATION_RECEIPT.json').read_text());commit=git('rev-parse','HEAD').decode().strip()
    pull=t.api.gh('/pulls/'+str(rec['number']));assert pull['draft'] and not pull['merged'] and pull['head']['sha']==commit
    assert t.api.gh('')['private']
    for n in [1,2]:
        p=t.api.gh('/pulls/'+str(n));assert p['state']=='open' and not p['merged']
    p='manuscript/latex/main_elsevier.pdf';blob=git('rev-parse','HEAD:'+p).decode().strip()
    pointer=base64.b64decode(t.api.gh('/git/blobs/'+blob)['content']).decode()
    expected=t.sha(t.A/'remote_build/main_elsevier.pdf');assert 'oid sha256:'+expected in pointer
    rec.update({'head_sha':commit,'pr1_and_pr2_open_unmerged':True,'pdf_sha256_lfs_oid':expected,'pdf_bytes':(t.A/'remote_build/main_elsevier.pdf').stat().st_size,'remote_lfs_pointer_verified':True,'full_remote_pdf_redownloaded':False,'ci_check_runs':len(t.api.gh('/commits/'+commit+'/check-runs')['check_runs'])})
    formal=t.A/'BUILD_formal.json'
    if formal.exists():
        f=json.loads(formal.read_text());assert f['success'] and t.sha(t.L/'main_elsevier.pdf')==f['pdf_sha256']
        rec.update({'formal_default_pdf_updated':True,'formal_default_pdf_sha256':f['pdf_sha256'],'formal_pages':f['pages'],'formal_counts':f['counts']})
    t.js('PUBLICATION_RECEIPT.json',rec);print(json.dumps(rec))

if __name__=='__main__':{'prepare':prepare,'check':check,'pr':pr,'verify':verify}[sys.argv[1]]()
