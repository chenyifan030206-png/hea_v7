# Label-Wise SHAP Source Trace

Source CSV:
- `manuscript/workflow_audits/s4_3_fig7_source_package_20260610/S4_3_PHASE_RISK_LABELWISE_SHAP_TOP10.csv`

Columns:
- `phase_label`
- `rank`
- `feature`
- `mean_abs_shap`

Shape:
- 90 rows x 4 columns

Labels:
- B2
- BCC
- FCC
- IM
- L12
- Laves
- SS
- Sigma
- unknown_phase

Feature count:
- 10 ranked features per phase label.
- 51 unique feature names across the 90 rows.

Use:
- Read-only source for generating a demo/supporting phase-risk label-wise SHAP top-10 figure.

No recomputation:
- No SHAP values were recomputed.
- No model or frozen pipeline was loaded.
- The source CSV was not modified.

