# Fig.8 jittered candidate cloud v5 build note
## 2026-06-10

Main change: v4 binned mean cloud compressed candidates into discrete columns.
v5 uses deterministic visual jitter to reveal the full candidate point cloud.

Scientific coordinates:
- A_AT = Al + Ti (at.%)
- R_Ni = Ni/(Al+Ti)

Display coordinates (visual only):
- x_plot = A_AT + uniform(-0.42, 0.42), seed=42
- y_plot = R_Ni + uniform(-0.105, 0.105), seed=42
- Jitter is for visualization only; source values unchanged.

Panels:
- fig8a: 75884 candidates, color = S_1-4 = mean(T1,T2,T3,T4)
- fig8b: 75884 candidates, color = T5
- fig8c: grey all-candidate cloud + Pareto rank 0/1/2
- fig8d: compact 7-VC evidence heatmap

Abbreviations: PS=phase_safe, HS=high_strength, DS=ductility_safe,
ND=near-domain, OOD=out_of_domain, R=Pareto rank, AD=applicability domain.

Mainline: 7 VC only. No REP naming used.
No source values modified. No table generated. No PDF compiled.
