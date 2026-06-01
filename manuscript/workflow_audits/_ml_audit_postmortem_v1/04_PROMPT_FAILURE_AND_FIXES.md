# Prompt failure and fixes

## Original prompt weakness

早期 prompt 强调“找 missing metrics、hyperparameters、selected features、OOF、SHAP、candidate data”，但没有强制先建立 final seal 到 upstream branch 的 lineage。因此 Codex 以“final hyperparameter artifact 是否存在”为主轴，而不是以“主线工程证据链是否完整”为主轴。

## Missing keyword / search pattern

早期搜索没有把 v2 tuning 文件族设为 mandatory。尤其缺少对 `04_tuning_results.csv`、`04_tuning_spaces.yaml`、`04_tuning_summary.md` 和 `run_fullsearch.py` 的强制优先读取。

## Mandatory file family for future

- `**/04_tuning_results.csv`
- `**/*tuning_spaces*.yaml`
- `**/*tuning_summary*.md`
- `**/run_fullsearch.py`
- `**/*feature_optimized_mainline_v2*`
- `**/*model_composition*.csv`
- `**/*final_innovation_seal*`

## Improved prompt rules

1. 在找 hyperparameters 之前，必须先回答：final seal 的 upstream branch 是什么？
2. 如果 final seal 中出现 `selected_source = v2 optimized`，必须读取 `feature_optimized_mainline_v2` 全套 benchmark / tuning / selection artifacts。
3. 不得把 `params_json missing` 写成 `tuning missing`。
4. tuning audit 必须分成三层：
   - tuning metric evidence 是否存在；
   - tuning search space / method 是否存在；
   - final row-level hyperparameters 是否显式保存。
5. derived HPO 只能用于后验 robustness audit，不能替代 original branch tuning provenance。
6. final conclusion 必须同时报告：
   - original tuning artifact found yes/no；
   - original explicit params found yes/no；
   - final seal traced to tuning yes/no。

