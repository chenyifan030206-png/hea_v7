# Fig.8 composition-map cloud v7 build note
## 2026-06-10

Changes from v6:
1. Robust asinh display transform C1*/C2* prevents axis expansion from distant PCA points.
2. Percentile-based axis limits with VC inclusion check.
3. Smaller VC markers (s=26, halo=44) with subtle labels (fontsize=5.9).
4. Unified legend across all panels (smaller, cleaner).
5. Heatmap restored cell values (2 decimal places) without side annotations.

Coordinate pipeline:
  Fe,Co,Ni,Cr,Al,Ti → normalize → CLR → StandardScaler → PCA → C1/C2
  C1/C2 → robust_asinh (median-centered, IQR*1.8 scaled) → C1d/C2d
  C1d/C2d → tiny Gaussian jitter → C1_plot/C2_plot (display only)

PCA: PC1=0.3020, PC2=0.2180, sum=0.5200
Display transform: scale_factor=1.8, percentile limits (0.2, 99.8) + VC inclusion

All 75885 candidates used. No subsampling.
VC markers: circle with white halo, fill=profile color, edge=domain (black=ND, red=OOD).
7 VC only. No REP naming. No source values modified.
No table generated. No manuscript modification. No PDF compiled.
