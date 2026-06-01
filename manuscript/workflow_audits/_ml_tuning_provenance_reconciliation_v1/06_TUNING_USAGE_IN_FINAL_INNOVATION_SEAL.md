# Tuning usage in final innovation seal

- final innovation seal used v2 optimized task models/features: yes

## Final task model-feature combinations
- performance_hv_regression: extra_trees + FS5_shap_permutation_consensus_top50; found_in_v2_tuning=True; params_found=False
- performance_hv_high_cls: random_forest + FS5_shap_permutation_consensus_top120; found_in_v2_tuning=True; params_found=False
- performance_ys_high_cls: random_forest + FS1_correlation_pruned_t0p95; found_in_v2_tuning=True; params_found=False
- performance_uts_high_cls: random_forest + FS1_correlation_pruned_t0p95; found_in_v2_tuning=True; params_found=False
- performance_elong_good_cls: random_forest + FS4_ga_multiobjective_pilot; found_in_v2_tuning=True; params_found=False
- phase_risk_internal: ovr_random_forest + FS1_correlation_pruned_t0p975; found_in_v2_tuning=True; params_found=False

## Direct hyperparameter preservation
- Did final innovation seal directly include v2 tuning parameters: no explicit hyperparameter columns found in `02_final_model_composition.csv` or `04_tuning_results.csv`.
- Are final hyperparameters explicitly preserved: no, not as row-level params_json in current recovered artifacts.

## Safe wording if params missing
- 可写：最终封板采用了 v2 feature-optimized branch 中记录的 selected model-feature configurations，并存在 branch-local controlled tuning evidence。
- 不可写：最终模型的完整逐项超参数已在封板 artifact 中完整保存。
