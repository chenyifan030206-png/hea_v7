# hea_v7 顶刊风格科学绘图协议

## Purpose

本协议用于规范 hea_v7 论文中的模型性能图、描述符解释图、适用域/不确定性图、CAND 发现图、实验验证图和补充诊断图。它只定义绘图标准，不生成新科学结果，不修改数据、模型、候选排序或 manuscript 结论。

## A. General plotting principles

- 每张图先服务一个主结论；如果一个 panel 不能支撑主结论，应移入 Supplementary 或删除。
- 主文图只保留支撑主线的 panel；过密、审计性、诊断性图默认进入 Supplementary。
- 常规 benchmark 不要压过 framework / CAND / validation route；模型性能是支持证据，不是全文唯一主线。
- 图注必须区分 prediction、interpretation、planned validation 和 completed experiment。
- 所有图必须能在单栏或双栏 LaTeX 中清晰阅读；单栏图不能依赖密集小字。
- 所有数值必须来自真实 project artifacts、已完成实验数据或明确的 dummy/template 示例；不能补造模型指标、SHAP 值或实验结果。
- 图中不要写过长解释文字；解释放在 caption、Methods 或 Supplementary。

## B. Global style

- 输出格式：PDF/SVG 用于矢量编辑，PNG 600 dpi 用于预览和快速沟通。
- 字体：优先 Arial/Helvetica；纯 Matplotlib fallback 使用 DejaVu Sans；中文规划图可使用 SimHei 或 Noto Sans CJK。
- 主线条宽：1.0--1.5 pt；辅助线 0.6--0.8 pt。
- 坐标轴：除 heatmap、matrix 或 table-style figure 外，默认关闭 top/right spines。
- 网格：浅灰色、低透明度，只作为读数辅助。
- panel label：左上角加粗小写 `(a)`, `(b)`, `(c)`；位置和字号保持一致。
- 颜色：使用 colorblind-safe palette；避免饱和 rainbow；避免默认红绿冲突。
- 图宽建议：单栏 85--90 mm；双栏 170--180 mm。
- 布局：优先使用 `constrained_layout`、`GridSpec` 或 `subplot_mosaic`；避免手工硬调导致导出后错位。
- 坐标和单位：所有轴标签必须包含物理量和单位；模型指标必须标明数据来源。

## C. Recommended style libraries

以下库只作为可选灵感，不是强制依赖：

- SciencePlots：可用时采用 `science` / `nature` / `no-latex` 风格。
- TUEplots：用于论文尺寸和字号控制。
- Matplotlib `constrained_layout` / `subplot_mosaic`：默认推荐。
- SHAP 官方 plotting functions：只有当原始 SHAP `Explanation` objects 可用时使用。

如果依赖缺失，使用纯 Matplotlib fallback，不安装新包，不阻断绘图工作。

## D. hea_v7 figure-specific rules

### Fig. 1: Collaborative screening framework

- Manuscript function：定义全文设计哲学和 Figure 1 narrative anchor。
- Preferred layout：三栏或横向流程图；panel (a) data foundation, (b) screening engine, (c) CAND validation route，底部 quality-assurance layer。
- Data required：framework logic, CAND list, validation route on 316L。
- Main-text vs Supplementary：主文核心图。
- Visual center：collaborative prioritization engine 和 validation-priority CAND route。
- Must not claim：不能写成实验已经完成验证；不能写成候选为最终最佳合金。

### Fig. 2: Dataset and task-role design

- Manuscript function：说明任务角色、数据基础和 claim-boundary。
- Preferred layout：compact table + small distribution panels；避免大面积 pass/fail 图。
- Data required：final release label distributions, task-role policy, source counts if needed。
- Main-text vs Supplementary：主文只放关键架构；全审计表进 Supplementary。
- Visual center：signal--role--evidence mapping。
- Must not claim：不能把数据充分性写成实验验证充分性。

### Fig. 3: Feature engineering and feature optimization workflow

