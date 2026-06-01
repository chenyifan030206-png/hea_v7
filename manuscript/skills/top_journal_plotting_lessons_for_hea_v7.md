# hea_v7 顶刊绘图经验总结与本地化规范

## 1. 顶刊绘图总原则

- 每张图只服务一个主结论。图的视觉中心必须对应论文主线，而不是把所有可画内容塞进同一版面。
- 主文图优先突出 framework、CAND、validation route 和关键证据；常规模型诊断只在必要时以压缩形式出现。
- 诊断性、审计性、过密图默认放 Supplementary，尤其是 full model zoo、全特征列表、全 SHAP dependence grid、全 OOD/calibration audit。
- 图注必须区分 prediction、interpretation、planned validation 和 completed experiment。
- 不允许 dummy 图进入正式主文；dummy data 只能用于模板语法演示。
- 真实数据 smoke-test 图只能用于视觉 QA，不自动构成 manuscript result。

## 2. GitHub / plotting tool lessons

- SciencePlots：适合参考 science / nature / ieee-like 的简洁风格，但在本项目中只作为可选 inspiration；缺失时不安装、不阻塞绘图。
- TUEplots：适合控制论文图尺寸、字体和栏宽一致性；本项目可借鉴其“先定栏宽再定字号”的思路。
- Matplotlib `constrained_layout` / `subplot_mosaic`：优先用于多 panel 图，减少坐标轴标签、legend、colorbar 和 panel label 重叠。
- SHAP 官方 plotting logic：beeswarm 用于全局 feature effect，dependence plot 用于单变量 model-behavior；在 hea_v7 中只能表述为 descriptor/model-behavior interpretation。
- 工具库不是科学证据。图形风格不能替代真实 artifact、真实实验或已核验 citation。

## 3. User-provided plotting material lessons

- Regression scatter/parity 图应包含 `y=x` 参考线；拟合线只用于观察 bias，不能替代 identity line。
- Regression 图可加入边缘分布和 residual panel，使 true/predicted 分布与误差结构同时可读。
- SHAP global 图推荐 beeswarm + importance bar 的组合；如果只有汇总表，则用 mean(|SHAP|) 或 normalized group importance 的 lollipop/bar。
- SHAP dependence grid 只展示 top 3--6 descriptors，可加 LOWESS 或 rolling trend；threshold line 必须来自真实模型或任务定义。
- SHAP interaction matrix / network / heatmap 默认是 Supplementary diagnostic，不作为主文机制证明。
- CAND-space 图应使用 candidate label 和 manuscript role，强调 validation-priority compositions，不暗示全局最优。

## 4. hea_v7 figure-by-figure mapping

### Fig. 5 model performance

- 优先使用真实 y_true/y_pred 时生成 parity + residual。
- 如果只有任务级 summary，则生成 task-level lollipop/heatmap，不强行画 parity。
- 主文只放代表性任务与综合指标，全任务细节进 Supplementary。

### Fig. 6 descriptor interpretation and applicability evidence

- 优先使用 `shap_group_importance.csv` 或 `shap_global_importance.csv` 做 group/feature contribution。
- 如果有真实 SHAP arrays 和 feature values，可画 beeswarm/dependence；没有时不能伪造。
- caption 必须写 descriptor interpretation，不写机制证明。

### Fig. 7 CAND discovery

- 如果有 candidate pool/projection，优先画 virtual composition/score landscape。
- 如果只有 CAND score/ranking/shortlist，则画 score/rank lollipop 和 table-like role figure。
- CAND label 必须使用真实 candidate IDs 和 nominal at.% composition。

### Fig. 8 actual composition and phase constitution

- 只能使用真实 SEM/EDS/EPMA/XRD 数据。
- 必须区分 nominal powder composition、blended powder recipe 和 actual coating composition。
- 没有实验数据时只保留 planned validation route，不进入 Results。

### Fig. 9 mechanical response

- 只能使用已完成 HV/strength/ductility/toughness 测试数据。
- 单项 HV 不能被写成完整 strength--toughness validation。
- 代表性候选进主文，全 replicate 和统计表进 Supplementary。

### Fig. 10 TEM-based L1$_2$ verification

- 只有 TEM/SAED/HRTEM/STEM-EDS 真实证据存在时，才能作为主文机制验证图。
- 若无直接证据，只能保留为 planned verification route 或 Supplementary planning note。

## 5. Claim-boundary plotting rules

- CAND is validation-priority composition, not optimum alloy.
- SHAP is descriptor interpretation, not mechanism proof.
- phase-support is phase-compatibility support, not phase fraction prediction.
- nominal powder composition is not actual coating composition.
- L1$_2$ readiness is not L1$_2$ proof.
- coating validation cannot be written as completed before real experiments.
