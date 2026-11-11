"""Validate research-only delivery before a non-force update of PR46."""
from CODEX_AUDIT_WORKFLOW import *
def run():
    required=['CODEX_VERIFIED_LITERATURE_POOL.csv','CODEX_CLAIM_FIGURE_EVIDENCE.md','CODEX_DEDUP_AND_T4_SOURCE_AUDIT.md','CODEX_451_PARAGRAPH_GATE.md','CODEX_OPEN_ISSUES.md']
    assert all((OUT/p).is_file() and (OUT/p).stat().st_size for p in required)
    rows=list(csv.DictReader((OUT/required[0]).open(encoding='utf-8-sig')))
    assert len(rows)==len({r['doi'].lower() for r in rows})==13
    assert sum(r['origin']=='NEW' for r in rows)==6
    assert sum(r['reading_depth']=='RELEVANT_FULLTEXT_CONFIRMED' for r in rows)==7
    for r in rows:
        assert all(r.get(c) for c in ['doi','title','authors','journal','process_state','methods','original_figure','locator','claim_zh','where_to_cite','cannot_support','publisher_url'])
    # Preserve all original seed/plan files; only README gains a dated append/status.
    originals=[]
    for r in csv.DictReader((OUT/'CODEX_INTAKE_MANIFEST.csv').open(encoding='utf-8-sig')):
        if r['path'].startswith(PREFIX+'/'):
            name=Path(r['path']).name
            if name!='README.md':
                assert sha(OUT/name)==r['sha256'],name
                originals.append(name)
    protect()
    # Aliased source-map name is intentionally provided for the repository's standard audit index.
    save('SOURCE_TRACE_MAP.csv',(OUT/'CODEX_SOURCE_TRACE_MAP.csv').read_bytes())
    skill_head=h.gh('/git/ref/heads/'+SKILL)['object']['sha']
    validation=dict(required_outputs=required,reviewed_unique_dois=13,new_candidates=6,relevant_fulltext=7,not_fulltext=6,preserved_original_pool_files=originals,skill_branch=SKILL,skill_head_at_validation=skill_head,root_scientific_files_unchanged=True,formal_compile='NOT_RUN_AS_REQUESTED_RESEARCH_ONLY',fulltext_cache_uploaded=False,official_bib_changed=False,review_gate='INDEPENDENT_REVIEW_REQUIRED_NOT_FORMAL_ADOPTION')
    save('CODEX_AUDIT_VALIDATION.json',json.dumps(validation,indent=2))
    public_files=[p for p in OUT.rglob('*') if p.is_file() and not any(x.startswith('.local') or x=='__pycache__' for x in p.relative_to(OUT).parts)]
    for p in public_files:
        s=p.read_text(encoding='utf-8-sig')
        assert not re.search(r'(?:ghp_|github_pat_)[A-Za-z0-9_]{20,}|githubusercontent[^\s]*[?&]token=',s),p
    print('VALIDATED',len(public_files),'pool files; four original non-README files unchanged; 935 protected files unchanged')
if __name__=='__main__':run()