- Manuscript function：展示物理描述符层级和 feature-optimized implementation。
- Preferred layout：descriptor group hierarchy + task-specific selected model/subset summary。
- Data required：selected feature subsets, model composition, feature group counts。
- Main-text vs Supplementary：简化 workflow 可进主文；完整 feature list/search log 进 Supplementary。
- Visual center：physics-informed descriptor hierarchy to task-specific models。
- Must not claim：不能写成特征解释证明机制；不能暗示候选排序反向指导了特征选择。

### Fig. 4: Data adequacy and task-role support

- Manuscript function：说明各任务为何有足够数据/标签支撑筛选角色。
- Preferred layout：label distribution + task-role compact matrix。
- Data required：label counts, positive-class share, task release summaries。
- Main-text vs Supplementary：主文仅保留信息有变化的图；all-zero/pass-fail audit 进表格或 Supplementary。
- Visual center：task-specific data support。
- Must not claim：不能把标签覆盖写成真实涂层性能证明。

### Fig. 5: Feature-optimized model performance

- Manuscript function：展示 feature-optimized models 的 performance evidence。
- Preferred layout：parity/residual for HV regression；classification tasks 用 compact metric lollipop/small multiples。
- Data required：real benchmark/OOF/held-out metrics and predictions。
- Main-text vs Supplementary：主文放代表性任务和综合 metric；全模型池和全指标进 Supplementary。
- Visual center：performance with claim-boundary-aware interpretation。
- Must not claim：不能写成模型保证实验性能。

### Fig. 6: Descriptor interpretation and applicability evidence

- Manuscript function：说明模型行为与描述符族、适用域和 prediction-confidence evidence 的关系。
- Preferred layout：group importance bar/stacked bars + applicability/OOD inset。
- Data required：real SHAP/permutation/group importance, OOD/applicability indicators。
- Main-text vs Supplementary：主文只放压缩总结；全 SHAP dependence grid 进 Supplementary。
- Visual center：descriptor interpretation and applicability-domain indicators。
- Must not claim：不能写成 SHAP 或描述符解释证明机制。

### Fig. 7: Applicability-aware CAND discovery

- Manuscript function：展示最终 CAND 在 virtual composition/design space 中的位置和实验优先级。
- Preferred layout：composition-space projection or benefit-risk landscape with CAND markers。
- Data required：final CAND scores/ranking/shortlist, virtual candidate pool/projection if available。
- Main-text vs Supplementary：主文核心图。
- Visual center：CAND markers and validation-priority composition cluster。
- Must not claim：不能写成全局最优；不能把 projected landscape 写成真实相图。

### Fig. 8: Actual composition and phase constitution validation

- Manuscript function：展示实际涂层成分、稀释和相结构验证。
- Preferred layout：SEM/EDS/EPMA maps + composition bars + XRD patterns。
- Data required：真实 SEM/EDS/EPMA/XRD 数据。
- Main-text vs Supplementary：代表性 CAND 进主文；全 mapping/spectra 进 Supplementary。
- Visual center：nominal powder vs actual coating composition, phase constitution。
- Must not claim：没有真实数据时不能作为 Results；不能把名义成分写成实际涂层成分。

### Fig. 9: Mechanical response and strength--toughness validation

- Manuscript function：展示 CAND 的实际力学响应。
- Preferred layout：HV map/boxplot + strength--ductility or strength--toughness panel。
- Data required：真实 HV/strength/ductility/toughness tests and replicates。
- Main-text vs Supplementary：关键候选进主文；完整重复实验和统计表进 Supplementary。
- Visual center：measured mechanical response。
- Must not claim：不能把单项硬度结果写成完整强韧性验证。

### Fig. 10 optional: TEM-based L1$_2$ verification and mechanism schematic

