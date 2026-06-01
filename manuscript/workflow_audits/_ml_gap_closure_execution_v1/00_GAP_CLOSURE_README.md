# ML gap-closure execution README

## 目的
本次执行只做缺口闭合型派生分析，目标是补充 ML manuscript-readiness 检查所需的统计表、误差分位数、候选空间描述、SHAP 对齐 QA 与 artifact 保护记录。

## 执行环境
- 使用 Conda 环境：`hea_v7`。
- 未创建新环境，未安装新包。

## 输出边界
- audit 输出目录：`manuscript/workflow_audits/_ml_gap_closure_execution_v1/`。
- derived 数据目录：`reports/derived_ml_gap_closure_v1/`。
- 所有 derived 表均标记为 `derived_gap_closure_v1`，不替换 mainline artifact。

## 未执行事项
- 未重训模型，未重新筛选候选，未保存 model objects，未生成图。
- 未修改 `data/releases/`, `data/features/`, `reports/feature_optimized_mainline_final_innovation_seal/`, `reports/feature_optimized_mainline_v2/`, candidate artifact、model 文件或 manuscript sections。
