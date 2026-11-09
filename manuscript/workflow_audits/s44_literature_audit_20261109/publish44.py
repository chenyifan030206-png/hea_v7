"""Fast-forward only, additive PR42 publication from pinned parent using isolated index."""
from audit44 import *
import subprocess,time
def prepare():
    parent=PIN
    if (OUT/'PUBLISH_RESULT.json').exists():
        parent=json.loads((OUT/'PUBLISH_RESULT.json').read_text())['commit']
    assert h.gh('/pulls/42')['head']['ref']==BRANCH
    assert h.gh('/git/ref/heads/'+BRANCH)['object']['sha']==parent
    git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BRANCH+':refs/remotes/origin/'+BRANCH)
    assert git('rev-parse','refs/remotes/origin/'+BRANCH).strip()==parent
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s44-literature-audit.index')
    git('read-tree',parent,env=env)
    staged={}
    for root in [OUT,ROOT/PREFIX]:
        for p in root.rglob('*'):
            if not p.is_file() or '__pycache__' in p.parts or p.name in ['REMOTE_HANDOFF_PROPOSED.md','REMOTE_INDEX_PROPOSED.md','PUBLISH_RESULT.json','REMOTE_VERIFY.json']:continue
            if p.suffix=='.pyc':continue
            staged[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    staged['manuscript/PROJECT_HANDOFF_LOG.md']=(OUT/'REMOTE_HANDOFF_PROPOSED.md').read_bytes()
    staged['manuscript/material_pool_repository/MATERIAL_POOL_REPOSITORY_INDEX.md']=(OUT/'REMOTE_INDEX_PROPOSED.md').read_bytes()
    allowed=[OUT.relative_to(ROOT).as_posix()+'/',PREFIX]
    for path,data in staged.items():
        assert path.startswith(tuple(allowed)) or path in ['manuscript/PROJECT_HANDOFF_LOG.md','manuscript/material_pool_repository/MATERIAL_POOL_REPOSITORY_INDEX.md']
        assert len(data)<40*1024*1024,path
        oid=git('hash-object','-w','--stdin',data=data).strip();assert oid==blobid(data)
        git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    tree=git('write-tree','--missing-ok',env=env).strip()
    commit=git('commit-tree',tree,'-p',parent,'-m','research: audit S4.4 literature and frozen candidate provenance').strip()
    ref='refs/heads/'+BRANCH
    old=git('rev-parse','--verify',ref).strip() if subprocess.run(['git','--git-dir',str(G),'show-ref','--verify','--quiet',ref]).returncode==0 else None
    if old:git('update-ref',ref,commit,old)
    else:git('update-ref',ref,commit,'0'*40)
    diff=git('-c','core.quotepath=false','diff','--name-only',PIN,commit).splitlines()
    assert all(p in staged for p in diff)
    assert not any(p.startswith('manuscript/latex/') for p in diff)
    write(OUT/'PUBLISH_RESULT.json',json.dumps(dict(parent=parent,original_intake=PIN,commit=commit,branch=BRANCH,files=diff,expected_blobs={k:blobid(v) for k,v in staged.items()}),ensure_ascii=False,indent=2))
    print('COMMIT',commit,'FILES',len(diff),flush=True)
    git('push','origin',ref+':'+ref)
    print('PUSHED',flush=True)
def verify():
    p=json.loads((OUT/'PUBLISH_RESULT.json').read_text());commit=p['commit']
    assert h.gh('/git/ref/heads/'+BRANCH)['object']['sha']==commit
    r=h.gh('/git/trees/'+commit,params={'recursive':'1'});assert not r.get('truncated')
    old={x['path']:x['sha'] for x in json.loads((CACHE/'tree.json').read_text())['tree'] if x['type']=='blob'}
    new={x['path']:x['sha'] for x in r['tree'] if x['type']=='blob'}
    permitted=set(p['expected_blobs'])
    bad=[path for path,oid in old.items() if path not in permitted and new.get(path)!=oid]
    assert not bad,bad[:5]
    assert all(new[k]==v for k,v in p['expected_blobs'].items())
    pr=h.gh('/pulls/42');assert pr['state']=='open' and pr['draft'] and not pr['merged']
    checks=h.gh('/commits/'+commit+'/check-runs').get('check_runs',[])
    statuses=h.gh('/commits/'+commit+'/status')
    result=dict(commit=commit,pr=pr['html_url'],draft=True,unmerged=True,preserved_remote_old_blobs=len([p for p in old if p not in permitted]),protected_remote_changes=0,uploaded_files=len(p['files']),checks=[dict(name=x['name'],status=x['status'],conclusion=x['conclusion'],url=x['html_url']) for x in checks],combined_status=statuses.get('state'),status_count=len(statuses.get('statuses',[])))
    write(OUT/'REMOTE_VERIFY.json',json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':{'prepare':prepare,'verify':verify}[sys.argv[1]]()
