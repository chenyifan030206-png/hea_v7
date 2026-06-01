# Fig. 5 / Fig. 6 / Fig. 7 final data readiness

## Fig. 5
- data available: True
- source files: `reports/feature_optimized_mainline_final_innovation_seal/03_performance_synthesis.csv`; `outputs/final_benchmark/oof_predictions/`
- panel candidates: performance synthesis; OOF parity/residual; error quantiles.
- missing data: high-error definition is derived as `abs_error >= q90` unless project file defines another threshold.
- final manuscript-quality figure can be generated later: yes, as derived plot, not mainline artifact replacement.
- what not to claim: model performance proves coating validation.

## Fig. 6
- data available: True
- source files: `reports/derived_shap_for_manuscript_v1/hv_regression_shap_values.csv`; `reports/derived_shap_for_manuscript_v1/hv_regression_feature_values.csv`; `reports/derived_shap_for_manuscript_v1/hv_regression_shap_summary.csv`
- panel candidates: true SHAP beeswarm/dependence using aligned values; top-feature sanity panel; caution feature note.
- missing data: none blocking for raw SHAP/feature alignment; later plotting must preserve SHAP boundary.
- final manuscript-quality figure can be generated later: yes.
- what not to claim: SHAP proves mechanism or L1_2 proof.

## Fig. 7
- data available: True
- source files: `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_scores.csv`; `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_ranking.csv`; `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv`
- panel candidates: candidate-space background; shortlist highlight; role labels; score/risk columns.
- missing data: explicit original score formula/weights still partial.
- final manuscript-quality figure can be generated later: yes, but formula must be described conservatively.
- what not to claim: optimum alloy, ranking proves coating performance.
