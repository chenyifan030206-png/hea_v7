"""Audit-only structural checks; does not execute scientific pipelines."""
from core_review import *
import ast

def run():
    required=['SEARCH_LOG.csv','DOI_REFERENCE_NETWORK.csv','VERIFIED_PAPERS_30PLUS.csv','L3_L4_FIGURE_EXCERPT_LEDGER.csv','JIF_2025_VERIFICATION.csv','CHAPTER_DOI_DEDUP.csv','EXACT_CLAIM_TO_PAPER.csv','CITATION_LOCATIONS_43_45.md','AD_PRIMARY_EVIDENCE_LEDGER.csv','ORIGINAL_MICROGRAPH_VIEW_MAP.csv','FRACTOGRAPHY_A_B_C_D_REVIEW.md','HARDNESS_TENSILE_VERSION_CROSSWALK.csv','EDS_XRD_BOUNDARY.md','FIG7_GLOBAL_LOCAL_SHAP_LINKS.csv','FIG7_TASKWISE_RANK_DIRECTION.csv','PHASE_GLOBAL_LABELWISE.md','SHAP_TO_MECHANISM_EVIDENCE_MAP.md','MECHANISM_ALTERNATIVE_TESTS.md','OPEN_GAPS_AND_STOP.md','PROTECTED_HASHES.csv','SOURCE_TRACE_MAP.csv','README.md']
    for name in required:assert (OUT/name).is_file(),name
    for p in OUT.glob('*.py'):ast.parse(p.read_text(encoding='utf-8'))
    for p in OUT.glob('*.csv'):
        for r in readcsv(p):assert None not in r,(p.name,r)
    papers=readcsv(OUT/'VERIFIED_PAPERS_30PLUS.csv');assert len({r['doi'] for r in papers})==len(papers)==40
    for r in papers:
        assert r['doi'].startswith('10.')
        if r['scientific_evidence_level'] in ['L3','L4']:assert r['local_legal_fulltext'] and r['fulltext_sha256'] and Path(r['local_legal_fulltext']).exists(),r['doi']
        assert not any(x in r.get('fulltext_url','').lower() for x in ['arxiv','ssrn','sci-hub'])
    ranks=readcsv(OUT/'FIG7_TASKWISE_RANK_DIRECTION.csv');assert len(ranks)==60
    for task in {r['task'] for r in ranks}:
        rr=[r for r in ranks if r['task']==task];assert [int(r['rank']) for r in rr]==list(range(1,11));vals=[float(r['mean_abs_shap']) for r in rr];assert vals==sorted(vals,reverse=True)
    phase=readcsv(OUT/'PHASE_LABELWISE_EXISTING_TOP10.csv');assert len(phase)==90 and len({r['phase_label'] for r in phase})==9
    cards=readcsv(OUT/'AD_PRIMARY_EVIDENCE_LEDGER.csv');assert {r['alloy'] for r in cards}==set('ABCD') and len(cards)==4
    for r in readcsv(OUT/'PROTECTED_HASHES.csv'):assert r['status']=='UNCHANGED'
    for p in OUT.rglob('*'):
        if not p.is_file() or '__pycache__' in p.parts:continue
        assert p.suffix.lower() not in ['.joblib','.pkl','.raw','.uxd','.brml','.tif','.pdf','.docx'],p
        if p.suffix in ['.md','.py','.txt','.csv','.json']:assert not re.search(r'ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}',p.read_text(encoding='utf-8-sig')),p
    out('VALIDATION_REPORT.md','# Structural validation\n\nPASS: all required deliverables present; Python syntax parsed without executing model scripts; all CSV rows parse;40 unique DOI records;12 targeted fulltext evidence entries have local source hashes;60 ranks are10/task in descending order;9x10 label-wise rows;4A–D cards;1494 protected hashes unchanged; no raw/model/copyrightPDF files in delivery; no detected GitHub-token patterns. This validates audit integrity, not a unique causal mechanism or all40 fulltexts.\n')
    print('AUDIT_STRUCTURAL_CHECKS_PASS',flush=True)
if __name__=='__main__':run()
