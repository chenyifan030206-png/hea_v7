# ML audit postmortem README

## 任务目的

本 postmortem 解释早期 ML audit 为什么第一轮没有识别 `feature_optimized_mainline_v2` 中已经存在的 tuning engineering，并给出后续 audit 的修正规则。

## 读取范围

- `manuscript/workflow_audits/_ml_manuscript_data_package_v1/`
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/`
- `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/`
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/`
- `reports/feature_optimized_mainline_v2/04_tuning_results.csv`
- `reports/feature_optimized_mainline_v2/04_tuning_spaces.yaml`
- `reports/feature_optimized_mainline_v2/04_tuning_summary.md`
- `scripts/feature_optimized_mainline_v2/run_fullsearch.py`
- `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv`
- `reports/feature_optimized_mainline_final_innovation_seal/99_final_innovation_seal_report.md`

## 输出边界

本次只创建 postmortem 文件；未重训模型，未重新 HPO，未重新筛选候选，未修改 ML artifacts、datasets、candidate artifacts、model files、figures 或 manuscript sections。

