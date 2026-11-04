# HEA_v7 论文写作、文献证据、图表分析和 Codex 正式交付 README

**版本：2026-11-02。适用范围：** Fe–Co–Ni–Cr–Al–Ti 论文 Introduction、Methods、Results and Discussion、Conclusions，以及正式图表和引文修改。本文档汇总作者已确认的写作规范与仓库中现有 Skills，是写作流程与权限说明，不是新的实验或计算证据。

## 0. 先锁定科学主线、权限和最新来源

- 现行激光熔覆实验主线严格为 **A–D 四组**（A/VC-4、B/VC-1、C/VC-5、D/VC-6）。早期七组计算候选等旧记录只用于上游追溯，不可重新写成七组实验主线。
- 论文推进：多源文献数据与分任务支持（4.1）→ 冻结模型 OOF/误差/任务可靠性（4.2）→ SHAP 模型归因（4.3）→ T1–T4 Pareto、T5 适用域与五种参考剖面下的 A–D 选择（4.4）→ 激光熔覆实验与组织—力学反馈（4.5）。作者 PPT 内误标的“4.1–4.4”，实际对应正式论文 **4.5.1–4.5.4**，依次是排序验证、1 at.% Fe→Co 与 D 边界、加工硬化和断裂、A 强塑协同。
- **历史规则冲突处理：** 部分旧 AGENTS.md、早期 handoff 中含“七组 VC”“已经证实共格纳米析出”的旧设想。作者较新确认的 A–D 主线与事实证据优先。未经直接 TEM/SAED/STEM 等相应证据，不把纳米共格析出、位错储存、B2/L1₂ 相体积分数等写成 A–D 已证实的实验机制。XRD 未见强峰，不表示完全排除低体积分数的纳米相。
- **事实优先序：** 作者最近确认的版本和科学边界 → 原始实验、冻结模型、真实源 CSV/测量记录 → 最新正式本地 TeX/PDF → 对应最新审计与 Skills → 旧计划/聊天。不能拿旧 handoff 代替原始事实。
- **统计保护：** A–D 中间层 HV0.2 每组合金按同位置规则保留 10 个有效压痕，不能按高低选点；压痕 n 与独立试样 n 分开。一次经机构校核的正式拉伸可以定稿。多版实验报告的指标冲突须查报告版本、工程应变定义、试验部位及作者确认，不可拼接。
- **修改权限：** 默认先提交可审阅草稿。未经明确授权不写入现行正式 TeX、BibTeX、图像、模型或原始数据；不要未经允许重训、重排行候选、合并 PR。

## 1. 每次任务按顺序阅读的 Skills 与源文件

| 阶段 | 必须核对的路径/内容 | 目的 |
|---|---|---|
| 项目权限与版本 | AGENTS.md、manuscript/AGENTS.md、manuscript/PROJECT_HANDOFF_LOG.md、manuscript/REPOSITORY_MANAGEMENT.md、Git status、最新正式分支 | 辨认最新科学决定，保护本地作者修订 |
| 已批准语言及章节 | manuscript/latex/main_elsevier.tex；sections/01_introduction.tex 至 05_conclusions.tex；相应最新正式 PDF；manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md | 学作者已经认可的句式、段落推进与全文避免重复的边界 |
| 综合写作 | .agents/skills/hea_manuscript_writer/SKILL.md；local_skills/hea-v7-literature-writing-audit/SKILL.md 和其 references/low_ai_academic_style.md、section_logic_chain.md、claim_to_reference_mapping.md | 论证卡、中文语感、claim–evidence 对齐 |
| Methods | local_skills/hea-v7-literature-writing-audit/references/methods_quantitative_reproducibility_standard.md；对应冻结代码/CSV | 输入—操作/公式—参数—筛选—输出可复现 |
| Results and Discussion（必读） | manuscript/workflow_audits/s41_final_integration_20261028/handoff_package/local_skills/hea-v7-results-discussion-writing/SKILL.md 及其 references/chinese_rhetoric_and_paragraph_protocol.md、section_4_logic_and_evidence_gates.md、journal_benchmark_analysis.md | 从图示趋势到有根据的定量比较，再到材料学解释 |
| 文献 | .agents/skills/hea-v7-literature-discovery/SKILL.md、hea_citation_evidence_gate/SKILL.md、hea_citation_auditor/SKILL.md、hea_reference_metadata_reconciler/SKILL.md；活动 bib/references.bib | DOI 去重、原文证据分级、引文科学适配 |
| 数据与结论边界 | .agents/skills/hea_data_lookup/SKILL.md、hea_claim_boundary_reviewer/SKILL.md；对应真实源 CSV 和 workflow_audits | 禁止用记忆猜数据、SHAP 当因果、模型评分当实测值 |
| 图表/排版 | local_skills/hea-v7-figure-style/SKILL.md；.agents/skills/hea_latex_qa/SKILL.md；manuscript/FORMAT_GOVERNANCE_ELSEVIER.md；docs/latex_governance/PROJECT_LATEX_EXECUTION_RULES.md | 实际 PDF 的图表位置、引用顺序与可读性 |

