"""Publish remote verification and CI diagnostics as an audit-only follow-up."""
from core24 import *
def run():
    v=json.loads((OUT/'PUBLICATION_RESULT.json').read_text());parent=v['commit'];pr=h.gh('/pulls/'+str(v['number']))
    assert pr['head']['sha']==parent and pr['draft'] and not pr['merged']
    boundaries=[]
    for rel,marker in [('manuscript/latex/sections/04_results_discussion.tex',b'\\subsection{Feature-optimized'),('manuscript/latex/sections/03_materials_methods.tex',b'\\subsection{Candidate prioritization')]:
        a=(OUT/'.local_backup'/rel).read_bytes().split(marker,1)[1];b=(ROOT/rel).read_bytes().split(marker,1)[1]
        assert a==b;boundaries.append(dict(path=rel,boundary=marker.decode(),before_sha256=hashlib.sha256(a).hexdigest(),after_sha256=hashlib.sha256(b).hexdigest(),byte_identical=True))
    table('SECTION_BOUNDARY_HASHES.csv',boundaries)
    names=['verify_delivery.py','close_delivery.py','REMOTE_DELIVERY_VERIFICATION.json','LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv','DELIVERY_STATUS.md','SECTION_BOUNDARY_HASHES.csv']
    paths=[OUT/n for n in names];assert all(p.exists() for p in paths)
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s41-author-closure-index');git('read-tree',parent,env=env)
    for p in paths:
        path=p.relative_to(ROOT).as_posix();blob=git('hash-object','-w','--stdin',data=p.read_bytes());git('update-index','--add','--cacheinfo','100644,'+blob+','+path,env=env)
    tid=git('write-tree','--missing-ok',env=env);commit=git('commit-tree',tid,'-p',parent,'-m','audit: verify remote S4.1 PDF and record layout and inherited CI gates')
    assert all(p.startswith('manuscript/workflow_audits/s41_author_final_integration_20261102/') for p in git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines())
    git('update-ref','refs/heads/'+v['branch'],commit,parent);print(git('push','origin','refs/heads/'+v['branch']+':refs/heads/'+v['branch']),flush=True)
    body=pr['body'].replace('Six protected local image/caption dependencies may differ from this older remote parent; exact dependency alignment CSV records actual count/paths.','Five pre-existing substantive protected local image/caption differences remain versus the parent (plus eight newline-only byte differences); exact paths/hashes are recorded in the dependency alignment CSV.')
    body+='\n\nRemote verification: re-downloaded the full57MB LFS PDF and confirmed SHA2564331d919894936450068415eb0d8e288702686870f9b54b95de90e771d93901d; source/BibTeX byte matches confirmed. CI did not pass: initial run41439902742 fails the inherited20261029 whole-Results-file protected hash. No historical workflow/hash was edited to mask it. Actual local build/protected subsection checks passed; layout/scientific gates remain as reported. Full diagnosis and remote verification JSON included in this audit-only follow-up.'
    h.gh('/pulls/'+str(v['number']),method='PATCH',json={'body':body})
    v.update(implementation_commit=parent,commit=commit,pdf_download='https://github.com/chenyifan030206-png/hea_v7/raw/'+commit+'/manuscript/latex/main_elsevier.pdf',closure_audit_only=True)
    out('PUBLICATION_RESULT.json',json.dumps(v,indent=2));print(json.dumps(v),flush=True)
if __name__=='__main__':run()
