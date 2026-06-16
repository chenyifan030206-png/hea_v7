# Label-Wise SHAP Redraw Trace

Date: 2026-06-16

Source CSV:

- `manuscript/workflow_audits/s4_3_fig7_source_package_20260610/S4_3_PHASE_RISK_LABELWISE_SHAP_TOP10.csv`

Source metadata:

- Shape: 90 rows x 4 columns
- Columns: `phase_label`, `rank`, `feature`, `mean_abs_shap`
- Phase labels in source: `B2`, `BCC`, `FCC`, `IM`, `L12`, `Laves`, `SS`, `Sigma`, `unknown_phase`

Script:

- `manuscript/workflow_audits/s4_3_minor_text_and_labelwise_shap_title_fix_20260616/LABELWISE_SHAP_REDRAW_SCRIPT.py`

Display mapping:

- `unknown_phase` -> `Unknown phase`

Output files:

- `manuscript/figures_demo/s4_3_phase_labelwise_shap/20260616/phase_risk_labelwise_shap_top10.pdf`
- `manuscript/figures_demo/s4_3_phase_labelwise_shap/20260616/phase_risk_labelwise_shap_top10.png`
- `manuscript/figures_demo/s4_3_phase_labelwise_shap/20260616/phase_risk_labelwise_shap_top10.svg`

Recomputation statement:

- The script reads only the existing source CSV.
- No model file was loaded.
- No SHAP values were recomputed.
- The source CSV was not modified.
