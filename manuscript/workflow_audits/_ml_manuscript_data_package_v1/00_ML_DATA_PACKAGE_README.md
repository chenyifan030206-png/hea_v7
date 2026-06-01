# ML 数据包说明

## 目的
为后续机器学习相关章节写作和科学充分性检查提供事实型数据包；本文件集只抽取已存在 artifact 中的事实，不进行 manuscript prose、章节逻辑规划或科学叙事优化。

## 搜索范围
- 优先读取 `reports/feature_optimized_mainline_final_innovation_seal/` 冻结主线 artifact。
- 读取 `reports/feature_optimized_mainline_v2/` 中与特征优化、benchmark、OOD、calibration 相关的支持 artifact。
- 读取 `reports/derived_shap_for_manuscript_v1/` 中的 SHAP manuscript 派生 artifact。
- 只读扫描 `reports/`, `outputs/final_benchmark/`, `outputs/deployment/`, `data/releases/`, `data/features/`, `benchmark/` 中与 ML 工作流相关的 CSV/MD/JSON 文件。

## 文件扫描数量
- 扫描到候选源文件：224
- 明确读取或登记源文件：225

## 抽取限制
- 未在 artifact 中出现的超参数、before/after 特征优化指标、OOF 列名、score 公式等均标记为 missing 或 partial。
- 候选相关数据仅按 validation-priority composition 使用，不解释为 optimum alloy。
- SHAP 相关事实仅作为 descriptor/model-behavior 数据，不解释为机制证明。

## 未执行事项确认
- 未修改 ML artifact、候选 artifact、dataset、model 文件或 manuscript/latex/sections/。
- 未重训模型，未重新筛选候选，未生成图。