**操作要求：** 阅读 Skill 本体并按需继续读取它的 references，不以列出 Skill 名称冒充已执行。文件找不到时记录 NOT_FOUND，不编造路径。用户提供的 PDF 为论文语言/证据范例；应阅读相应段落和图注，不能机械仿写或把别人的实验机制移植为本研究事实。

## 2. 正文前先写“科学论证链”，而不是先堆材料

为每一节生成 paragraph/claim evidence card：
- Section purpose：本节究竟回答什么具体科学问题，与上一节何种疑问承接？
- Source and figure：每段对应哪个真实图板、原始表、CSV、实验记录或冻结计算？
- Observation/contrast：先出现什么趋势、差异、分布、空间形貌，再选多少关键数字解释？
- Measurement scope：单位、测试/加工状态、独立样本 n、统计方式和可能的对比基线？
- Interpretation：从现象可作什么有限度的物理解释，有哪些已测证据交叉支持？
- Literature role：文献支持的是材料现象、理论机制、方法先例还是实验比较，证据到哪一级？
- Bridge：本段还有什么问题需要下一张图/下节具体测量继续回答？

按章节调整论证链：
- **Introduction：** 应用中的真实强塑矛盾 → 高熵合金多元可调空间及 Al/Ti 相选择 → 单目标筛选不足以同时评价延性安全和相风险 → 建立多目标且考虑适用域的筛选与实验验证。已用过的文献论点不要在后文机械重述。
- **Methods：** 输入与来源/单位 → 数据处理及约束 → 公式、参数、CV 和阈值 → 输出数量、判据与追踪路径，保证读者可复现。示例：75,884 六元配比＋1 四元参照＝75,885；窄窗口交集 30,271；五剖面记录 379,425；T5 不参与 T1–T4 的 Pareto 前沿。
- **Results and Discussion：** 一项真实图示/实验观察 → 主要分布和变化方向 → 关键数据定量对比 → 机制或统计学意义 → 下一必要证据。讨论不能回到“我们采用了某种方法”的流水账。
- **Conclusions：** 按正文已被量化支撑的研究发现收束，不引入新文献、新实验和未观察到的机制。

## 3. 图和表：逐级解读，不做数据报表

**图件分析五个层次（灵活使用，不能机械每段写五句）：**

1. 图示对象和图板：x/y/单位、分组、颜色、阈值、实际图源；大量图形编码解释放图注。
2. 浅层观察：先描述形态——宽分布、高值尾部、交叠与错位、空间梯度、相标签频次差异、胞状/柱状形貌、断口起伏。
3. 关键数字：选能说明这个差异的 1–3 组关键数值，报告分母、百分比/差值、测试条件和独立性；数字应服务问题，不把源表逐项抄一遍。
4. 深层讨论：为何这一区别对应不同性能任务或合金机制？引用直接匹配的材料研究作为独立解释；区分实际证据与文献假设。
5. 段间推进：这一图支持到什么程度，为什么下一节需要 OOF、EDS、XRD、拉伸或断口等另一类证据？

