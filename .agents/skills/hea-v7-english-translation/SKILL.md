---
name: hea-v7-english-translation
description: Translate the author-approved Chinese HEA_v7 Fe-Co-Ni-Cr-Al-Ti laser-cladding manuscript into precise materials-science English, using published terminology, section-aware writing, a unified glossary, and evidence-preserving LaTeX review. Use for titles, abstracts, Introduction, screening framework, Methods, Results and Discussion, Conclusions, figure captions, tables and SI. Do not use to rewrite scientific claims or modify experimental or model data.
---

# HEA_v7 英文翻译与学术表达 Skill v1.0

状态：READY FOR AUTHOR REVIEW（可用于审阅与试译；术语正式冻结须作者确认）。参考快照：2026-12-15 `codex/condensed-r01-r09-400dpi-20261215`；不能据此认定其为最终批准稿。制定日期 2026-12-16。目标语言为材料学期刊自然、明确、克制的英文；默认采用美式拼写，目标期刊另有要求时统一调整。

## 1. 启动条件与读取顺序

1. 识别作者授权的中文源文件、分支及精确 commit；锁定 SHA，读取实际主文件、全部活动 section、图表与 SI wrapper、bib、符号宏和当前治理规则。历史交接文件只作索引。若主稿仍处于七 VC、L1₂ 假设或实验占位阶段，停止将其视为当前正文；保留历史计算记录。
2. 读取 `references/terminology.csv`（唯一主词表；A=逐篇语料词组证据，B=外部已核证据，C=项目专有定义，D=规范性编辑选择/待核术语）；读取 `references/section-guide.md` 对应章节；有争议才查看 `references/corpus-report.md` 和 `phrase_page_index.csv`。同一概念一套英文，区别概念不得合并。词表未收录时先查相关引用原文、权威标准或正式技术文档，再向词表提交一项建议；不得靠生成相似抽象名词填补空白。
3. 核对本段所承担的论证任务、研究对象、引用对象、结果、比较分母、证据级别、图表索引。建立段落 ID 与原文—译文对应关系；中文句子可拆分或合并，但不遗漏任何科学限定或改变因果关系。
4. 仅按作者给定范围翻译。已有批准英文标题、图中文字或符号若与词表建议不一致，列出差异，待作者授权后协调，不静默修改。已批准文本以最小必要修改为准。

## 2. 语言原则

- 首选领域文献惯用实词与动词：model, predict, estimate, compare, select, measure, observe, indicate, suggest, increase, decrease, retain, form, hinder, sustain。使用准确的搭配，如 predict hardness、select candidate compositions、impede dislocation motion、sustain work hardening。避免把动词变成层叠抽象名词，如 realization of the construction of an evidence-integrated framework。
- 每句明确谁做什么、哪个变量变化、与谁相比、证据在哪里。句首接续已知对象，句末引入新信息，下一句再承接。允许长短句混合；20–30 词只是编辑参考，超过 35 词检查主从句和歧义，不能机械截断条件或枚举。避免连续同长度句、段段三项并列、连续空洞总结。
- 已完成的研究、实验、计算、具体文献发现通常用过去时；公认物理规律、方程定义、图表展示和当前解释用现在时。用 we 说明作者的主动选择；用被动语态表达操作对象（samples were polished），不为避免 we 写繁琐无人称句。图作主语（Fig. 9(c) shows...）时为现在时；测试结果（Alloy A exhibited...）为过去时。不要强制统一整个章节为单一时态。
- 减少名词串、悬空代词、空泛连接和重复背景。优先具体主语；保留必要的 however, whereas, therefore, because, consistent with。真实的对照保留，删除没有真实对立观点的 not X but Y。不得以人为增加错误、口语、随机同义词、故意改变标点或 AI 检测分数为目标。
- 禁止无依据强化：groundbreaking, transformative, unprecedented, revolutionary, superior, remarkable, robust, significant 等必须有对应科学依据。significant 若指统计显著，必须有相应统计检验；否则直接给差值、倍数或 clearly/higher 等具体事实。词频不是文体合格率，不能硬性规定禁词次数。
- 不复制文献长句或独特论述。只学习常规术语、搭配和段落功能；引用机制或数据时仍需要原有真实文献支持。语料中的已发表冗长写法不等于值得模仿。

## 3. 全文术语规则（必须联动图表）

