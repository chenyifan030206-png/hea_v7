# Tuning provenance reconciliation README

## Task purpose
核对 `feature_optimized_mainline_v2` 原始 tuning evidence，解释为何最近 ML extraction 未恢复 explicit final hyperparameter artifacts。

## Why reconciliation is needed
- 已知项目记录提示 v2 branch 有 branch-local controlled tuning 和 `04_tuning_results.csv`。
- 最近 gap closure 只确认 final hyperparameters 未显式保存，因此需要区分 tuning metric evidence 与 row-level parameter preservation。

## Searched folders/files
- `reports/feature_optimized_mainline_v2/04_tuning_results.csv` (original_v2_tuning, exists=True)
- `reports/feature_optimized_mainline_v2/04_tuning_spaces.yaml` (original_v2_tuning, exists=True)
- `reports/feature_optimized_mainline_v2/04_tuning_summary.md` (original_v2_tuning, exists=True)
- `reports/feature_optimized_mainline_v2/03_full_benchmark_results.csv` (benchmark, exists=True)
- `reports/feature_optimized_mainline_v2/05_selected_feature_subsets.csv` (selected_features, exists=True)
- `reports/feature_optimized_mainline_v2/02_leakage_safe_protocol.md` (benchmark, exists=True)
- `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv` (final_innovation_seal, exists=True)
- `reports/feature_optimized_mainline_final_innovation_seal/03_performance_synthesis.csv` (final_innovation_seal, exists=True)
- `reports/feature_optimized_mainline_final_innovation_seal/99_final_innovation_seal_report.md` (final_innovation_seal, exists=True)
- `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/08_HPO_BEST_PARAMS_BY_TASK.csv` (derived_hpo, exists=True)
- `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/10_HPO_VS_CURRENT_BASELINE_COMPARISON.csv` (derived_hpo, exists=True)
- `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/12_HPO_RESULT_INTERPRETATION_BOUNDARY.md` (derived_hpo, exists=True)
- `scripts/feature_optimized_mainline_v2/run_fullsearch.py` (script, exists=True)
- `configs/tuning_spaces.yaml` (script, exists=True)
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/04_BENCHMARK_FINAL_MODEL_COMPARISON_TABLE.csv` (benchmark, exists=True)
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/05_FINAL_MODEL_HYPERPARAMETER_AUDIT.csv` (script, exists=True)
- `manuscript/workflow_audits/_ml_manuscript_data_package_v1/08_FINAL_MODEL_HYPERPARAMETER_AND_PERFORMANCE.csv` (script, exists=True)
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/01_TUNING_ARTIFACT_SEARCH_INDEX.csv` (script, exists=True)
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/02_ORIGINAL_TUNING_RESULTS_EXTRACT.csv` (script, exists=True)
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/03_FINAL_MODEL_FEATURE_TUNING_TRACE.csv` (script, exists=True)
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/04_TUNING_SEARCH_SPACE_AND_METHOD_AUDIT.md` (script, exists=True)
- `outputs/feature_optimized_mainline_final_innovation_seal/build_final_innovation_seal.py` (script, exists=True)
- `reports/audit/r3_dev_tuning_audit.csv` (unknown, exists=True)
- `reports/candidate_dilution_grid.csv` (unknown, exists=True)
- `reports/candidate_grid.csv` (unknown, exists=True)
- `reports/derived_ml_gap_closure_v1/04_BENCHMARK_FINAL_MODEL_COMPARISON_TABLE.csv` (benchmark, exists=True)
- `reports/derived_ml_gap_closure_v1/05_FINAL_MODEL_HYPERPARAMETER_AUDIT.csv` (final_innovation_seal, exists=True)
- `reports/derived_ml_hpo_v1/08_HPO_BEST_PARAMS_BY_TASK.csv` (derived_hpo, exists=True)
- `reports/dev_tuning_best_configs.csv` (unknown, exists=True)
- `reports/dev_tuning_clean_best_configs.csv` (unknown, exists=True)
- `reports/dev_tuning_failure_audit.md` (unknown, exists=True)
- `reports/dev_tuning_failure_diagnosis.csv` (unknown, exists=True)
- `reports/dev_tuning_failures.csv` (unknown, exists=True)
- `reports/dev_tuning_metrics.csv` (unknown, exists=True)
- `reports/dev_tuning_model_family_status.csv` (unknown, exists=True)
- `reports/dev_tuning_pipeline_audit.csv` (unknown, exists=True)
- `reports/dev_tuning_retry_failures.csv` (unknown, exists=True)
- `reports/dev_tuning_retry_metrics.csv` (unknown, exists=True)
- `reports/dev_tuning_split_card.md` (unknown, exists=True)
- `reports/dev_tuning_stability_summary.csv` (unknown, exists=True)
- `reports/dev_tuning_summary.md` (unknown, exists=True)
- `reports/featureopt_v1/03_tuning_results.csv` (unknown, exists=True)
- `reports/featureopt_v1/03_tuning_summary.md` (unknown, exists=True)
- `reports/refined_tuning_adequacy_audit.csv` (unknown, exists=True)
- `reports/refined_tuning_adequacy_audit.md` (unknown, exists=True)
- `reports/refined_tuning_best_configs.csv` (unknown, exists=True)
- `reports/refined_tuning_candidate_selection.csv` (unknown, exists=True)
- `reports/refined_tuning_failures.csv` (unknown, exists=True)
- `reports/refined_tuning_metrics.csv` (unknown, exists=True)
- `reports/refined_tuning_pipeline_audit.csv` (unknown, exists=True)
- `reports/refined_tuning_stability_summary.csv` (unknown, exists=True)
- `reports/refined_tuning_summary.md` (unknown, exists=True)
- `reports/refined_tuning_warning_logic_audit.csv` (unknown, exists=True)
- `reports/stabilized_refined_tuning_best_configs.csv` (unknown, exists=True)
- `reports/stabilized_refined_tuning_candidate_selection.csv` (unknown, exists=True)
- `reports/stabilized_refined_tuning_failures.csv` (unknown, exists=True)
- `reports/stabilized_refined_tuning_metrics.csv` (unknown, exists=True)
- `reports/stabilized_refined_tuning_pipeline_audit.csv` (unknown, exists=True)
- `reports/stabilized_refined_tuning_stability_summary.csv` (unknown, exists=True)
- `reports/stabilized_refined_tuning_summary.md` (unknown, exists=True)
- `reports/tuning_policy_card.md` (unknown, exists=True)
- `reports/virtual_alloy_dilution_grid.csv` (unknown, exists=True)

## Original tuning artifact found
- `reports/feature_optimized_mainline_v2/04_tuning_results.csv`: True, rows=12

## Modification boundary
- No source/protected files modified; only this new audit directory was written.
