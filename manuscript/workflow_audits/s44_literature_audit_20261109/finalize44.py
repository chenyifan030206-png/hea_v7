from audit44 import *
import shutil,ast
POOL=ROOT/PREFIX
NOTE='- 2026-11-09: S4.4 literature-pool continuation for PR42 completed: seven original papers audited and seven additional DOI-unique records appended; evidence reading levels, preceding-section DOI/key reuse, frozen 75885/30271 lineage, A-D/VC mapping, and actual Fig8/Fig9-versus-wrapper/PDF discrepancies recorded. No official prose/BibTeX/PDF, models, candidate scores/ranks/profiles, figures or experiments changed or recomputed. No compilation and no merge. Pending independent scientific review. Audit: manuscript/workflow_audits/s44_literature_audit_20261109/; pool: '+PREFIX+'.'
def run():
    # Archive exact intake bytes, not reconstructed originals.
    for p in (CACHE/'remote'/PREFIX).glob('*'):
        if p.is_file():
            q=POOL/'initial_intake_a0b0ca23'/p.name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
    hand=ROOT/'manuscript/PROJECT_HANDOFF_LOG.md'
    s=hand.read_text(encoding='utf-8-sig')
    if NOTE not in s:
        marker='## 14. Recent action log';assert marker in s
        s=s.replace(marker,marker+'\n\n'+NOTE,1);write(hand,s)
    # Remote handoff is patched independently; do not transplant the author's newer whole log.
    rh=remote('manuscript/PROJECT_HANDOFF_LOG.md').read_text(encoding='utf-8-sig')
    marker='## 14. Recent action log';assert marker in rh
    write(OUT/'REMOTE_HANDOFF_PROPOSED.md',rh.replace(marker,marker+'\n\n'+NOTE,1))
    indexpath='manuscript/material_pool_repository/MATERIAL_POOL_REPOSITORY_INDEX.md'
    extra='\n\n## S4.4 Codex audit — 2026-11-09\n\nPR42 same-branch continuation: pool14 records (7 initial+7 additive),7 full-text checks/5 abstract checks/2 partial-text checks; independent review pending. Current formal source and older branch differ; detailed source QA in '+PREFIX+'CODEX_FIG8_FIG9_SOURCE_QA.md. Frozen snapshots, scientific artifacts and directory roles unchanged. No manuscript promotion.\n'
    ri=remote(indexpath).read_text(encoding='utf-8-sig');write(OUT/'REMOTE_INDEX_PROPOSED.md',ri+extra)
    local=ROOT/indexpath
    li=local.read_text(encoding='utf-8-sig') if local.exists() else ri
    if '## S4.4 Codex audit — 2026-11-09' in li:
        li=li.split('## S4.4 Codex audit — 2026-11-09')[0].rstrip()
    write(local,li+extra)
    before=list(csv.DictReader((OUT/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')))
    checks=[]
    for r in before:
        p=ROOT/r['path'];checks.append(dict(path=r['path'],before_sha256=r['sha256'],after_sha256=sha(p) if p.exists() else 'MISSING',unchanged=p.exists() and sha(p)==r['sha256']))
    csvwrite(OUT/'PROTECTED_HASHES_BEFORE_AFTER.csv',checks)
    failures=[r for r in checks if not r['unchanged']];assert not failures,failures[:3]
    base=json.loads((OUT/'BASELINE.json').read_text())
    assert git_original('rev-parse','HEAD')==base['local_head']
    assert sha(ROOT/'.git/index')==base['local_index_sha256']
    orig=list(csv.DictReader(remote(PREFIX+'REFERENCE_POOL.csv').open(encoding='utf-8-sig')))
    now=list(csv.DictReader((POOL/'REFERENCE_POOL.csv').open(encoding='utf-8-sig')))
    assert now[:7]==orig and len(now)==14
    assert len({r['doi'].lower() for r in now})==14
    for p in OUT.glob('*.py'):ast.parse(p.read_text(encoding='utf-8'))
    for p in OUT.glob('*.csv'):
        with p.open(encoding='utf-8-sig',newline='') as f:
            rs=list(csv.reader(f));assert all(len(r)==len(rs[0]) for r in rs),p
    for n in ['CODEX_REFERENCE_DOI_AUDIT.csv','SOURCE_TRACE_MAP.csv']:assert (POOL/n).exists()
    write(OUT/'PROTECTED_ARTIFACT_CHECK.md',f'''# Protection verification

Executed SHA256 before/after comparison: **{len(checks)} existing protected local files unchanged**. Detailed path/hash rows: PROTECTED_HASHES_BEFORE_AFTER.csv. Existing formal TeX, bibliography, PDF, images, experimental files under latex, all models and the checked frozen report directories remain byte-identical. Local HEAD remains {base['local_head']}; original index SHA256 remains {base['local_index_sha256']}.

No datasets modified. No frozen model pipeline, feature-selection output, candidate predictions, T1–T5 scores, Pareto ranks, reference profiles, validation compositions, SHAP source, experimental raw data or formal figure modified. No model training, SHAP recomputation, screening, reranking, figure generation or official build performed. Pre-existing dirty files remain untouched. Hash check covers actual existing files; it does not make missing pre-existing files present.

Only literature-pool/audit records and additive handoff/index log records changed. Remote original scientific blob preservation is independently verified after push. Literature fulltext/credentials cache remains outside publication paths.
''')
    write(OUT/'CHECK_RESULTS.json',json.dumps(dict(protected_unchanged=len(checks),protected_changed=0,local_head_unchanged=True,local_index_unchanged=True,pool_unique_dois=14,initial_rows_preserved=True,scripts_syntax='pass',csv_shape='pass',build='not_run_research_only',independent_review='pending'),indent=2))
    print('PASS',len(checks),'protected files;14 unique pool DOIs; local index/HEAD unchanged')
if __name__=='__main__':run()