**Figure 4 的正确论证路线：**
- **4a 成分覆盖：** Fe–Co–Ni–Cr 主元素范围与 Al、Ti、Al+Ti、Al/Ti、Ni/(Al+Ti) 派生参数；比较任务轨迹的交叠和中心/分位差异，说明统一成分描述下不同实测任务所占据的成分区域不相同，因而分任务使用原始标签。**具体图源问题：已归档的 FIG4A_MEMBERSHIP_AUDIT.csv 表明，旧绘图脚本在各任务之间先作全局成分去重，导致 EL-good 的有效绘制轨迹数为 0（原始任务仍有 204 种不同成分），YS-high、UTS-high 和 phase-risk 也存在不同程度的任务归属损失。HV regression 与 HV-high 采用相同原始数据，按五类任务轨迹组织图例，但旧图实际上只有四类绘有有效轨迹。修复图源前，正文只对已绘制的曲线作描述；各任务真实覆盖信息必须由 data/releases 下六个源表单独核对。**
- **4b 性能分布：** 先说宽分布/高值尾部，再给 HV 94.7–1183.0、530 条中159条达到 586 HV（30.0%）；YS/UTS 以 1170/1344 MPa 为阈值，高值正例约30%；EL 27.5% 阈值位于分布中部，区别于高值尾部类别。推导任务角色：连续硬度反映响应变化，强化类别关注尾部，延性类别反映不同塑性水平。禁止无实算支撑的“阈值附近样本密度充分”。
- **4c 相标签：** 固溶体相关标签常见，部分有序/金属间标签稀少；SS 4090，B2 448，Laves 207，L1₂ 176，Sigma 64；内部 chord 连接为同条记录内共现，而非体积分数。由此说明为何保留多标签，但稀有相能否可靠分类需要到 4.2 检验逐标签评价指标。
- **显微与断口：** OM/SEM 先低倍整体→高倍局部→区域/熔池边界→EDS 有无偏析→XRD 的可分辨相→与硬度/拉伸关联。不可生成式重绘科学 SEM、改标尺或假设不确定的放大对应。观察到 dimples 才可判韧窝主导，XRD FWHM 扩大本身不能直接证明纳米相。
- **多任务/性能图：** 训练/OOF/独立测试严格分开；回归性能与分类概率、分类频率、PR-AUC、阈值混淆矩阵分别呈现；预测排序与测量排序对照时，不把 T1/T3 当硬度/伸长率绝对预测值。

**图表 LaTeX 规则：** 使用活动 \input、\label、\ref 和适合双栏的 figure*/table*；图注和表题为英文；图像图标与字号实测清晰，不画装饰性图；表格原生 tabular/booktabs。先写图的实际科学结果，随后确认浮动图位置是否让读者能连续阅读。只通过实际 PDF 页渲染验证，不能凭 TeX 源中位置或旧页码判断。未获授权不重绘正式图源。

### 3.3 新增：学习 Liu 等（2025）Fig. 7 的分析深度（而非照搬阈值）

对参考文献 Liu et al., Materials Chemistry and Physics 332 (2025) 130282, DOI 10.1016/j.matchemphys.2024.130282，已经核对原 PDF 第 5–7 页与第 6 页的 Fig. 7。此图以十项输入参数和五种**互斥的相类别**展示 513 条激光熔覆 HEA 数据，并不与本项目 Fig4a 的**六个任务/五组数据轨迹**同义。分析深度由浅入深为：

