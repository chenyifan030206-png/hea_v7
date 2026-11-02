"""Add actual remote-download and inherited-CI diagnostics to the same unmerged PR."""
from task41 import *
def run():
    v=json.loads((OUT/'PUBLICATION_RESULT.json').read_text());parent=v['commit'];branch=v['branch']
    pr=h.gh('/pulls/'+str(v['number']));assert pr['head']['sha']==parent and pr['draft'] and not pr['merged']
    names=['verify_remote41.py','close41.py','CI_INHERITED_FAILURE.log','CI_INITIAL_STATUS.csv','INHERITED_CI_BASELINE_MISMATCH.csv','REMOTE_PDF_AND_INITIAL_CI_VERIFICATION.json','GITHUB_DELIVERY_STATUS.md']
    paths=[OUT/n for n in names];assert all(p.exists() for p in paths)
    table('CLOSURE_FILES_PUBLISHED.csv',[dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),role='Actual remote PDF / CI evidence; no scientific source change') for p in paths]);paths.append(OUT/'CLOSURE_FILES_PUBLISHED.csv')
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s41-closure-index');git('read-tree',parent,env=env)
    for p in paths:
        rel=p.relative_to(ROOT).as_posix();blob=git('hash-object','-w','--stdin',data=p.read_bytes());git('update-index','--add','--cacheinfo','100644,'+blob+','+rel,env=env)
    tree=git('write-tree','--missing-ok',env=env);commit=git('commit-tree',tree,'-p',parent,'-m','audit: record verified remote PDF and inherited stale-hash CI failure')
    changed=git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines();assert all(p.startswith('manuscript/workflow_audits/s41_local_final_build_20261102/') for p in changed)
    git('update-ref','refs/heads/'+branch,commit,parent);print(git('push','origin','refs/heads/'+branch+':refs/heads/'+branch),flush=True)
    v.update(implementation_commit=parent,commit=commit,pdf_download='https://github.com/chenyifan030206-png/hea_v7/raw/'+commit+'/manuscript/latex/main_elsevier.pdf',closure_audit_only=True)
    out('PUBLICATION_RESULT.json',json.dumps(v,indent=2));print(json.dumps(v),flush=True)
if __name__=='__main__':run()
