"""Publish a scoped planning-only commit without changing the author's dirty index."""
from research45 import *
import os
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/ch1_3_citation_local_final_20261029'))
from task import git,G
BRANCH='codex/ch45-supplemental-literature-20261029'
BASE='planning/ch45-ppt-four-subsections-20261029'

def run():
    assert h.gh('')['private'],'Private repository required'
    assert h.gh('/branches/'+BASE)['commit']['sha']==PIN,'Planning base moved'
    assert not git('ls-remote','origin','refs/heads/'+BRANCH),'Never overwrite existing review branch'
    beforehead=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip()
    indexhash=hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()
    git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BASE+':refs/remotes/origin/'+BASE)
    logpath='manuscript/PROJECT_HANDOFF_LOG.md'
    original=base64.b64decode(h.gh('/contents/'+logpath,params={'ref':PIN})['content']).decode('utf-8')
    local=(ROOT/logpath).read_text(encoding='utf-8')
    bullet=next(x for x in local.splitlines() if x.startswith('- 2026-10-29: Section4.5.1-4.5.4 supplemental literature/PPT evidence audit completed'))
    marker='## 14. Recent action log';assert marker in original and bullet not in original
    files={logpath:original.replace(marker,marker+'\n\n'+bullet,1).encode('utf-8')}
    for p in OUT.rglob('*'):
        if not p.is_file() or any(x.startswith('.local') or x=='__pycache__' for x in p.relative_to(OUT).parts):continue
        if p.name.startswith('PUBLICATION_'):continue
        assert p.suffix.lower() not in ['.pdf','.pptx','.png','.jpg','.html'],p
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    wf='.github/workflows/ch45-supplemental-literature.yml';files[wf]=(ROOT/wf).read_bytes()
    table('FILES_PUBLISHED.csv',[dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),role='Planning audit / admin handoff / static integrity only') for p,b in files.items()])
    p=OUT/'FILES_PUBLISHED.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'ch45-controlled-index')
    git('read-tree',PIN,env=env)
    for path,data in sorted(files.items()):
        blob=git('hash-object','-w','--stdin',data=data)
        git('update-index','--add','--cacheinfo','100644,'+blob+','+path,env=env)
    tree=git('write-tree','--missing-ok',env=env)
    commit=git('commit-tree',tree,'-p',PIN,'-m','audit: verify Section4.5 supplemental literature and PPT evidence gates')
    paths=git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines()
    assert all(p.startswith('manuscript/workflow_audits/ch4_5_ppt_literature_codex_20261029/') or p in [logpath,wf] for p in paths)
    git('branch',BRANCH,commit);print('commit',commit,flush=True)
    print(git('push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==commit
    body='''## Planning/evidence only: formal Section4.5.1-4.5.4

Stacked on planning/ch45-ppt-four-subsections-20261029 at04eff0e07c6a45ebdc387dc5138adba188a4d68d (includes PR14). No formal manuscript/BibTeX/PDF/figure/model/experimental changes. No build or merges.

- Independently checked all16 supplemental DOI candidates;0 overlap with actual current34 Chapter1-3 references or PR14's37.
-3 pass official named2025 JIF>=6;13 remain JIF-unverified, not counted as passing.
-4 new claim-specific full texts reviewed: N01/N07/N08/N11 (N11 simulation); A04 reused, not counted new. Priority-eight L3 target NOT MET:2/8; embargo/access/partial-result holds explicit. L4 quantitative approvals0.
-3 unapplied BibTeX proposals only.307 one-hop DOI edges; forward API attempts failed, not evidence of no citations.
-Original PPT4.1-4.4 maps to formal4.5.1-4.5.4, never existing4.1-4.4.
-Actual Jiangxi reports resolve A/B elongation-version mismatch; A hardness subset and C/D fixed-point statistics remain unresolved. No recount or data changes.
-Exact measured1at.% Fe-Co comparator not found; D is one OOD case; B2 is morphology/loading conditional; UTS-minus-YS is not strain-hardening rate. A-D dislocation/HDI/fracture causal chain not declared proven by external literature.
-1482 protected hashes unchanged. No licensed full-text/PDF/image cache published. Source-to-claim table, full-text locators, access/metric gates and bounded stop decisions included.

Static CI checks table integrity and code syntax, not scientific truth. Keep Draft and unmerged; author review required before prose/citation application.

Audit: manuscript/workflow_audits/ch4_5_ppt_literature_codex_20261029/.
'''
    pr=h.gh('/pulls',method='POST',json={'title':'Section4.5 supplemental literature: PPT mapping, full-text evidence and data gates','head':BRANCH,'base':BASE,'body':body,'draft':True})
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip()==beforehead
    assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==indexhash
    result=dict(commit=commit,parent=PIN,branch=BRANCH,pr=pr['html_url'],number=pr['number'],draft=pr['draft'],merged=pr['merged'],published_files=len(paths),original_head_unchanged=True,original_index_unchanged=True)
    (OUT/'PUBLICATION_RESULT.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result),flush=True)

if __name__=='__main__':run()
