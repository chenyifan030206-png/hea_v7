# CODEX — §4.2 文献与 Figure5/6 来源追溯（研究审查阶段；严禁正式回填）

## 作者审批边界
作者要求按先论证/文献/中文润色→作者审核→另行授权 Codex 正式回填的两阶段协议执行。当前资料仅为 DRAFT_READY。**不允许修改 04_results_discussion.tex、活动 BibTeX、图5/图6、冻结模型、数据、排名、正式 PDF 或主分支**。也不准重训模型来“统一”图表数值。新建单独 Draft PR，仅包含本任务分析和审计文件。

## 先读的确切资料
1. 当前 PR25 commit 93a1fe494377538027a725b7029d79c18f616dea (正式 Figure4 位置修复，21页，Fig4/5/6 物理页11/12/13), 从该确切 commit 读取 Section4.1/4.2、Figure5和Figure6 wrapper。
2. 当前目录 S42_STYLE_FIGURE_LOGIC_QUANTIFIED.md、SECTION_4_2_REVIEW_DRAFT.md、S42_REFERENCE_SHORTLIST_REVIEW_ONLY.csv。逐句追踪图示是否支持草稿。
3. AGENTS.md、最新 PROJECT_HANDOFF_LOG.md；从分支 docs/writing-workflow-s41-polish-20261102 只读访问 manuscript/WRITING_AND_CODEX_WORKFLOW_README.md；.agents/skills/hea-v7-literature-discovery、hea_citation_evidence_gate、hea_citation_auditor、hea_manuscript_writer；§4.1 已批准中文原文；Results Discussion Skill 及 chinese_rhetoric_and_paragraph_protocol/section_4_logic_and_evidence_gates；figure style Skill。
4. PR14 audit 目录 ch4_literature_pool_codex_20261029 的 VERIFIED_LIBRARY、CLAIM_TO_SOURCE、FULLTEXT_EVIDENCE_REVIEW、CH1_3_EXCLUSION_34，PR16 新增16篇的确切台账。必须按规范化 DOI 对前三章34篇和 PR14/PR16 去重。

## A. Figure5/6 真正的图源审核（优先完成）
- 确认 Fig5 当前 SVG、PNG、正式 PDF 图属于哪一个 frozen result layer/脚本；取逐任务 FS0 与优化后主要指标、特征数、CV folds、选择范围、描述符筛选是在训练折内还是发展层。核对六项 Δ +0.024/+0.012/+0.033/+0.033/+0.018/+0.008 的原始未四舍五入值。记录图5彩色条是“指标基值+增量”，非同一尺度上的可比性能优劣。
- Fig6 FINAL per-task SVG 一共六幅。核查 HV regression R2/MAE/RMSE/rho 与 FN/FP；HV-high、YS-high、UTS-high、EL-good 的混淆矩阵 TP/FP/FN/TN、精确率、召回、Brier 和 ROC/PR；phase-risk micro vs macro PR-AUC 0.932/0.752 和每标签指标。**按 phase_risk_internal.csv 的 label columns 与 OOF 输出核实 label-wise prevalence 的顺序、分母及图4c是否同口径**，任何错位即 BLOCKED。
- 对账旧 manuscript/workflow_audits/_ml_manuscript_data_package_v1/06_FEATURE_OPTIMIZATION_BEFORE_AFTER_PERFORMANCE.csv (HV after≈0.818, HV-high≈0.949) 与 Fig5/Fig6 (0.811,0.943): 是模型/特征集、数据版本、OOF 切分还是绘图层数值差异？保留全部上游记录，不更改冻结主线。结果写 METRIC_PROVENANCE_DIFFERENCE.csv、README 中结论 VERIFIED_LAYER / UNRESOLVED / BLOCKED。
- 确定 0.5 分类阈值是模型概率阈值、4.1 的 586HV/1170MPa/1344MPa/27.5% 是实际性能标签阈值，两种阈值不可混淆；同一原始 HV 回归与 HV-high 共用记录，独立性不能双计。
- 不把 OOF 解释成独立激光熔覆验证；不把 T1–T4 概率说成实测强度/塑性，不从材料经验推断未实际展示的误差和机制。
- Fig5/6 若需布局调整，记录建议，未经新授权不能变动当前 Figure4/5/6 正式图片或 figure wrapper。

