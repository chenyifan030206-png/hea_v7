"""Publish aggregate source trace and pre-closure verification; no manuscript edits."""
from task import *
def run():
    pub=json.loads((A/'PUBLICATION_RESULT.json').read_text());parent=pub['commit'];pr=h.gh('/pulls/12')
    assert pr['draft'] and not pr['merged'] and pr['head']['sha']==parent
    rows=[]
    for r in csv.DictReader((A/'DOI_AND_CLAIM_VERIFICATION.csv').open(encoding='utf-8-sig')):
        rows.append({'source_path_or_url':r['source'],'doi':r['doi'],'used_for':r['key'],'evidence_level':r['claim_evidence_level'],'locator':r['claim_locator'],'source_modified':False,'scope_note':r['boundary']})
    for r in csv.DictReader((A/'UPSTREAM_REVIEW_SOURCE_MAP.csv').open(encoding='utf-8-sig')):
        rows.append({'source_path_or_url':'https://github.com/chenyifan030206-png/hea_v7/blob/'+r['source_commit']+'/'+r['source_path'],'used_for':'PR8/PR9 review reconciliation','evidence_level':'project review provenance; not a substitute for paper evidence','locator':r['local_path'],'source_modified':False,'scope_note':'Pinned source SHA256 '+r['sha256']})
    table('SOURCE_TRACE_MAP.csv',rows)
    runs=h.gh('/actions/runs',params={'branch':pub['branch'],'per_page':10})['workflow_runs']
    ci=[{'url':r['html_url'],'status':r['status'],'conclusion':r['conclusion']} for r in runs if r['head_sha']==parent];assert ci and all(r['conclusion']=='success' for r in ci)
    checked=[]
    for path in ['manuscript/latex/bib/references.bib','manuscript/PROJECT_HANDOFF_LOG.md']:
        obj=h.gh('/contents/'+path,params={'ref':parent});data=(ROOT/path).read_bytes();assert obj['sha']==hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
        checked.append({'path':path,'sha256':digest(ROOT/path),'remote_matches':True})
    d=h.gh('/contents/manuscript/latex/main_elsevier.pdf',params={'ref':parent});pointer=base64.b64decode(d['content']);assert ('oid sha256:'+digest(ROOT/'manuscript/latex/main_elsevier.pdf')).encode() in pointer
    report={'verified_implementation_commit':parent,'draft':True,'merged':False,'private':h.gh('')['private'],'remote_sources':checked,'pdf_sha256':pub['pdf_sha256'],'ci':ci,'local_branch':json.loads((A/'PUBLICATION_LOCAL_BRANCH_CHECK.json').read_text())}
    (A/'PRE_CLOSURE_VERIFICATION.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    additions={p.relative_to(ROOT).as_posix():p for p in [A/'SOURCE_TRACE_MAP.csv',A/'PRE_CLOSURE_VERIFICATION.json',A/'local_branch.py',A/'close.py']}
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'controlled-index');git('read-tree',parent,env=env)
    for path,p in sorted(additions.items()):
        oid=git('hash-object','-w','--stdin',data=p.read_bytes());git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    tree=git('write-tree','--missing-ok',env=env);sha=git('commit-tree',tree,'-p',parent,'-m','audit: record source trace and verified local integration branch')
    git('update-ref','refs/heads/'+pub['branch'],sha,parent);print(git('push','origin','refs/heads/'+pub['branch']+':refs/heads/'+pub['branch']),flush=True)
    pub['implementation_commit']=parent;pub['commit']=sha;pub['closure_audit_only']=True;pub['pdf_download']='https://github.com/chenyifan030206-png/hea_v7/raw/'+sha+'/manuscript/latex/main_elsevier.pdf'
    (A/'PUBLICATION_RESULT.json').write_text(json.dumps(pub,indent=2),encoding='utf-8');print(json.dumps(pub),flush=True)
if __name__=='__main__':run()
