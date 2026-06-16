# S4.3 Minor Text and Label-Wise SHAP Title Fix

Date: 2026-06-16

Scope:

- Repaired the S3.3 Table 2 lead-in sentence so Table 2 is described as a selected-surrogate-model summary.
- Repaired the S4.3 \(T_2\) wording by replacing the defensive phrase with a positive definition of context-conditioned strength-threshold response.
- Regenerated the demo/supporting phase-risk label-wise SHAP figure from the existing source CSV so `unknown_phase` is displayed as `Unknown phase`.

Boundaries:

- No SHAP recomputation.
- No model retraining.
- No candidate screening or ranking update.
- No formal Fig.7/Fig.8/Fig.9 modification.
- The label-wise SHAP figure remains demo/supporting output and was not inserted into LaTeX.
