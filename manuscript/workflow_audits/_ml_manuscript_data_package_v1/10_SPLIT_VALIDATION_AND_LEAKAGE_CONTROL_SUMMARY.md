# Split / validation / leakage control 摘要

## 已找到源文件
- `reports/audit/r3_split_separation_audit.csv`
- `reports/feature_optimized_mainline_v2/02_leakage_safe_protocol.md`
- `reports/featureopt_v1/01_leakage_safe_protocol.md`
- `reports/final_benchmark_pipeline_audit.csv`
- `reports/split_balance_qa.csv`
- `reports/split_overlap_qa.csv`
- `reports/track_b_pipeline_audit.csv`
- `reports/track_b_split_summary.csv`

## leakage-safe protocol 摘录
# Leakage-safe protocol

Feature-Optimized Mainline v2 is a replacement-candidate branch. Label-aware
selection is either fold-local inside the estimator pipeline (`FS2`) or treated
as a development-only branch candidate whose limitations are explicitly recorded.

Track B, deployment outputs, candidate rankings, and candidate identities are not
used for feature selection, hyperparameter tuning, or screening weight selection.
Any eventual promotion would require human review and a formal refreeze.


## OOF artifact
- `outputs/final_benchmark/oof_predictions/performance_elong_good_cls__A4_X_all_active__xgboost_classifier.csv` rows=30850
- `outputs/final_benchmark/oof_predictions/performance_hv_high_cls__A4_X_all_active__random_forest_classifier.csv` rows=26500
- `outputs/final_benchmark/oof_predictions/performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv` rows=26500
- `outputs/final_benchmark/oof_predictions/performance_uts_high_cls__A4_X_all_active__xgboost_classifier.csv` rows=26900
- `outputs/final_benchmark/oof_predictions/performance_ys_high_cls__A4_X_all_active__xgboost_classifier.csv` rows=53350
- `outputs/final_benchmark/oof_predictions/phase_risk_internal__A1_X_comp_plus_phys__one_vs_rest_extra_trees.csv` rows=934040

## 明确边界
- 本摘要不证明 coating validation；仅记录 ML split / validation / leakage 控制相关事实。
