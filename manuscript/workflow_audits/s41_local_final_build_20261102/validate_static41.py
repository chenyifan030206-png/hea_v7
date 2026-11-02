"""Offline delivery integrity only. Does not assert scientific truth or compile a PDF."""
from pathlib import Path
import ast,csv,json,re
P=Path(__file__).resolve().parent
def rows(n):
    with (P/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def run():
    q=json.loads((P/'QA_RESULTS.json').read_text(encoding='utf-8'));b=json.loads((P/'BUILD_EXIT.json').read_text(encoding='utf-8'))
    assert b['exit_code']==0 and b['fresh_output'] and not b['alternate_jobname']
    assert q['pdf_pages']==20 and q['printed_references']==62 and q['bib_pool_entries']==103
    assert q['pdf_sha256']==b['after']['sha256']
    assert sorted(q['six_actual_numbers'].values())==list(range(35,41))
    assert q['all_first_use_order_correct'] and q['other_results_suffix_byte_identical']
    assert len(rows('FULL_BIBLIOGRAPHY_NUMBERING.csv'))==62
    assert all(r['permitted']=='YES' for r in rows('PROTECTED_HASHES.csv'))
    six=rows('DOI_CLAIM_JIF_AUDIT.csv');assert len(six)==6==len({r['doi'] for r in six})
    assert all(r['chapter13_overlap']=='NO' for r in six)
    assert sum(r['jif_status']=='JIF_2025_OFFICIAL_PENDING' for r in six)==1
    assert sum(r['action']=='ADDED' for r in rows('BIBTEX_CHANGELOG.csv'))==2
    assert all(r['new_ascending']=='YES' for r in rows('CITATION_GROUPS_BEFORE_AFTER.csv'))
    assert q['warning_counts']['AFTER'].get('overfull_hbox',0)==0 and q['bibtex_warnings']==0
    assert len(rows('LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv'))==27
    for p in P.glob('*.py'):ast.parse(p.read_text(encoding='utf-8'),filename=str(p))
    required=['README.md','UNRESOLVED_GATES.md','PDF_VISUAL_QA.md','BUILD_AND_LAYOUT_QA.md','PROTECTED_ARTIFACT_CONFIRMATION.md','SOURCE_TRACE_MAP.csv','AUTHOR_BASELINE_DIFF.patch','BUILD_CONSOLE.log','main_elsevier.log','main_elsevier.blg','main_elsevier.aux','main_elsevier.bbl']
    for n in required:assert (P/n).is_file(),n
    assert len(list((P/'pdf_pages').glob('page-*.png')))==20
    print('PASS: real build records;62 printed references; actual35-40; approved2 BIB additions; protected sources; explicit open gates.')
if __name__=='__main__':run()