1. **辨认分组变量与科学问题**：颜色是相类别，问题是哪些描述符有分辨不同相结构的能力；本项目图4a颜色是数据任务，问题是各任务在成分空间的支持范围是否一致。
2. **先找主差异再选坐标**：参考论文从十个轴中优先抓 δ、VEC、Λ 和稀释率，比较单相/共存相的分布区域；不是依次抄出十个坐标的单位和范围。
3. **定量可查特征**：原文描述近乎全部固溶体落在 δ<10、VEC>=8.0 更偏 FCC、低于6.8更多 BCC、6.87<=VEC<8.0 出现混合相，Λ>1 时具有固溶体倾向，稀释率>50%时部分样本呈固溶体/金属间相混合。这些为该论文数据描述/解释，**不得当作 HEA_v7 图4a 的实测阈值或相预测结果**。
4. **文献解释特征为何有用**：作者用 [43–45] 解释原子尺寸/熵焓竞争，[45] 承接稀释率，[46] 比较 VEC/FCC-BCC 相选择规律；解释必须附真实材料学来源，而图形本身的样本计数不应拿外部论文代替证明。
5. **推进到下一张图形成独立证据**：该文 Fig. 8 用 SHAP 验证模型实际利用的特征，Fig. 9 按单相/双相对 VEC/δ 做分布与比例量化。不能把 Fig7 的分布、Fig8 的 SHAP、Fig9 的类别比例相互冒名；本项目 Fig4 的下一证据应是4.2的任务独立 OOF 和低频标签性能，而不在4.1凭图宣称精度。

**对应本节 4.1 的主链**：任务标签未完整共现→图4a揭示各任务成分支持不等价（绘图数据瑕疵仍单独处理）→图4b显示高值分类与连续/延性响应标签的不同角色→图4c显示相标签共现与长尾不平衡→把需要检查的问题明确交给4.2 OOF/逐标签指标。应选关键定量对比及其统计/物理意义，不把 Results 写成依次描述 x 轴、图例、阈值、相名称的“读图说明”。

**引文位置的判断**：Rickman 2018 npj Computational Materials DOI 10.1038/s41524-017-0061-8 可用于方法章节的平行坐标多维显示依据；Zeng et al. 2021 Materials & Design DOI 10.1016/j.matdes.2021.109532 可支持后续相选择/描述符分析；Guo et al. 2011 J Applied Physics DOI 10.1063/1.3587228 是 VEC 相规律历史机理文献；Juan et al. 2020 Acta Metall Sin Engl Lett DOI 10.1007/s40195-020-01040-0 可作为激光熔覆相选择进一步检索线索。外部引用均应二次核对全文和官方 IF 门槛；在 4.1 没有新增独立论点时不为图形方法机械加引文。

## 4. 文献池建设、引用选择与去重

### 4.1 从论点出发检索

**每个待引句**先生成 claim_id、exact_sentence、section、所需材料体系、工艺状态、方法、性能/相/形貌指标、已用 reference key、需要证据的强度。先看现行全文 BibTeX、前三章已使用的 DOI 列表、PR14（37篇）和 PR16（新增16篇）文献池，再利用作者上传论文作种子进行参考文献逆向查找及正向引用扩展；记录 seed DOI、被引 DOI、检索日期和引文边。连续无新增真正相关证据则停止。

### 4.2 分级核验

- L0 检索候选：只有题名、别人的参考文献或 DOI 字串，**不可引用**。
- L1 身份确证：Crossref/出版社核对 DOI、作者、完整题名、刊年、卷页/文章号。
- L2 摘要确证：原始出版社摘要直接支持一般定性概括。
- L3 全文证据：阅读指定原论文 Methods/Results/Discussion，记录 PDF 页/图表/条件，确认具体论据。
- L4 定量核验：原始图表/补充信息支持明确数值、单位、误差和测试口径。

所有条目还须记录材料合金、cast/laser cladding/L-DED/LPBF、as-built/aged/annealed、基板、测量还是预测、相标签的定义。不能从 LPBF 铸态论文推出本项目熔覆层的相结构、不能把期刊综述写成单组实验的直接证明。

