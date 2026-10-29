"""Offline static checks for this planning-only literature package."""
import csv, json
from pathlib import Path
A=Path(__file__).resolve().parent
def read(n):
    with (A/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def main():
    rows=read('VERIFIED_LIBRARY.csv');ex={r['doi'].lower() for r in read('CH1_3_EXCLUSION_34.csv')}
    assert len(ex)==34 and len(rows)==37
    dois=[r['doi'].lower() for r in rows]
    assert len(set(dois))==len(dois) and not set(dois)&ex
    l3=[r for r in rows if r['evidence_level']=='L3']
    assert len(l3)==21 and sum(r['priority']=='A' for r in l3)>=12
    assert all(r['locator'] and r['fulltext_sha256'] and r['limitations'] for r in l3)
    assert sum(r['id'].startswith('A') and r['pool_eligible']=='YES' for r in rows)>=8
    assert next(r for r in rows if r['id']=='C02')['pool_eligible']=='NO_REVIEW'
    assert all(r['jif_source'] and float(r['jif_2025'])>=6 for r in rows if r['pool_eligible']=='YES')
    assert {r['gap'] for r in read('PENDING_VERIFICATION.csv')}=={'G%02d'%i for i in range(1,13)}
    assert all(r['unchanged']=='True' for r in read('PROTECTED_HASH_COMPARISON.csv'))
    assert len(read('SOURCE_SEEDS.csv'))==12
    assert len(read('REFERENCE_GRAPH.csv'))==709
    assert 'REVIEW ONLY' in (A/'BIB_PROPOSALS_UNAPPLIED.bib').read_text(encoding='utf-8')
    print(json.dumps({'static_checks':'PASS','doi_identities':len(rows),'claim_specific_L3':len(l3),'formal_files_modified':0}))
if __name__=='__main__':main()
