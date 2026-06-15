# Fig.8 v8 build note
## 2026-06-11

v8 is a layout-only revision of v7. No source scores, candidate IDs,
Pareto ranks, profiles, OOD status, VC identities, or selection logic were modified.

Changes from v7:
1. Removed all panel labels (a)(b)(c)(d) for manual assembly.
2. Fixed axes boxes: all three cloud panels use identical
   figsize=(4.25,3.15) and axes rect=[0.14,0.14,0.66,0.78].
3. Shared xlim=(-0.8135648539883872, 1.2778825769620512), ylim=(-0.943958154958441, 0.9725115526435696).
4. Shared 5 ticks per axis: xticks=[-0.81..1.28].
5. Font set to Times New Roman (fallback: Times, Nimbus Roman No9 L, DejaVu Serif).

Coordinate pipeline (unchanged from v7):
  Fe,Co,Ni,Cr,Al,Ti → normalize → CLR → StandardScaler → PCA → C1/C2
  C1/C2 → robust_asinh → C1d/C2d → tiny Gaussian jitter → C1_plot/C2_plot

PCA: PC1=0.3020, PC2=0.2180, sum=0.5200.
All 75885 candidates used. 7 VC only. No REP naming.
No source values modified. No table generated. No PDF compiled.
