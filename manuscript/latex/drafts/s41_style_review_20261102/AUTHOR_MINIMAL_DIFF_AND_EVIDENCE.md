# 4.1 中文润色差异与论点—证据审查（2026-11-02）

## 版本
- 活动正式基准：fix/s41-minimal-citations-20261102 的 manuscript/latex/sections/04_results_discussion.tex §4.1。
- 独立候选：SECTION_4_1_POLISHED_CANDIDATE.tex。**未覆盖正式源码或图件，未重新编译 PDF**。
- 语言标尺：作者确认的 Introduction / 3.4 / 3.5 / 4.1，自有 Results and Discussion Skill 及 manuscript/WRITING_AND_CODEX_WORKFLOW_README.md。
- 本轮用户上传 chatgpt-2026-11-02.json 经实际读取，仅含一个名为“27”的聊天导航列表（约6KB），没有可用的完整多轮论文改稿正文；写作偏好主要依据当前会话以及仓库中作者确认的样例，不能将该 JSON 宣称为完整聊天历史。

## 段落审校

| 段落 | 保留内容 | 最小修订及原因 | 证据 |
|---|---|---|---|
| P1 | Fe–Co–Ni–Cr–Al–Ti 的性能/相结构任务需求及已有两篇引文 | 将“已有数据缺乏对应关系”明确到不同文献记录和标签分散；引入图4的主题但不把段落改成数据概述 | Xu review（背景）；Borg original Scientific Data（数据库记录） |
| P2 | Fig4a Fe、Co、Ni、Cr、Al、Ti 与 Al+Ti、Al/Ti、Ni/(Al+Ti) 结构及宽覆盖 | 去除“全部六项任务轨迹均完整显示”的隐含说法。用“已绘制任务记录”和“结合各任务独立数据”分别限定图像和源数据证明范围 | Fig4a wrapper + FIG4A_MEMBERSHIP_AUDIT.csv |
| P3 | Fig4b 宽分布/高值尾部；HV 530、94.7–1183.0、159条/30%；YS/UTS 1067/538，1170/1344 MPa；EL 617，27.5% | 将概括性的“这些结果表明”换成各任务对强化高值识别和塑性筛查的实质作用；把 Li/Zhang 引文附到外部“硬度/相结构回归分类方法先例”，本项目统计数值仍由自身数据支持 | 六个任务 release 数据、Fig4b；Li DOI 10.1016/j.jallcom.2023.171735；Zhang DOI 10.1038/s41524-025-01560-2 |
| P4 | Fig4c 4090/2465/2106/1616 与 448/207/176/64，chord 共现 | 更明确区分“本研究相标签共现”与“外部 HEA 多相结构分类研究”，补充低频相需下一节逐类评价 | 自身 phase_risk_internal.csv、Fig4c；He DOI 10.1038/s41524-025-01597-3，Zhao DOI 10.1039/D3TA06402F |
| P5 | 统一成分描述、数据互补 | 收束到下一节对模型实际 OOF 与低频分类能力的检验，避免空泛“全部输入充分” | 本节数据结构与 §4.2 任务 |

## 已验证 Figure4a 科学关口（高优先级，独立于润色）

依据 manuscript/workflow_audits/s41_final_integration_20261028/FIG4A_MEMBERSHIP_AUDIT.csv：
- HV 共用记录组：原始可得 315 种非重复成分；旧图实际绘制 104 条。
- YS-high：288 种原始独立成分，跨任务归属丢失 153；旧图绘制 45。
- UTS-high：181 种原始独立成分，跨任务归属丢失 163；旧图绘制 12。
- **EL-good：204 种原始成分；旧图仅分给其 4 种，过筛后绘制 0，且没有该组中心轨迹。**
- phase-risk：1161 种原始成分，跨任务归属丢失 472；旧图绘制 140。
因此旧 Figure4a **不能证明五个可视分组/六个任务的完整成分覆盖**。本轮稿件的图像措辞已作限缩；要让正式论文声称完整任务比较，需另立经作者授权的 Fig4a 修复任务，重新计算每一组轨迹/分位并核对图注、版式。不得以替换文献或润色替代修图，也不得擅自重绘当前正式图。

其他图件：Figure4b/c 的总样本量、阈值和相标签数与以前的 release 对账在本轮使用，未改动任何值；4.1 中“27.5% 阈值附近密度充分”已在 PR18 删除，旧审计在 ±1 个百分点仅得到 13/617 条，不能恢复。

## 引用与书目状态
当前候选沿用 PR18 已审三组 citation keys，**不新增 DOI 或书目**：
- SmallDataMaterialsML2023 + Borg2020_MPEAPropertiesPhases：背景异质性；Xu 为综述例外，Borg 为原始数据库；
- CompositionHardnessHEA2023 + Zhang2025_ElementalNumericHEA：硬度回归/分类与特征方法先例；Li 的官方 2025 JIF 证明仍标 PENDING，不将其自动计作合格；
- He2025_BCCFCC_RHEA + Zhao2024DescriptorPhaseMap：相类别/共存结构预测与实验研究；不将它们描述为采用本研究的多标签共现编码。

引用支撑的是外部一般研究，不是本研究内部样本量或图4统计。不能重用前三章相同“论点–证据”对作装饰。

## 静态检查和发布门槛
- 候选正文：与正式原文同一 subsection label、一个 Figure4 input，五个中文段落、三组引用；任务数据数量/阈值/相标签统计未修改。
- 任何主动修改的正式章节和 BibTeX：**零**；图/模型/候选/实验数据：**零**。
- 尚未执行主文编译、逐页截图、CI 检查；不得报告 PDF 已更新。
- 候选状态：DRAFT_READY。Figure4a 科学门槛 OPEN；Li 2023 官方 2025 JIF 仍 PENDING。

## 用户审阅建议
优先检查 P2 是否满足作者对 Fig4a 由浅入深的叙述要求，同时注意图像问题。认可文字后再指令 Codex 应用；若作者允许 Fig4a 修图，须单独重新检验全六任务源数据、对图作科学审查，再讨论正式发布。
