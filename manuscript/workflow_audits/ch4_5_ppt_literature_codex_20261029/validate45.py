"""Static integrity checks; no network, paper acquisition, fitting or manuscript build."""
from pathlib import Path
import ast,csv,hashlib,json,sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]

def rows(n):
    with (HERE/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def validate(local=False):
    c=json.loads((HERE/'COUNTS.json').read_text(encoding='utf-8'))
    pool=rows('NEW_CANDIDATES_JIF_AND_DOI.csv');fig=rows('FIGURE_LEVEL_EVIDENCE.csv')
    assert len(pool)==16==len({r['doi'] for r in pool})
    assert all(r['overlap_ch1_3_34']==r['overlap_pr14_37']=='NO' for r in pool)
    assert sum(r['jif_status']=='PASS_2025_OFFICIAL' for r in pool)==c['official_2025_jif_pass']==3
    assert sum(r['evidence_level']=='L3' for r in fig)==c['new_claim_specific_l3']==4
    assert sum(r['priority']=='TOP8' and r['evidence_level']=='L3' for r in fig)==2
    assert all(r['exact_locator'] and r['sha256'] and r['source_url'] for r in fig if r['evidence_level']=='L3')
    assert len(rows('BIB_HELD.csv'))==13
    assert (HERE/'BIB_PROPOSALS_UNAPPLIED.bib').read_text(encoding='utf-8').count('@article{')==3
    assert len(rows('CH1_3_CURRENT_EXCLUSION_CHECK.csv'))==34
    assert len(rows('REFERENCE_GRAPH_SUPPLEMENT.csv'))==307
    required=['README.md','PPT_TO_FORMAL_OUTLINE.md','B2_RISK_CONDITIONALITY.md','GAPS_AND_STOP_REASON.md','SOURCE_TRACE_MAP.csv','SECTION_4_5_CLAIM_SOURCE_MATRIX.csv','DATA_DEFINITION_MISMATCHES.csv','SEARCH_LOG.csv']
    for n in required:assert (HERE/n).is_file(),n
    for p in HERE.glob('*.py'):ast.parse(p.read_text(encoding='utf-8'),filename=str(p))
    for r in rows('PROTECTED_AFTER.csv'):assert r['unchanged']=='YES',r['path']
    if local:
        out=[]
        for r in rows('PROTECTED_BEFORE.csv'):
            p=Path(r['path']);p=p if p.is_absolute() else ROOT/p
            value=hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else 'MISSING'
            out.append(dict(path=r['path'],before_sha256=r['sha256'],after_sha256=value,unchanged='YES' if value==r['sha256'] else 'NO'))
        with (HERE/'PROTECTED_AFTER.csv').open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
        assert all(r['unchanged']=='YES' for r in out),[r['path'] for r in out if r['unchanged']=='NO']
        for r in rows('SOURCE_TRACE_MAP.csv'):
            p=Path(r['source_path'])
            if not r['source_path'].startswith('http'):assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],str(p)
    print('PASS: 16 identities; 3 official2025 JIF passes; 4 L3; 2/8 priority L3; 3 unapplied proposals; source protection intact.')

if __name__=='__main__':
    if '--local' in sys.argv:
        # Seed the post-check table only if this is the first protected-file check.
        if not (HERE/'PROTECTED_AFTER.csv').exists():
            with (HERE/'PROTECTED_AFTER.csv').open('w',encoding='utf-8-sig',newline='') as f:
                w=csv.DictWriter(f,fieldnames=['path','before_sha256','after_sha256','unchanged']);w.writeheader()
    validate('--local' in sys.argv)
