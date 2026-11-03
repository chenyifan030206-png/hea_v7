"""Publish only new audit directory from PR30, preserving dirty source checkout."""
from core_review import *
BRANCH='codex/s43-s45-unified-evidence-20261103'

def run():
    assert h.gh('')['private'];pr=h.gh('/pulls/30');assert pr['head']['sha']==PIN and not pr['merged']
    assert not git('ls-remote','origin','refs/heads/'+BRANCH),'Do not overwrite existing branch'
    b=json.loads((OUT/'BASELINE.json').read_text());assert command(['git','rev-parse','HEAD']).strip()==b['head'];assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==b['index_sha256']
    for r in readcsv(OUT/'PROTECTED_HASHES.csv'):
        p=Path(r['path']);p=p if p.is_absolute() else ROOT/p;assert sha(p)==r['sha256_before'],r['path']
    assert (OUT/'VALIDATION_REPORT.md').exists()
    print(git('fetch','--depth=1','--filter=blob:none','origin','refs/heads/'+BASE+':refs/remotes/origin/'+BASE),flush=True)
    files={}
    for p in sorted(OUT.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.name.startswith('PUBLICATION_') or p.name in ['REMOTE_DELIVERY_VERIFICATION.json']:continue
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    manifest=[dict(path=p,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()) for p,data in files.items()];table('FILES_PUBLISHED.csv',manifest);p=OUT/'FILES_PUBLISHED.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    env=os.environ.copy();env['GIT_INDEX_FILE']=str(G/'s43-s45-research-only-controlled-index');git('read-tree',PIN,env=env)
    for path,data in files.items():
        assert path.startswith(OUT.relative_to(ROOT).as_posix()+'/') and len(data)<50*1024*1024
        oid=git('hash-object','-w','--stdin',data=data);git('update-index','--add','--cacheinfo','100644,'+oid+','+path,env=env)
    tree=git('write-tree','--missing-ok',env=env);commit=git('commit-tree',tree,'-p',PIN,'-m','audit: review S4.3-S4.5 mechanism literature, A-D originals and Fig7 attribution boundaries')
    changed=git('diff-tree','--no-commit-id','--name-only','-r',commit).splitlines();assert changed and all(p.startswith(OUT.relative_to(ROOT).as_posix()+'/') for p in changed)
    git('branch',BRANCH,commit);print(git('-c','http.postBuffer=268435456','-c','http.version=HTTP/1.1','push','origin','refs/heads/'+BRANCH+':refs/heads/'+BRANCH),flush=True)
    assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==commit
    body='''## Research-only response to PR30
Only a new `manuscript/workflow_audits/s43_s45_unified_mechanism_codex_20261103/` directory is added. Parent pinned PR30 `53b2295793cfc68b9b3dfa6de49a05ef1817e513`; original dirty master checkout HEAD/index untouched. No manuscript/BibTeX/formal figures/PDF/source-data/model changes and no formal build. Draft, do not merge.

## Actual evidence, not a quota claim
40 unique published DOI identities; 12 targeted fulltext reviews including6 quantitative L4,11 abstract-level and17 identity-only. 15 lawful fulltexts cached/reused does not mean15 reviewed. Target16L3/8L4 remains unmet; paywall/403 and topic exclusions listed.13 records pass explicit official2025JIF,11 of these also have targeted fulltext review. Other journal years pending.1813 backward/forward reference edges and nine mechanism search clusters logged. Copyright fulltexts remain outside GitHub.

## Original experimental/source checks
349 experimental files inventoried;16 nativeDOCX texts read;51 original image fields visually reviewed plus EDS scan/map overviews;245 prepared preview items are NOT245 independently interpreted scientific images. Four uniform A-D source cards, raw report hashes, hardness/tensile crosswalk, phase-label/source limits and alternative mechanisms provided.

New corrections to handoff assumptions: C/D nativeUXD and OctoberEDS exist; SeptemberC1/D1 are mostly side/edge rather than valid fracture faces; OctoberCT/DT are fracture candidates but coupon linkage remains open. BothA/B have local dimple-like relief, so B lowAt does not establish pure cleavage/B2 causality. A first10 registeredHV values reproduce376.770 but spatial subset is not approved; C/D raw point lists/SD still unlocated. Actual Fig7(c) is UTS and(d)YS, opposite wrapper caption; reported only, not repaired.60 display ranks and90 phase-label rows registered; existingHV530x50 signed array matches all10 displayed magnitudes; five signed arrays/A-D localSHAP not located. No SHAP/model run.03_v2 and11_REP domain categories distinguished, not overwritten.

1494 pre-snapshot protected paths hash-identical. No new experiments, retraining, screening, SHAP recomputation, raw edits, formal writeback or merge. See README, mechanism alternatives, open gates and SOURCE_TRACE_MAP. Audit-local handoff used because the specific research-only task restricts writes to new review material. Stop for author and independent scientific review.
'''
    pr=h.gh('/pulls',method='POST',json=dict(title='Research only: S4.3–4.5 unified-mechanism evidence and A–D original-source review',head=BRANCH,base=BASE,body=body,draft=True))
    result=dict(commit=commit,parent=PIN,branch=BRANCH,base=BASE,pr=pr['html_url'],number=pr['number'],draft=pr['draft'],merged=pr['merged'],files=len(changed),audit=OUT.relative_to(ROOT).as_posix())
    out('PUBLICATION_RESULT.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':run()