- 统一四组合金 `alloy A`, `alloy B`, `alloy C`, `alloy D`；合称 `alloys A–D`。名义成分用 nominal composition；实际局部 EDS 定量用 local composition measured by EDS。实验体 `laser-clad deposit`（多道多层沉积体）；讲应用意义或原始文献确实是涂层时用 coating。substrate = 基板；matrix = 基体；两者不可互换。
- 六任务标识固定：HV regression, HV-high, YS-high, UTS-high, EL-good, phase-risk。前者回归连续硬度，HV-high/YS-high/UTS-high/EL-good 是阈值分类，phase-risk 为九标签多标签分类。模型输出分数不是实测性质；EL-good 概率不是延伸率预测值；B2/Laves/σ 标签不是相体积分数。
- 推荐五个唯一指标名：hardness score (T1), strength-threshold score (T2), ductility score (T3), phase-compatibility score (T4), applicability-domain score (T5)。属于本研究定义，首现用一句明确解释（不是行业公认指标）。T1 结合连续硬度和高硬度分类；T2 结合 YS/UTS 阈值响应；T3 基于 EL-good；T4 按正文规定的 B2/Laves/σ 风险构建；T5 衡量训练域支持。只有 T1–T4 参与 Pareto 非支配排序；T5 用于候选审查及实际定义的参考偏好评分，绝不写为第五 Pareto objective。既有图中 evidence/safety/benefit 标签如要更新，须提交对应关系而非自行改图。
- `reference profile` 是本文自定义权重组合，首次写明 a reference profile specifies the relative weights assigned to the screening scores。`consensus score` 仅为定义好的排名稳定性统计量；不要称为 uncertainty quantification 或 consensus of experiments。
- strength–ductility synergy 对应“强塑性协同”；strength–ductility balance 对应“强塑性平衡/匹配”；strength–ductility trade-off 对应真实取舍；toughness 对应独立定义的韧性指标。不可用 strength–toughness synergy 替换以拉伸延伸率为指标的研究。
- 0.2% proof strength (Rp0.2) 与 yield strength 的定义衔接；首次交代 yield strength was taken as the 0.2% proof strength；工程峰值为 ultimate tensile strength (UTS)，总延伸率为 total elongation (EL)，须依据正式测试定义确认是断裂工程应变，不可换成 uniform elongation。图中 HV0.2、MPa、at.%、wt.%、MJ/m³ 原单位与精度锁定。

## 4. 按章执行

完整规则与实际项目案例见 `references/section-guide.md`。禁止把 Nature 的 Methods 后置方式强行套用到现有 Elsevier 五章结构；也不因语言精简删除任何经作者确认的科学事实。

- Title/Abstract/Keywords：简洁标出对象、方法、核心结果；摘要顺序保持研究问题→六任务/指标→四组验证→主要定量结果→组织解释。最后才全篇复核摘要；目标期刊字数确认后再压缩。
- Introduction：从强度–延性关系、HEA 多组元特征、Al/Ti 相行为、激光熔覆、ML 研究缺口逐层引出本工作。单篇引用用作者 + 材料 + 方法 + 具体发现，必要时拆句；不编造空白或 first-ever 声明。
- §2 Multi-objective screening framework：解释为何需要分别建模、如何将六项响应形成五个指标、如何排序及选取 A–D。不要把流程图复述为项目日志。
- §3 Materials and Methods：以可复现性为首要目标。数据来源、标签、单位、特征、交叉验证/分组、模型、参数、公式、随机种子、候选范围、实验条件、仪器、样品位置和统计定义一项不漏。不添加未实施方法。表格符号与原始记录一致。
- §4.1–4.4：以图表证据为主线；报告数据覆盖、OOF 表现及指标差异、SHAP 对模型输出的贡献、Pareto 排序和适用域。解释不应超出任务/模型输出尺度。
- §4.5：保持 Fig.9 总体性能比较及 D→B→C→A 的已定机制顺序。逐段连接 nominal/local composition → observed solidification morphology/EDS → plausible slip/deformation response → tensile/fractography → screening score 对照。观察与推断在动词上区分。相同工艺设定不等于局部热历史相同。不得因译文提升而引入 TEM、EBSD、共格析出、真实相比例、位错密度测量等不存在的证据。
- §5 Conclusions：逐条收束已报告的模型、筛选、性能和组织结果；无新数据、新机制、新引用；保持既定数字及排序差异。
- Captions/Tables/SI：单独对照图件实际面板，名称、顺序、统计单位、误差棒、图注定义与正文一致；不自动复用前期实验图的标注。

## 5. 事实与证据强度

| 证据对象 | 推荐表达 | 不得升级为 |
|---|---|---|
| 测量值/直接观察 | measured, showed, exhibited, was observed | 编造统计显著性 |
| XRD 主要峰 | predominantly FCC diffraction peaks / the main diffraction peaks were indexed to the FCC phase | single-phase FCC, phase fraction, confirmed precipitation |
| EDS 局部元素信号 | a stronger Ti signal; relatively Ti-enriched interdendritic regions | 绝对全局浓度、确定 B2/Laves、原子尺度有序 |
| SHAP | contributed to the model output; was associated with higher predicted scores | caused strengthening, experimentally proved a mechanism |
| 结合组织与力学的解释 | is consistent with; may contribute to; suggests; can provide a basis for（后接具体机制） | confirmed dislocation storage/pinning in this material if unmeasured |
| 文献中直接确认的机制 | author et al. observed/reported ... in their alloy | 本合金已直接确认同一机制 |

控制限定词密度：同一机制链中在真正跨越证据等级的位置加一个限定即可，不必每句 may/might/could；直接测量和明确比较用直陈句。

## 6. 论文规范与 LaTeX