- Manuscript function：当 TEM/SAED/HRTEM/STEM-EDS 证据存在时，支撑机制讨论。
- Preferred layout：TEM evidence + schematic, not schematic alone。
- Data required：真实 TEM/SAED/HRTEM/STEM-EDS 数据。
- Main-text vs Supplementary：只有直接证据充分时进主文；否则放 Supplementary 或保留 planning route。
- Visual center：TEM-based L1$_2$ verification。
- Must not claim：没有 TEM 证据时不能写成已经确认 L1$_2$。

## E. Regression/model-performance plotting skill

- 使用 parity plot，加入 `y=x` identity line。
- fitted line 只能作为 model-bias visualization，不替代 identity line。
- parity plot 下方建议放 residual panel，显示 residual vs observed 或 residual vs predicted。
- 当分布差异重要时，可加 marginal histograms/KDE for true and predicted distributions。
- 只标注来自真实 artifacts 的 R2/RMSE/MAE；不补造指标。
- train/test 或 OOF/held-out 用 muted colors 和 alpha 区分；外部验证必须单独标记。
- 只有 repeated CV 或 uncertainty artifacts 存在时使用 error bars。
- 多任务时优先 small multiples with shared axes；主文显示代表性任务，全任务进 SI。

## F. SHAP / descriptor interpretation plotting skill

- Global plot：优先 beeswarm + mean(|SHAP|) bar 或 side bar。
- Dependence plot：只展示 top 3--6 descriptors，加入 LOWESS trend；可标出 model-response threshold，但必须来自真实 artifacts。
- Interaction plot：只有真实 interaction values 时使用；不得伪造交互。
- Heatmap/waterfall/force plots：默认 Supplementary，除非解释某个特定 CAND case。
- Network plot：可作为 SI diagnostic；不能作为主文机制证明。
- 图题和 caption 必须写 descriptor interpretation 或 model-behavior evidence。
- 严禁写成 SHAP 证明材料机制。

## G. CAND discovery plotting skill

- Fig. 7 优先使用 virtual composition-space projection with CAND markers。
- 标记角色：
  - `CAND_00006`：primary validation-priority candidate；
  - `CAND_06220`：near-neighbor robust candidate；
  - `CAND_00595` 和 `CAND_12941`：perturbation candidates；
  - `CAND_00002`：boundary candidate；
  - `CAND-center`：representative center。
- 标签不能暗示全局最优。
- Allowed wording: validation-priority CAND compositions。
- Forbidden wording: optimum alloy, optimal alloy discovered。

## H. Experimental validation plotting skill

- 明确区分 nominal powder composition、blended powder recipe 和 actual coating composition。
- SEM/EDS/EPMA maps 只有真实数据存在时使用。
- XRD phase constitution 必须来自真实 XRD。
- HV/strength--ductility panels 只能使用已完成测试。
- TEM-based L1$_2$ verification 只有在 TEM/SAED/HRTEM/STEM-EDS 数据存在时才可作为结论。
- 如果实验尚未完成，只能在 planning documents 中写 planned validation route，不写入 Results 结论。

## I. Supplementary downgrade rules

以下情况默认移入 Supplementary：

- panel mostly diagnostic；
- 主要暴露 shortcoming 但不直接支撑主结论；
- 需要长段解释才能读懂；
- 包含 full model zoo、hyperparameters、full feature list、full benchmark table；
- 包含 full candidate pool、full SHAP dependence grid、all OOD/calibration audits；
- all-zero/pass-fail audit charts；
- 过密到单栏/双栏最终宽度不可读。

## J. Quality-control checklist

绘图完成前逐项检查：

- 是否支撑一个明确主结论？
- 所有 plotted values 是否来自真实 artifacts？
- train/test/OOF/held-out/external validation 是否清楚区分？
- 单位和轴标签是否完整？
- panel labels 是否一致？
- 颜色是否 colorblind-safe？
- 最终栏宽下是否可读？
- 是否导出 PDF/SVG 和 600 dpi PNG？
- caption 是否避免 claim overreach？
- 是否避免 forbidden wording？
- 若为实验图，是否只展示 completed experiment？
- 若为解释图，是否只写 descriptor interpretation，不写机制证明？