项目优先选官方 **2025 JIF≥6** 的高相关研究（MSEA、Acta、npj、Nature 等），原始研究优于综述；特殊综述用于宽背景而非机理证明。JIF 不可核就明确 PENDING，不编造，关注**具体论文能否支撑具体句子**，不是单看 IF。

### 4.3 去重和 BibTeX

按规范化 DOI + 标题 + 正式版/preprint 家族去重；进一步检查同一“论点—证据”是否已在前三章使用，避免在 Results 将 Introduction 的泛泛背景换词重复。真实同一论文在不同论点处可复引，不能为了避免编号“回跳”而错换材料研究。单篇文献最自然写法：**作者等＋具体合金/制备或测试＋实测发现与性能（若有）**；多篇研究共同支撑具体结论可先下结论再文献组。

只在作者同意且身份已核对后向活动 references.bib 添加或修改条目；已存在 DOI 复用原始 citation key，不可多条。编号由 elsarticle-num 正式编译按首次出现生成，同一 \cite 组数字升序，不手工写文献序号、改 .bbl 或机械重排整份 .bib。

本轮文献记录建议至少产出 SEARCH_LOG.csv、SOURCE_SEEDS.csv、REFERENCE_GRAPH.csv、VERIFIED_LIBRARY.csv、CLAIM_TO_SOURCE.csv、JIF_GATE.csv、PENDING_VERIFICATION.csv、BIB_PROPOSALS_UNAPPLIED.bib、SOURCE_TRACE_MAP.csv。没有全文的来源不能标为 L3；不能上传受版权限制的 PDF 原文到公开仓库。

## 5. 中文表达：自然、克制、具体，保留作者批准原文

以作者已确认的 HEA_v7 Introduction、3.4、3.5 和 4.1 为主要语言标尺，借鉴 Nature、Acta Materialia、MSEA、npj 的**论证结构**，不模仿英文句式或机械翻译。

- 先回答科学问题再写过渡；每句最好具有真实对象、比较、数据、机制或具体决策作用。避免“为研究提供坚实基础”“具有重要意义”“充分证明模型优异”等无数据的空话。
- 先观察后分析，不能一开始把 n、阈值、标签和四分位全部平铺。数字选最能解释图的部分，读者其余信息可从图表/图注读取。
- 长短句自然搭配，允许必要的多重限定，不为了简洁删失材料成分、测试状态、数值口径；不要密集“这表明/由此可见/进一步说明”“首先/其次/此外/最后”或整齐排比。
- 避免连续“不是……而是……”和大量防御性否定句。必要边界优先写正面来源：“相风险模型给出的……”“XRD 可分辨的……”“在实际 EDS 中观察到的……”。
- 中文尽量用“成分轨迹、平行坐标、任务数据、相共存、适用域”等；保留元素符号、HV0.2、T1–T5、Pareto、SHAP、公式变量、必要标准缩写。
- 引用承载论点，不在每句末尾加引文；用全篇论文及引用矩阵检查同一依据和论点是否重复。
- 已批准的段落默认 **最小改动**。提出修改需报告原句、修改句、与证据/论证相关的实际改进。只有能说明为何更好才改，不为“消除 AI 味”盲目全部重写。

**可检查的润色打分表（编辑辅助，不是期刊硬门槛）**：每段逐项记 YES/NO：①有明确段落任务；②具图/源数据/准确文献锚点；③先趋势后必要数值；④推断不超出证据；⑤结尾自然承接下一段；⑥没有重复上一章相同论点；⑦句式自然无密集口号；⑧未更改已锁定事实和标签。任一 NO 需定位原句和原因，不能给一个虚构“AI味百分比”。

## 6. ChatGPT/作者与 Codex 的两阶段工作流

### 强制分步执行 / 作者审批闸门（2026-11-02 新增）

