"""Verify pointer plus fresh remote LFS bytes; never send GitHub auth to literature sites."""
from task41 import *
import requests
from urllib.parse import urlparse

def run():
    v=json.loads((OUT/'PUBLICATION_RESULT.json').read_text());commit=v['commit'];n=v['number']
    pr=h.gh('/pulls/'+str(n));assert pr['draft'] and not pr['merged'] and pr['head']['sha']==commit
    tree={r['path']:r for r in h.gh('/git/trees/'+commit,params={'recursive':'1'})['tree']}
    pointer=base64.b64decode(h.gh('/git/blobs/'+tree['manuscript/latex/main_elsevier.pdf']['sha'])['content'])
    assert ('oid sha256:'+v['pdf_sha256']).encode() in pointer and ('size '+str(v['pdf_bytes'])).encode() in pointer
    # git-lfs fetch on this partial-clone object store tried hydrating unrelated
    # promised blobs. Verify the single already-uploaded object via the official
    # LFS batch protocol instead. Never forward GitHub credentials to storage.
    oid=v['pdf_sha256'];endpoint='https://github.com/chenyifan030206-png/hea_v7.git/info/lfs/objects/batch'
    assert urlparse(endpoint).hostname=='github.com'
    r=requests.post(endpoint,auth=h.github(),headers={'Accept':'application/vnd.git-lfs+json','Content-Type':'application/vnd.git-lfs+json'},json={'operation':'download','transfers':['basic'],'objects':[{'oid':oid,'size':v['pdf_bytes']}]},proxies=h.proxy(),timeout=60,allow_redirects=False)
    r.raise_for_status();obj=r.json()['objects'][0];assert obj['oid']==oid and 'error' not in obj
    action=obj['actions']['download'];host=urlparse(action['href']).hostname
    assert host=='github.com' or host.endswith(('.githubusercontent.com','.amazonaws.com')),host
    session=requests.Session();session.trust_env=False;session.auth=None
    p=CACHE/'verified_remote_lfs_object';print('Downloading only the authorized PDF object; storage request has no GitHub credentials',flush=True)
    with session.get(action['href'],headers=action.get('header',{}),proxies=h.proxy(),timeout=(30,180),stream=True) as response:
        response.raise_for_status()
        with p.open('wb') as f:
            for chunk in response.iter_content(1024*1024):f.write(chunk)
    assert p.exists() and sha(p)==oid and p.stat().st_size==v['pdf_bytes']
    with p.open('rb') as f:assert f.read(5)==b'%PDF-'
    q=json.loads((OUT/'QA_RESULTS.json').read_text());assert sha(LATEX/'main_elsevier.pdf')==oid
    baseline=json.loads((OUT/'BASELINE.json').read_text())
    assert command(['git','rev-parse','HEAD']).strip()==baseline['local_head']
    assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    runs=h.gh('/actions/runs',params={'head_sha':commit,'per_page':20})['workflow_runs']
    checks=[dict(name=r['name'],status=r['status'],conclusion=r['conclusion'],url=r['html_url'],id=r['id']) for r in runs]
    result=dict(commit=commit,pr=v['pr'],draft=pr['draft'],merged=pr['merged'],pointer_verified=True,fresh_remote_download_verified=True,pdf_sha256=oid,pdf_bytes=p.stat().st_size,pdf_pages=q['pdf_pages'],ci=checks,original_head_unchanged=True,original_index_unchanged=True,source_scope_limit='Pre-existing four-path figure/caption divergence explicitly registered; no figure synchronization performed')
    out('PUBLICATION_VERIFICATION.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':run()
