# Fig.8 composition-map cloud v6 build note
## 2026-06-10

Main change: A_AT/R_Ni axes (v5) caused vertical stripes from discrete 1 at.% grid.
v6 uses CLR+PCA on 6-element composition for a continuous 2D point cloud.

Coordinate construction:
- input: Fe, Co, Ni, Cr, Al, Ti nominal at.% composition
- normalize to sum=1, CLR transform, StandardScaler
- PCA(n_components=2, random_state=42)
- axes: C1, C2
- PC1 var = 0.3020, PC2 var = 0.2180, total = 0.5200

Display jitter: Gaussian (sigma proportional to 0.0045*range), seed=42.
Applied to C1_plot/C2_plot only. Source values unchanged. Not used for VC markers.

Panels:
- (a): 75885 candidates, color = S_1-4 = mean(T1,T2,T3,T4)
- (b): 75885 candidates, color = T5
- (c): grey cloud + Pareto rank 0/1/2 overlay
- (d): pure 7-VC heatmap (no side annotations, no cell numbers)

VC markers: circle with white halo, fill=profile color, edge=domain (black=ND, red=OOD).

Mainline: 7 VC only. No REP naming. No source values modified.
