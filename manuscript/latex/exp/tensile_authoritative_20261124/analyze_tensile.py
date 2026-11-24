#!/usr/bin/env python3
"""Reproduce the author-approved tensile summary and raw curve checks.
Official Rp0.2, UTS and EL are transcribed from the single-specimen PDF tables.
CSV-derived maxima/strain-at-peak are separate diagnostic values, never replacements.
No smoothing, strain shifting, rescaling or synthetic points are applied.
"""
from pathlib import Path
import hashlib
import argparse
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'raw'
parser = argparse.ArgumentParser()
parser.add_argument('--outdir', type=Path, required=True, help='Explicit demo/analysis figure output directory')
OUT = parser.parse_args().outdir
OUT.mkdir(parents=True, exist_ok=True)
REPORTS = [
    ('A', 665.19, 1040.35, 26.61, 1.43, 2.02, 247457.55, 1.452),
    ('B', 646.16, 740.93, 0.60, 1.42, 2.06, 158314.67, 0.036),
    ('C', 578.10, 896.69, 8.69, 1.61, 2.07, 341864.59, 0.507),
    ('D', 384.23, 717.86, 42.83, 1.62, 2.03, 478838.75, 2.576),
]
COLS = ['time_s','crosshead_mm','force_kN','engineering_strain_pct','engineering_stress_MPa','tensile_extension_mm']
manifest = pd.read_csv(ROOT / 'SOURCE_MANIFEST.csv')
for row in manifest.itertuples(index=False):
    payload = (ROOT / row.path).read_bytes()
    assert len(payload) == row.bytes and hashlib.sha256(payload).hexdigest() == row.sha256, row.path
    assert hashlib.sha1(b'blob ' + str(len(payload)).encode() + b'\0' + payload).hexdigest() == row.git_blob_sha1, row.path
summary, qc, curves = [], [], {}
for alloy, ys, uts, el, thick, width, modulus, extension in REPORTS:
    d = pd.read_csv(RAW / f'{alloy}_1.csv', encoding='gb18030', skiprows=2, header=None, names=COLS)
    assert len(d) and d.notna().all().all() and np.isfinite(d.to_numpy()).all()
    assert d.time_s.is_monotonic_increasing
    i = d.engineering_stress_MPa.idxmax()
    j = (d.engineering_strain_pct - el).abs().idxmin()
    pk = d.loc[i]; near = d.loc[j]
    summary.append(dict(alloy=alloy, Rp02_MPa=ys, UTS_MPa=uts, EL_pct=el, specimen_count=1,
        thickness_mm=thick,width_mm=width,reported_auto_Young_MPa=modulus,reported_fracture_extension_mm=extension,
        UTS_minus_Rp02_MPa=round(uts-ys,2),relative_engineering_stress_increase_pct=round(100*(uts-ys)/ys,4),
        UTS_times_EL_GPa_pct=round(uts*el/1000,5)))
    qc.append(dict(alloy=alloy,n_rows=len(d),raw_peak_stress_MPa=pk.engineering_stress_MPa,
        raw_strain_at_peak_pct=pk.engineering_strain_pct,raw_peak_minus_report_UTS_MPa=round(pk.engineering_stress_MPa-uts,4),
        raw_max_strain_pct=d.engineering_strain_pct.max(),raw_last_strain_pct=d.engineering_strain_pct.iloc[-1],
        raw_last_stress_MPa=d.engineering_stress_MPa.iloc[-1],nearest_report_EL_raw_strain_pct=near.engineering_strain_pct,
        nearest_report_EL_raw_stress_MPa=near.engineering_stress_MPa,
        specimen_area_mm2=round(thick*width,4), median_force_over_stress_area_mm2=round(np.median(1000*d.force_kN[d.engineering_stress_MPa>100]/d.engineering_stress_MPa[d.engineering_stress_MPa>100]),7)))
    curves[alloy] = d
pd.DataFrame(summary).to_csv(ROOT/'TENSILE_RESULTS.csv', index=False)
pd.DataFrame(qc).to_csv(ROOT/'RAW_CURVE_QC.csv', index=False)
# Plot every recorded point in acquisition order; no modifications of the original arrays.
fig, ax = plt.subplots(figsize=(7.2,4.8))
for alloy, d in curves.items():
    ax.plot(d.engineering_strain_pct, d.engineering_stress_MPa, label=alloy, lw=1.6)
ax.set(xlabel='Engineering strain (%)', ylabel='Engineering stress (MPa)', xlim=(-.15,45), ylim=(0,1120))
ax.legend(frameon=False, ncol=2, loc='lower right'); ax.spines[['top','right']].set_visible(False)
axins = ax.inset_axes([.53,.33,.42,.34]); d=curves['B']; axins.plot(d.engineering_strain_pct,d.engineering_stress_MPa,lw=1.2,color=ax.lines[1].get_color()); axins.set(xlim=(-.08,.67),ylim=(0,800),title='B: local view'); axins.tick_params(labelsize=7); axins.title.set_fontsize(9)
fig.tight_layout(); fig.savefig(OUT/'ABCD_raw_engineering_stress_strain_600dpi.png',dpi=600); fig.savefig(OUT/'ABCD_raw_engineering_stress_strain.svg'); plt.close(fig)
print(pd.DataFrame(summary).to_string(index=False)); print(pd.DataFrame(qc).to_string(index=False))
