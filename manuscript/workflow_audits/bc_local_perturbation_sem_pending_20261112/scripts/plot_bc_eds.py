#!/usr/bin/env python3
"""Reproduce a descriptive B2-X vs C2-X1 EDS comparison from audited CSV.

This plot reflects two analyzed scan regions, NOT independent experimental
replicates, uncertainty bars, phase fractions, or whole-coating composition.
"""
from pathlib import Path
import csv
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
p = root / 'data' / 'BC_EDS_long_line_comparison.csv'
with p.open('r', encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))
order=['Fe','Co','Ni','Cr','Al','Ti']
records={r['element']:r for r in rows}
b=[float(records[e]['B_EDS_B2X_wt_pct']) for e in order]
c=[float(records[e]['C_EDS_C2X1_wt_pct']) for e in order]
fig,ax=plt.subplots(figsize=(8.2,4.6),layout='constrained')
xs=range(len(order))
ax.plot(list(xs),b,'o-',label='B2-X (analyzed line)')
ax.plot(list(xs),c,'s-',label='C2-X1 (analyzed line)')
ax.set_xticks(list(xs),order)
ax.set_ylabel('EDS cumulative-spectrum composition (wt.%)')
ax.set_xlabel('Element')
ax.grid(axis='y',alpha=.25)
ax.legend(frameon=False)
fig.savefig(root / 'figures' / 'BC_EDS_longline_reproducible.png',dpi=300)
print(root / 'figures' / 'BC_EDS_longline_reproducible.png')