- 保留 `\\cite{...}`, `\\ref{...}`, `\\eqref{...}`, `\\label{...}`, `\\input{...}`, `\\includegraphics`, 数学环境、表格列结构、宏、文件路径和数据。引用键的对应科学论断不能移动错位；文献列表不翻译题名。排版改动与语言改动分开。
- 首次出现给全称及简称（摘要与正文分别处理，图注按自包含需要定义）；仅使用反复出现的缩写。SHAP = SHapley Additive exPlanations；不要沿用某些文章的错误全称。PR-AUC、average precision 若源实现不同不得混用。符号大小写以源代码和已批准图件定义为准。
- 美式拼写：modeling, characterization, behavior, centered, normalized, optimization, analyzed；引用题名保持原样。段内用 Fig. 9(a)、Figs. 5 and 6、Table 2、Eq. (1)；句首 Figure 9(a) 或按目标刊规则。用 `Fe--Co--Ni--Cr--Al--Ti`、`strength--ductility`、`stress--strain`；英文连字符用于 multi-objective、laser-clad、as-deposited、out-of-fold、task-specific。数字与单位间留不换行空格（LaTeX `~`）；百分数按期刊和统一模板格式。保护图表中数值有效位、上下标与符号。
- SD 与 SE/CI 不混；10 个有效压痕是同一合金内测量点，不写 10 independent specimens；单次正式拉伸不虚构误差棒或重复数。图表数据不得因风格调整改动。
- 按投稿期刊官网要求检查摘要字数、关键词、Highlights、graphical abstract、data/code availability、CRediT、利益冲突、致谢、AI 辅助声明等。当前模板是 elsarticle，未锁定投稿期刊，不能将 Nature 的字数规则或某一本 Elsevier 期刊的硬性要求视为项目已确认规则。AI 辅助翻译应遵循最终期刊的透明披露政策；作者审定全部内容。

## 7. 交付、验收及保护

每段先输出完整英译；再给单独的精简核对表（原文位置、术语变化、实质疑问、对应证据），不在论文正文插入翻译说明。翻译前后的审计至少包括：数字与单位、样本标签、表格、图号、公式、引用键及其对应论点、否定/比较方向、统计术语、证据强度、术语一致性。不得在未授权的情况下修改 GitHub 主稿、模型、数据、图件或旧计算文件。Codex 只按作者批准的译文回填、编译、运行审计，并保留独立分支。

运行辅助扫描：`python scripts/lint_translation.py translated.tex [--source original.tex]`。脚本只给候选警告和结构差异，不替代科学审阅。硬性阻断：事实/数字/单位错误、引用错位、样品或指标错误、证据升级、标记丢失、未解决的术语歧义。语言建议由作者审阅。最终编译 PDF 检查公式、表格、参考文献和跨栏排版。

参考资料：`references/corpus-report.md`、`references/section-guide.md`、`references/terminology.csv`、`references/sources.md`。外部文献用于表达校准，不自动添加进论文参考文献。

## 8. Plain-language translation (author instruction, 2026-12-16)

Use plain, direct academic English, retaining field-specific terms. Simplify wording, not scientific content. Before editing a paragraph, identify its scientific claims, materials, evidence, conditions, comparative direction, quantitative results, evidence level and argumentative role; after editing, check that each item is retained. Do not collapse strength--ductility synergy, balance and trade-off into one concept, omit candidate roles, lose causal/comparative context, turn measured results into study objectives, or alter model versus experiment distinctions. Split or combine sentences for clarity only. No fixed word-reduction target. Use actual R09 Text V2 numbering (2.1 framework, 2.2--2.6 methods, 3.1--3.5 results/discussion, 4 conclusions); previous numbering is historical. Preserve reviewed versions; disclose and separately stage any fidelity corrections before exact-wording approval.

## 9. Approved English sentence style (2026-12-16)

Use simple, precise academic English without repeated wording, stacked nominal phrases or chains of and. Vary subjects naturally (method, data, figure, specimen, result); use we only where useful, not mechanically. For simple lists, omit the serial (Oxford) comma before the final and; retain it for complex lists where an item contains and or omission causes ambiguity. This does not remove grammatical commas between independent clauses. Avoid long intervening modifiers between subject and verb. Prefer natural clause structure over mechanical sentence shortening; scientific meaning, scope, numerical values, evidence boundaries and argumentative emphasis must remain intact. Preserve the author-approved wording of sections 2.1–2.3. Use US technical spelling where newly translated (modeling, characterization), without modifying approved text or existing figures automatically.

## 10. Concise figure and table captions (author-approved 2026-12-16)

Use the figure subject followed by panel identifiers and their contents; table captions state what the table contains. Prefer approximately 10–35 words for figure captions when practical, with longer captions for complex multipanel figures as needed. Do not repeat data trends, mechanism interpretation or methods already explained in the text. Retain essential reading information, including uncertainty/statistical definitions, sample identity, panel correspondence and non-obvious processing or normalization definitions. Where abbreviations or visual encodings are omitted from a short caption, ensure they remain defined in the figure legend, Methods or SI. Preserve data, formula definitions, image paths and panel order. The approved V2 registry is caption_approved_v2.json in the translation workspace; no automatic changes to image annotations or table cells. The author's instruction to complete SI without further review applies to this SI delivery only, not to unapproved main-text changes or integration.