## B. 文献追加和句子级证据
- 对规划表7篇逐条复核：C03、A02、N01 (10.1038/s41524-026-02189-5)、N02 (10.1038/s41524-025-01873-2)、N03 (10.1016/j.msea.2025.148527)、C04、A03。
- N01 为直接高熵合金少数相类别研究，优先核对2026正式出版卷文章号、实验材料、各分类任务、减少不平衡的具体策略、Discussion少数 BCC+FCC 的问题；只用于“少数类独立评价/数据不均衡”的论据，不作为我们模型微/宏PR数值证据。
- C03 优先核验 RF/DNN 在 CALPHAD 相分数插值/外推场景性能不同（npj Comput Mater 2024 10:172），仅用于外推边界问题。
- N02 为高熵碳化物陶瓷，不能移植为金属熔覆；N03 是抗压塑性不是EL-good室温拉伸，publisher fulltext/JIF 尚待核；C04 已在4.1对同一“描述符改善硬度”论点使用，尽量避免机械重复。A03 生化泄漏研究仅保留方法参照，不可说“本项目已经排除全部泄漏”。
- 以 DOI 去重并验证官方2025 JIF>=6。身份、摘要、指定论文全文和图表数据按L0–L4标明；无合法全文标 PENDING，禁止声称L3。
- 原始 4.2 文献 MatFold2025、Hu2024FeatureFilter、Zhang2024SmallSampleML、Wang2025TwoStepHEAPhase、Guo2025MLPhaseFramework、Li2016_TRIPHEA、MaWu2019_HeterogeneityStrengthDuctility、George2019_NatRev、Umoru2026HEAPhaseML、Wu2025GANPhasePrediction 按“是否直接支持4.2具体句子/是否前三章已用/是否综述/2025官方IF是否≥6”逐篇审查，不许因为原稿存在就自动沿用。
- 成果至少：REFERENCE_DOI_DEDUP.csv、CLAIM_TO_SOURCE_42.csv、VERIFIED_NEW_S42.csv、FULLTEXT_LOCATORS.csv、JIF_GATE.csv、PENDING_S42.csv、BIB_PROPOSALS_UNAPPLIED.bib（只放身份/论点核验通过的建议，别写进正式bib）、SEARCH_LOG.csv。新增真正直接证据不超过必要数量，切勿凑书目。

## C. 中英文稿、审查结论和保护交付
- 对 S42_STYLE_FIGURE_LOGIC_QUANTIFIED 的段落逻辑逐项核对 4.1 已批准风格。保留 7 段分工，避免一段一个模型的“指标报表”与密集 task/response layer 英文。只更正草稿的证据错误和明显错配；如出现实质科学调整，提交 REVISION_PROPOSALS.md 供作者下一轮审定，不得自行宣布文本定稿。
- 工作目录仅 manuscript/workflow_audits/s42_figure_logic_literature_draft_20261102_codex/ 或本次审查目录新增补充文件；记录来源 commit、只读访问、图源路径、hash、未完成核验门槛、作者待决点。
- 新分支 push，创建独立 Draft PR（不合并）。检验 PR 文件列表必须全部为独立审计文件，活动 TeX/BibTex、PDF、Fig4/5/6、冻结数据、实验记录的 SHA256 与 PR25 基线相同。**当前阶段不要编译新的正式PDF，也不要提交所谓正式4.2**。
- 最后报告审定模型指标的层级、数值不一致的原因/仍未闭合处、新文献各 DOI 与证据等级、草稿所需最小更改及新 PR 链接。
