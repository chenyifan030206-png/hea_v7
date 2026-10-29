"""Publish only this audit, its log bullet and a scoped static workflow."""
from research import *
import os, subprocess
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/ch1_3_citation_local_final_20261029'))
from task import git, G
BRANCH='codex/ch4-reference-pool-20261029'
BASE='planning/ch4-reference-pool-20261029'
def run():
    assert h.gh('')['private'], 'Private repository required'
    assert h.gh('/branches/'+BASE)['commit']['sha']==PIN, 'Planning branch moved; re-review required'
    assert not git('ls-remote','origin','refs/heads/'+BRANCH), 'Do not overwrite an existing branch'
    localhead=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip()
    indexhash=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()
    git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BASE+':refs/remotes/origin/'+BASE)
    logpath='manuscript/PROJECT_HANDOFF_LOG.md'
    original=base64.b64decode(h.gh('/contents/'+logpath,params={'ref':PIN})['content']).decode('utf-8')
    local=(ROOT/logpath).read_text(encoding='utf-8')
    bullet=next(line for line in local.splitlines() if line.startswith('- 2026-10-29: Chapter4 literature-pool discovery/evidence audit completed'))
    marker='## 14. Recent action log'
    assert marker in original and bullet not in original
    logbytes=original.replace(marker,marker+'\n\n'+bullet,1).encode('utf-8')
    files={logpath:logbytes}
    for p in OUT.rglob('*'):
        if not p.is_file() or any(part.startswith('.local') or part=='__pycache__' for part in p.relative_to(OUT).parts):continue
        if p.name.startswith('PUBLICATION_'):continue
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    workflow='.github/workflows/ch4-literature-pool.yml';files[workflow]=(ROOT/workflow).read_bytes()
    dump('FILES_PUBLISHED.csv',({'path':p,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'role':'Planning evidence audit / admin log / static validation only'} for p,b in files.items()))
    p=OUT/'FILES_PUBLISHED.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'ch4-controlled-index')
    git('read-tree',PIN,env=env)
    for path,data in sorted(files.items()):
        blob=git('hash-object','-w','--stdin',data=data)
        git('update-index','--add','--cacheinfo','100644,'+blob+','+path,env=env)
    tree=git('write-tree','--missing-ok',env=env)
    commit=git('commit-tree',tree,'-p',PIN,'-m','audit: expand chapter 4 literature pool with bounded full-text evidence')
    paths=git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines()
    assert all(p.startswith('manuscript/workflow_audits/ch4_literature_pool_codex_20261029/') or p in [logpath,workflow] for p in paths)
    git('branch',BRANCH,commit);print('commit',commit,flush=True)
    print(git('push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==commit
    body='''## Planning and evidence audit only

Based on pinned planning commit f0653285b20a2d14c051d8d3d16167b71725060e / PR12 paper baseline. No LaTeX, active BibTeX, PDF, image, model, candidate, rank or experiment change. No PDF build, retraining or PR merge.

- Screened 27 supplied +10 new DOI-distinct papers; no overlap with the actual34 Chapter1–3 references.
-35 original research papers +1 original Data Descriptor +1 excluded review (Ma2024).
-21 nonreview papers have verified official2025 JIF>=6, including8 newly discovered.15 remain JIF-unverified and must not be counted as eligible. The review is separate.
-21 claim-specific L3 full-text reviews, including12 A-priority papers. L4 quantitative verification=0; no invented numerical checking.
-12 user-supplied PDF seeds;709 unique citation edges (672 backward /37 forward). OpenAlex429 limits explicit; forward results are bounded.
-Claim/material/process/state/figure locators, G01–G12 missing evidence, future repeated-citation alternatives, DOI exclusions, unapplied BibTeX proposals and source hashes included.
-1127 current-task hashes unchanged;734 inherited sources rechecked including349 experimental files. Fig2 PNG differed before this task and was preserved.

## Open gates
Rare-label PR metrics, exact1at.% perturbation evidence, as-clad same-system phase competition, SS316 dilution full-text details, fixed HV0.2 sampling protocol and same-alloy measured G/R remain partial or open. Current protected4.4 seven-VC text versus A–D mainline remains an author decision, not silently rewritten.

No copyrighted PDFs/full-text caches uploaded. Public literature requests do not carry GitHub credentials. CI checks static DOI/exclusion/evidence/protection tables and script syntax, not scientific truth.

Audit: manuscript/workflow_audits/ch4_literature_pool_codex_20261029/. Keep Draft and unmerged; stop before manuscript integration.
'''
    pr=h.gh('/pulls',method='POST',json={'title':'Chapter 4 literature pool: DOI discovery, full-text evidence and remaining gates','head':BRANCH,'base':BASE,'body':body,'draft':True})
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip()==localhead
    assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==indexhash
    result=dict(commit=commit,branch=BRANCH,parent=PIN,base_branch=BASE,pr=pr['html_url'],draft=pr['draft'],merged=pr['merged'],published_files=len(paths),original_head_unchanged=True,original_index_unchanged=True)
    (OUT/'PUBLICATION_RESULT.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result),flush=True)
if __name__=='__main__':run()
