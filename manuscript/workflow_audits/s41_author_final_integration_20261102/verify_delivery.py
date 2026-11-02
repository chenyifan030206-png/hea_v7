"""Independently re-download the published LFS PDF and verify scoped remote sources."""
from core24 import *
import requests
from urllib.parse import urlparse
def run():
    v=json.loads((OUT/'PUBLICATION_RESULT.json').read_text());commit=v['commit'];oid=v['pdf_sha256']
    pr=h.gh('/pulls/'+str(v['number']));assert pr['draft'] and not pr['merged'] and pr['head']['sha']==commit
    tree={r['path']:r for r in h.gh('/git/trees/'+commit,params={'recursive':'1'})['tree']}
    path='manuscript/latex/main_elsevier.pdf'
    pointer=base64.b64decode(h.gh('/git/blobs/'+tree[path]['sha'])['content'])
    assert ('oid sha256:'+oid).encode() in pointer and ('size '+str(v['pdf_bytes'])).encode() in pointer
    for rel in ['manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/bib/references.bib']:
        data=base64.b64decode(h.gh('/git/blobs/'+tree[rel]['sha'])['content']);assert hashlib.sha256(data).hexdigest()==sha(ROOT/rel)
    endpoint='https://github.com/chenyifan030206-png/hea_v7.git/info/lfs/objects/batch'
    r=requests.post(endpoint,auth=h.github(),headers={'Accept':'application/vnd.git-lfs+json','Content-Type':'application/vnd.git-lfs+json'},json={'operation':'download','transfers':['basic'],'objects':[{'oid':oid,'size':v['pdf_bytes']}]},proxies=h.proxy(),timeout=60,allow_redirects=False)
    r.raise_for_status();obj=r.json()['objects'][0];assert obj['oid']==oid and 'error' not in obj
    action=obj['actions']['download'];host=urlparse(action['href']).hostname
    assert host=='github.com' or host.endswith(('.githubusercontent.com','.amazonaws.com')),host
    session=requests.Session();session.auth=None;session.trust_env=False
    cache=OUT/'.local_sources';p=cache/'verified_remote_pdf'
    print('Downloading published PDF with storage-only authorization',flush=True)
    with session.get(action['href'],headers=action.get('header',{}),proxies=h.proxy(),timeout=(30,120),stream=True) as response:
        response.raise_for_status()
        with p.open('wb') as f:
            for chunk in response.iter_content(1048576):f.write(chunk)
    assert sha(p)==oid and p.stat().st_size==v['pdf_bytes'] and p.read_bytes()[:5]==b'%PDF-'
    protected_prs=[]
    for n in [18,22,23,24,25]:
        d=h.gh('/pulls/'+str(n));assert not d['merged'];protected_prs.append(dict(number=n,state=d['state'],draft=d['draft'],merged=d['merged']))
    runs=h.gh('/actions/runs',params={'head_sha':commit,'per_page':20})['workflow_runs']
    checks=[dict(name=r['name'],status=r['status'],conclusion=r['conclusion'],url=r['html_url'],id=r['id']) for r in runs]
    baseline=json.loads((OUT/'BASELINE.json').read_text())
    assert command(['git','rev-parse','HEAD']).strip()==baseline['local_head']
    assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    # Exact byte differences include line endings. Separate these from substantive dependencies.
    prior={r['path']:r for r in h.gh('/git/trees/'+PIN,params={'recursive':'1'})['tree']}
    alignment=[]
    for r in readcsv(OUT/'LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv'):
        kind='EXACT_MATCH'
        if r['exact_bytes_match']=='False':
            p=ROOT/r['path'];kind='SUBSTANTIVE_PROTECTED_DIFFERENCE'
            if p.suffix=='.tex':
                b=base64.b64decode(h.gh('/git/blobs/'+prior[r['path']]['sha'])['content'])
                if b.decode('utf-8').replace('\r\n','\n')==p.read_text(encoding='utf-8'):kind='LINE_ENDINGS_ONLY'
        alignment.append(dict(r,difference_kind=kind))
    table('LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv',alignment)
    result=dict(verified_commit=commit,pr=v['pr'],draft=True,merged=False,remote_lfs_pdf_download_sha256=sha(cache/'verified_remote_pdf'),pdf_bytes=v['pdf_bytes'],pdf_pages=v['pdf_pages'],pdf_pointer_verified=True,source_and_bib_byte_matches=True,ci=checks,protected_prs=protected_prs,original_head_and_index_unchanged=True,protected_dependency_byte_differences=sum(r['difference_kind']!='EXACT_MATCH' for r in alignment),protected_substantive_dependency_differences=[r['path'] for r in alignment if r['difference_kind']=='SUBSTANTIVE_PROTECTED_DIFFERENCE'])
    out('REMOTE_DELIVERY_VERIFICATION.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':run()
