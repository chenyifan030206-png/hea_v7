# Corrected tuning provenance model

## 1. Data release

- source file: `data/releases/*.csv`
- current evidence: 冻结 release 为各 performance task 和 phase-risk task 提供目标列/label。
- preserved: row-level release data、target/label columns。
- missing: 与 tuning row 直接绑定的 fold-level provenance 未在 `04_tuning_results.csv` 中保存。

## 2. Feature engineering

- source file: `data/features/<task>/X_all_active.parquet`
- current evidence: feature matrices 为 v2 benchmark、feature selection 和 tuning 提供输入。
- preserved: active feature matrix 和 task-specific feature folders。
- missing: final seal 文件本身不保存完整 feature matrix snapshot，只通过路径/branch lineage 回溯。

## 3. Selected feature subsets

- source file: `reports/feature_optimized_mainline_v2/05_selected_feature_subsets.csv`
- current evidence: 每个 final task 的 selected feature subset、model、feature_count。
- preserved: task-level selected feature-set identity。
- missing: final seal 中不保存逐特征列表；逐特征需回溯 feature subset manifests。

## 4. Full benchmark

- source file: `reports/feature_optimized_mainline_v2/03_full_benchmark_results.csv`
- current evidence: 多模型、多 subset 的 benchmark 指标。
- preserved: task、subset、model、seed、feature_count、性能指标。
- missing: 不等价于最终逐项超参数表。

## 5. Branch-local controlled tuning

- source files:
  - `reports/feature_optimized_mainline_v2/04_tuning_results.csv`
  - `reports/feature_optimized_mainline_v2/04_tuning_spaces.yaml`
  - `reports/feature_optimized_mainline_v2/04_tuning_summary.md`
  - `scripts/feature_optimized_mainline_v2/run_fullsearch.py`
- current evidence: v2 branch 进行了 controlled branch-local tuning proxy；`04_tuning_results.csv` 记录 12 个 tuning candidates 的指标。
- preserved: tuning_candidate-level metric evidence。
- missing: row-level `params_json`、完整 final hyperparameter serialization。

## 6. Final innovation seal model-feature composition

- source file: `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv`
- current evidence: final seal 使用 `v2 optimized` 的 task model-feature combinations。
- preserved: final task、feature subset、model、sealed_metric、v2_metric、warning_label。
- missing: explicit final hyperparameters。

## 7. Derived Optuna HPO robustness audit

- source folder: `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/`
- current evidence: 后续派生 Optuna HPO 对 5 个 performance tasks 进行 robustness audit。
- preserved: trial log、best params、derived CV metrics、baseline-vs-HPO comparison。
- missing: 与 frozen v2 exact protocol 完全同源的 fold mapping。
- boundary: 只能作为 derived SI robustness audit，不能替代原始 v2 tuning provenance，也不能 refreeze mainline。

