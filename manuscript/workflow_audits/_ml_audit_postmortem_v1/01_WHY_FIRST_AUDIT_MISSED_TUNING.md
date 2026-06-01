# Why first audit missed tuning

## 直接原因

第一轮 ML audit 主要在寻找 final hyperparameter artifacts，例如 `params_json`、`hyperparameter`、`model params`、`final model hyperparameter` 这类显式超参数保存文件。这个搜索方向可以判断“最终逐项超参数是否被保存”，但不能充分判断“是否存在 tuning engineering / tuning provenance”。

## 关键误判

缺少 `params_json` 不等于缺少 tuning。`reports/feature_optimized_mainline_v2/04_tuning_results.csv` 明确保存了 `task`、`subset_id`、`model_family`、`tuning_candidate`、`feature_count` 和任务指标；`04_tuning_summary.md` 明确写明 `Tuning candidates evaluated: 12`，并声明这是 `controlled branch-local sweep`。因此正确结论应为：

- tuning evidence 存在；
- row-level explicit final hyperparameters 未完整保存；
- 两者不能混为一谈。

## 为什么应该更早搜索 `04_tuning_results.csv`

当前 final seal 的 `02_final_model_composition.csv` 中 `selected_source` 全部为 `v2 optimized`，说明 final innovation seal 不是孤立 artifact，而是来自 `feature_optimized_mainline_v2` 的模型-特征组合封板。只要 final seal 指向 `v2 optimized`，audit 就必须回溯：

- `reports/feature_optimized_mainline_v2/03_full_benchmark_results.csv`
- `reports/feature_optimized_mainline_v2/04_tuning_results.csv`
- `reports/feature_optimized_mainline_v2/04_tuning_spaces.yaml`
- `reports/feature_optimized_mainline_v2/04_tuning_summary.md`
- `scripts/feature_optimized_mainline_v2/run_fullsearch.py`

第一轮只把 “hyperparameter artifact missing” 作为缺口，没有优先建立 final seal lineage，因此漏掉了 v2 branch tuning artifact。

## Prompt 是否被遵守

Codex 第一轮总体遵守了当时 prompt：它寻找了 hyperparameter、params、benchmark、performance、OOF、SHAP、candidate 等文件，并把 final hyperparameters 标记为 missing。但 prompt 本身过窄：它要求“找 final hyperparameters”，却没有强制“先做 branch lineage reconstruction”。因此错误不是伪造或越界，而是 audit priority 不充分。

## 正确结论

- 第一轮结论“final explicit hyperparameters missing”是对的。
- 第一轮隐含结论“tuning evidence missing”是不完整的。
- 修正后结论：`feature_optimized_mainline_v2` 有 branch-local controlled tuning evidence；但 final seal 没有保存完整逐项超参数。

