"""Link figure, raw XRD and global SHAP evidence without regenerating artifacts."""
from audit import O, R, BASE, digest, get, h, table
import csv
import re


def existing(name):
    with (O / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def main():
    facts = [r for r in existing('D_COMPOSITION_FACT_LOCK.csv')
             if r['sample'] not in ('D / Fig. 9', 'D / descriptors')
             and not r['sample'].startswith('global SHAP ')]
    trace = [r for r in existing('SOURCE_TRACE_MAP.csv')
             if not r['locator'].startswith('Supplement: ')]

    def source(p, locator, data=None):
        trace.append(dict(path=p, sha256=digest((R / p).read_bytes() if data is None else data),
                          locator='Supplement: ' + locator))

    def fact(sample, field, value, tier, p):
        facts.append(dict(sample=sample, field=field, value=value, tier=tier, source=p))

    ref = h.gh('/pulls/47')['head']['sha']
    tex = 'manuscript/latex/sections/04_results_discussion.tex'
    fig = 'manuscript/latex/figures/fig9/fig9.tex'
    body, wrapper = get(tex, ref), get(fig, ref)
    assert re.search(rb'311\.58\s*\\pm\s*16\.82', body), ref
    assert b'(111)' in wrapper and b'(200)' in wrapper and b'(220)' in wrapper, ref
    source(tex, 'approved PR #47 ' + ref + '; Fig. 9b hardness paragraph', body)
    source(fig, 'approved PR #47 ' + ref + '; Fig. 9d indexed principal peaks', wrapper)
    for name,value in [('HV0.2_mean', '311.58'), ('HV0.2_SD', '16.82')]:
        fact('D / Fig. 9', name, value, 'approved aggregate; raw ten-point replay pending', tex)
    fact('D / Fig. 9', 'principal_XRD_reflections', 'FCC (111), (200), (220)',
         'figure indexing; not absence of minor phases', fig)
    source('manuscript/latex/exp/XRD CD/20260923-DUAN/D.uxd', 'D native XRD input; no new fit')
    for name in ['DT-0.tif', 'DT-1.tif']:
        source('manuscript/latex/exp/20261014-DUAN/20261014-DUAN/' + name,
               'original D fracture TIFF, visual comparison to Dcombo')
    p = 'manuscript/workflow_audits/s4_3_shap_formal_final_v4_20260609/final_display_feature_table.csv'
    source(p, 'frozen global mean |SHAP|, not candidate attribution')
    with (R / p).open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f))[1:]
    tracked = {'atomic_radius_weighted_std','metallic_radius_weighted_std',
               'shear_modulus_GPa_weighted_std','melting_point_K_weighted_std',
               'melting_point_K_range','valence_electrons_weighted_mean'}
    for task, rank, feature, display, value in rows:
        if feature in tracked:
            fact('global SHAP ' + task, feature, value,
                 f'global mean |SHAP|, rank {rank} ({display}); no sign', p)
    fact('D / descriptors', 'frozen_candidate_descriptor_row', 'pending',
         'not located; candidate-specific attribution or response region not asserted', p)
    for r in existing('LITERATURE_POOL.csv'):
        trace.append(dict(path='https://doi.org/' + r['doi'], sha256='',
                          locator=f"Supplement: {r['tier']}; {r['locator']}"))
    table('D_COMPOSITION_FACT_LOCK.csv', facts)
    table('SOURCE_TRACE_MAP.csv', trace)
    print('Approved PR #47 and referenced sources checked:', ref)


if __name__ == '__main__':
    main()
