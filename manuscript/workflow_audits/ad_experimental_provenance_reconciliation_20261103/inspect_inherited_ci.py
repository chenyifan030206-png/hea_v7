"""Record CI failure without changing legacy manuscript/workflow policy."""
from reconcile_core import *
import requests

def run():
    result=json.loads((OUT/'PUBLICATION_RESULT.json').read_text());checks=h.gh('/commits/'+result['commit']+'/check-runs')['check_runs'];logs=[]
    for c in checks:
        jobid=c['id'];url=f'https://api.github.com/repos/chenyifan030206-png/hea_v7/actions/jobs/{jobid}/logs'
        # Authentication is confined to api.github.com. Never follow redirects with it.
        r=requests.get(url,auth=h.github(),headers={'Accept':'application/vnd.github+json'},proxies=h.proxy(),timeout=45,allow_redirects=False);r.raise_for_status()
        if r.status_code in [301,302,303,307,308]:
            loc=r.headers['Location'];assert requests.utils.urlparse(loc).scheme=='https'
            q=h.public_get(loc);q.raise_for_status();text=q.text
        else:text=r.text
        # No signed redirect URL or credentials are logged.
        out('CI_JOB_LOG.txt',text);logs=text.splitlines()
        table('CI_STATUS.csv',[dict(commit=result['commit'],name=c['name'],status=c['status'],conclusion=c.get('conclusion'),url=c['html_url'])])
    hits=[line for i,line in enumerate(logs) if 'AssertionError' in line or 'Traceback' in line or 'validate_integration.py' in line]
    tree={r['path']:r for r in json.loads((OUT/'PINNED_GIT_TREE.json').read_text())['tree'] if r['type']=='blob'}
    target='manuscript/latex/sections/04_results_discussion.tex';ep='manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029/EXPECTED_PROTECTED_SCOPE.json'
    expected=json.loads(base64.b64decode(h.gh('/git/blobs/'+tree[ep]['sha'])['content']))
    data=base64.b64decode(h.gh('/git/blobs/'+tree[target]['sha'])['content']);actual=hashlib.sha256(data.replace(b'\r\n',b'\n')).hexdigest();wanted=next(r['sha256'] for r in expected['files'] if r['path']==target)
    assert actual!=wanted
    current=h.gh('/contents/'+target,params={'ref':result['commit']});assert current['sha']==tree[target]['sha']
    table('CI_INHERITED_PROTECTED_HASH_COMPARISON.csv',[dict(path=target,old_validator_expected_normalized_sha256=wanted,pinned_PR31_normalized_sha256=actual,current_remote_git_blob=current['sha'],pinned_PR31_git_blob=tree[target]['sha'],current_equals_pinned_PR31=True,current_mismatches_old_validator=True,conclusion='Historical expectation already differs in pinned baseline; this task did not change the file')])
    out('CI_TRIAGE.md','''# Actual GitHub CI status

The inherited `Literature integration checks / provenance-and-citations` job failed, not passed. Workflow is an older chapter1-3 integration check automatically triggered by any manuscript/latex path, including newly added exp originals. This task changes no inherited TeX/BibTeX/figure/model file or old validation policy. All old remote blobs match pinnedPR31 exactly. Do not modify scientific source or weaken historical hash assertions to make an unrelated job green.

Actual first-error excerpts follow. Full actual job log is retained. GitHub auth was sent only to api.github.com with redirects disabled; redirected log download used a separate unauthenticated session. No signed redirect URL or credentials retained.

```text
'''+ '\n'.join(hits)+'\n```\n\nCI_INHERITED_PROTECTED_HASH_COMPARISON.csv verifies the old expected normalized hash already differs at pinnedPR31, and the current remote blob is exactly the pinnedPR31 blob. This is not a new source-file alteration. No workflow or expectation JSON edited.\n')
    print('\n'.join(hits),flush=True)

if __name__=='__main__':run()