**论文润色优化与 Codex 正式回填是两个相互独立、不得自动连做的任务。作者先审阅并反复修改中文润色全文；作者明确表示“4.1文字定稿/润色通过，并授权回填”后，才进入下一阶段。**

- **本阶段只允许**：查验当前原文与 source/audit，阅读 writing/figure Skills 和种子论文，分析图表科学逻辑，核实参考文献，提交完整中文候选正文、最小修改对照、论据/图件疑点、阶段性 README 或写作审查资料（单独 Draft PR/草稿目录）。这些准备工作**不视为授权回填**。
- **本阶段禁止**：修改活动 manuscript/latex/sections/*.tex 或正式 BibTeX/图件，生成或宣称新的正式 PDF，要求 Codex 将候选稿回填正式正文，推送正式 PDF，或提前生成一份可直接执行的 Codex 回填指令。对写作审阅稿的 GitHub 上传只属于草稿归档。
- **审批条件**：作者明确确认“本节润色最终通过”，并另行提出“请给 Codex 回填指令”或同等明确指示。单独的“继续润色”“更新 README”“再核查图表”均**不构成回填授权**；Codex 不得由完成润色自动推断有执行许可。
- **授权后新任务**：先核对作者批准稿的版本、完整正文、citation keys、图表与科学待核项，再单独生成针对已批准文本的 Codex 执行指令。随后才可按本 README 正式比对本地最新稿、修改源码、编译、逐页检查 PDF、上传 Draft PR。作者未授权科学图修复时仍不得修改图源。
- **状态锁**：WRITING_IN_REVIEW → AUTHOR_TEXT_APPROVED → CODEX_HANDOFF_INSTRUCTED → SOURCE_INTEGRATED → PDF_COMPILED_AND_REVIEWED。必须依次推进，不能跳步；中途发现新证据导致正文实质改变，退回 WRITING_IN_REVIEW 再请作者审核。

### 阶段 A：科学论证、润色和作者确认

1. ChatGPT 读取前述 Skills、全文和各图真实数据，写 section paragraph map 与 claim-evidence map。
2. 检索并独立审核引用；明确材料/工艺/状态/具体发现，定位到 L2–L4。
3. 在**中文**完成可复制的全节候选正文，保留原文 \cite、\ref、单位、数值与已批准内容；同时提供最小 diff、引文决策和未闭合证据。
4. 在作者明确批准前，候选写入 manuscript/latex/drafts/ 或 workflow_audits，状态 DRAFT_READY；不直接覆盖活动 manuscript/latex/sections/*.tex。

### 阶段 B：获得作者单独授权后，才制作 Codex 指令并集成、编译和上传

1. 读 AGENTS、最新 handoff、全部相关 writing/citation/figure/LaTeX Skills 和已经锁定的作者正文；先检查**本地最新正式稿** Git status、branch、commit、源文件和 PDF，创建恢复备份及 SHA-256 保护表。
2. 逐篇审查新引文身份、JIF 与准确论点，与现有 refs.bib 和前三章 DOI 去重；复用已有键，任何有疑问的文献入 PENDING 而非自动替换。
3. 以用户本地正式 manuscript（Windows 可能为 C:\Users\user\Desktop\科研小论文\hea_v7\manuscript）为真实输入，比较远端 PR 与本地最新版本，只应用明确批准的 subsection 最小修改。若已经应用，记录 ALREADY_APPLIED；绝不以旧文件覆盖新稿。记录 AUTHOR_BASELINE_DIFF.patch。
4. 保留 figure/table wrapper、图像源、标签、引用命令、模型和原始实验数据。新增文字不能造成表格编号失配，涉及图表移动时需要检查阅读顺序与作者批准范围。
5. **真实串行编译**：xelatex main_elsevier.tex → bibtex main_elsevier → xelatex → xelatex（或已实证等价的 latexmk 强制构建）。记录实际运行命令、退出码、.log/.aux/.bbl/.blg、PDF sha256/页数/修改时间。
6. 渲染检查**全部 PDF 页**：4.1/改动页与相关 Figures、Tables、参考文献真实编号和组内升序、两栏浮动、图片裁切、图题相邻性、空白、字符缺失。不能把 CI green 等同于 PDF 内容或引文证据正确。
7. 检查 0 fatal、0 undefined cite/ref、0 duplicate label、0 BibTeX 重复 DOI/key；对 overfull/underfull 记录前后变化，不把老 warning 伪报新增或全部消失。图件的科学错误须另立任务，不能因编译通过就标记已解决。
8. 生成运行目录 manuscript/workflow_audits/<section>_final_integration_<date>/，含 README、SOURCE_TRACE_MAP.csv、CLAIM_TO_SOURCE.csv、CITATION_OLD_NEW_CROSSWALK.csv、BUILD_QA.md、PDF_PAGE_QA.md、PROTECTED_HASHES.csv、待核项目和日志；将确实从该次构建生成的 PDF 按既有 Git LFS 规则上传 GitHub。
9. 自动 push 新分支并创建 **Draft PR（不自动合并）**，最终报告实际 commit、PR、PDF 下载链接、参考文献编号与总数、页数、图表位置、warnings、保护核验结果。CI 尚未执行完毕不声称 SUCCESS。

**状态术语**：DRAFT_READY=文字待审（禁止回填）；SOURCE_INTEGRATED=已回填；PDF_COMPILED_AND_REVIEWED=已实编且逐页核查；CITATION_SCIENCE_PENDING=存在具体文献/科学待核；MERGE_APPROVED=作者明确批准合并。不可将一个状态冒充另一个。

## 7. 4.1 的五段写作范例与当前科学关口

| 段落 | 科学功能 | 图片/论据 |
|---|---|---|
| P1 | 文献异质性和标签缺失 → 分任务数据组织的原因 | 文献数据库原始研究与本项目任务结构 |
| P2 | 共同成分描述符下任务覆盖宽度、交叠和错位 | Fig4a：元素+Al/Ti 派生坐标；Fig4a 归属去重问题仍单独核实 |
| P3 | 高硬度/高强度尾部与较居中的延性阈值，对应不同筛选角色 | Fig4b：HV 530、159/530、94.7–1183 HV；YS/UTS 约30%正类；EL 27.5%中位阈值 |
| P4 | 相标签共存及长尾类别 → 保留多标签风险信息、低频相需逐类核验 | Fig4c：SS=4090、B2=448、Laves=207、L1₂=176、Sigma=64 |
| P5 | 由数据输入支持过渡到 4.2 模型质量检验 | 不在 4.1 提前声称性能优越或预测稳定 |

目前**作者审阅中的候选 4.1**位于 manuscript/latex/drafts/s41_style_review_20261102/SECTION_4_1_POLISHED_CANDIDATE.tex；该文件不是活动正式稿，配有 AUTHOR_MINIMAL_DIFF_AND_EVIDENCE.md。Figure4a 旧 task-membership 绘图问题不属于润色任务的已修复事项。

## 8. 官方写作资源

- Nature Formatting guide：https://www.nature.com/nature/for-authors/formatting-guide （强调可读性、背景—动机—主要结论和清晰图件；不是要求模仿固定句式）。
- Elsevier Guide for Authors：https://www.elsevier.com/subject/next/guide-for-authors （方法可重复，Results 清楚，Discussion 解释结果而不单纯重复）。
- Elsevier manuscript structure：https://www.elsevier.com/en-au/connect/the-condensed-read-how-to-structure-a-science-paper （图表与证据先行）。
- 实际投稿目标与最新期刊指南需在终稿阶段重新确认；项目目前以 Elsevier elsarticle 双栏和 MSEA 相关材料论文的论证方式为参考，不强行套用 Nature 的篇幅规则。

**最终准则：科学论点的具体性、真实证据与作者既定写作声音高于任何自动化风格评分。**
