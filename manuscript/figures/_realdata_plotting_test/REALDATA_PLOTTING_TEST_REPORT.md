# Real-data plotting smoke-test report

## 1. Scripts created

- `scripts/plot_real_fig5_model_performance_test.py`
- `scripts/plot_real_fig6_descriptor_interpretation_test.py`
- `scripts/plot_real_fig7_cand_discovery_test.py`
- `scripts/plot_real_table2_cand_composition_test.py`

## 2. Data files used

- Fig. 5: `outputs/final_benchmark/oof_predictions/performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv`
- Fig. 6: `reports/shap_group_importance.csv`
- Fig. 7: `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv`
- Table 2 visual test: `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv`

All files were read only. No source artifact was overwritten.

## 3. Figures generated

- `fig5_real_model_performance_test.svg/pdf/png`
- `fig6_real_descriptor_interpretation_test.svg/pdf/png`
- `fig7_real_cand_discovery_test.svg/pdf/png`
- `table2_real_cand_composition_test.svg/pdf/png`

## 4. Figures skipped and why

- No requested smoke-test figure was skipped.
- Full SHAP beeswarm/dependence plots were not generated because only summarized SHAP/group-importance artifacts were used in this pass; no raw SHAP Explanation objects were required.
- Marginal distributions were not added to Fig. 5 in this smoke-test to keep the first QA plot compact.

## 5. Per-sample prediction artifact status

Per-sample `y_true`/`y_pred` exists for HV regression in the final benchmark OOF artifact. The Fig. 5 smoke-test aggregates repeated OOF predictions by `release_row_id` before plotting parity and residuals.

## 6. SHAP artifact status

Real SHAP summary artifacts exist:

- `reports/shap_group_importance.csv`
- `reports/shap_global_importance.csv`

The smoke-test uses group-normalized contribution because it is less dense and better aligned with a main-text interpretation panel.

## 7. CAND score/ranking artifact status

Real CAND score/shortlist artifacts exist in the final innovation-seal report folder. The smoke-test uses the final shortlist, score columns, phase-compatibility penalty, and final rank.

## 8. Visual QA

- Font readability: acceptable for double-column review; Fig. 6 legend is better suited to double-column or Supplementary if many groups remain.
- Panel label placement: consistent in Fig. 5--7; table figure does not use panel labels.
- Legend placement: Fig. 6 legend is outside the plotting area; may need shortening group names for final figure.
- Colorbar readability: no colorbar used in this smoke-test.
- Single-column readability: Fig. 5 is single-column readable; Fig. 6 and Fig. 7 are closer to double-column layout.
- Label overlap: Fig. 7 CAND labels are acceptable for smoke-test but should use manual leader-line adjustment for final manuscript.
- Main text or Supplementary: Fig. 5 and Fig. 7 can inform main-text layout; Fig. 6 group contribution may be main text if compressed, otherwise Supplementary.

## 9. Recommended adjustments

- Add marginal histograms to Fig. 5 only if they remain readable at the target column width.
- Add task-specific metric labels from a verified benchmark table if needed; do not recompute final manuscript metrics inside plotting scripts.
- Rename descriptor groups into shorter manuscript labels before final Fig. 6.
- For Fig. 7, add leader lines and possibly a light-gray background candidate pool if a projection/score-space artifact is selected.
- For Table 2, manually tune column widths and replace internal role labels with manuscript-facing labels before formal use.

## 10. Claim-boundary status

These are visual QA outputs only. They do not establish final manuscript conclusions, coating validation, phase constitution, or mechanism-level validation.
