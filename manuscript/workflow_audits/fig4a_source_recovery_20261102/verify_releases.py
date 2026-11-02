"""Verify the six existing Fig.4a task releases without modifying their data."""
from pathlib import Path
import csv, hashlib, math

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
FILES = {
    'HV regression': ('performance_hv_regression.csv', 530),
    'HV-high': ('performance_hv_high_cls.csv', 530),
    'YS-high': ('performance_ys_high_cls.csv', 1067),
    'UTS-high': ('performance_uts_high_cls.csv', 538),
    'EL-good': ('performance_elong_good_cls.csv', 617),
    'phase-risk': ('phase_risk_internal.csv', 4957),
}

def run():
    old = ROOT / 'manuscript/workflow_audits/s41_final_integration_20261028/PROTECTED_BEFORE.csv'
    with old.open(encoding='utf-8-sig', newline='') as f:
        expected = {r['path'].replace('\\', '/'): r['sha256'] for r in csv.DictReader(f)}
    result = []
    for task, (name, count) in FILES.items():
        rel = 'data/releases/' + name
        p = ROOT / rel
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        assert expected.get(rel) == digest, 'Source hash does not match the frozen audit: ' + rel
        with p.open(encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            cols = ['at_frac_' + x for x in ('Fe', 'Co', 'Ni', 'Cr', 'Al', 'Ti')]
            assert all(c in reader.fieldnames for c in cols), rel
            rows = list(reader)
        assert len(rows) == count, (rel, len(rows), count)
        valid = zero_ti = ratio_ti = ratio_sum = 0
        for r in rows:
            try:
                v = [float(r[c]) for c in cols]
            except (ValueError, TypeError):
                continue
            if not all(math.isfinite(x) and x >= 0 for x in v):
                continue
            valid += 1
            al, ti = v[4:6]
            zero_ti += ti == 0
            ratio_ti += ti > 0
            ratio_sum += al + ti > 0
        result.append(dict(task=task, path=rel, records=len(rows), fields=len(reader.fieldnames),
                           bytes=p.stat().st_size, sha256=digest, matches_20261028_frozen_audit='YES',
                           six_element_values_valid=valid, ti_zero_records=zero_ti,
                           al_over_ti_defined=ratio_ti, ni_over_al_plus_ti_defined=ratio_sum))
    with (OUT / 'DATA_RELEASE_PROVENANCE.csv').open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=result[0].keys())
        w.writeheader()
        w.writerows(result)
    print('Verified six frozen releases and task row counts; original SHA256 values match.')

if __name__ == '__main__':
    run()
