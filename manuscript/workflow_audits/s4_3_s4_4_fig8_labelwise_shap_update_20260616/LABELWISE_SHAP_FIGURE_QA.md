# Label-Wise SHAP Figure QA

Output directory:
- `manuscript/figures_demo/s4_3_phase_labelwise_shap/20260616/`

Output files:
- `phase_risk_labelwise_shap_top10.pdf`
- `phase_risk_labelwise_shap_top10.png`
- `phase_risk_labelwise_shap_top10.svg`

QA checks:
- 9 phase-label panels are present.
- Each phase label shows 10 top-ranked features.
- Horizontal bars use `Mean |SHAP|` as the x-axis.
- All panels share the same x-axis range.
- Feature labels are readable in the generated PNG.
- The figure includes the note: `Bars show label-wise mean absolute SHAP values for the frozen phase-risk multilabel surrogate.`
- No internal manuscript-facing forbidden terms appear in the figure.
- The figure was generated under `manuscript/figures_demo/` and was not inserted into the manuscript or promoted to formal LaTeX figures.

Protected-source checks:
- Source CSV was read only.
- No SHAP recomputation was performed.
- No model files or frozen pipelines were loaded.
- No formal Fig.7/Fig.9 image files were modified.

