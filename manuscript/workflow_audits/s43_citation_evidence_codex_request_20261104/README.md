# 第 4.3 节引用逐条核验／三处缺引补齐 — Codex 任务入口

**状态：CODEX_RESEARCH_REQUESTED / AUTHOR_TEXT_NOT_APPROVED_FOR_WRITEBACK。** 本目录只有作者原文、问题清单和执行指令，**尚不是 Codex 完成的引文结果**。

## 依据与原稿

- 来源：作者最近一条完整中文 4.3 原文（2026-11-04），含 **3 处 []**；已逐字存档：\`AUTHOR_LOCKED_SECTION_4_3_WITH_BRACKET_GAPS.md\`。当前文件共 5062 字符，11 个自然段，不以 PR #35 旧润色稿覆盖。
- 当前源基线：PR #33 commit \`3051ca2b90e9b0af4f4b2577fd0b5de53419c66d\`；采用该版正式 \`references.bib\` 做 keys 基线。
- 自动解析原文：**15 个唯一 citation key、29 次 key 引用、3 个需要补引用的[]**；其中 5 个 key 已存在于该基线的 \`references.bib\`，10 个不在基线中。**“不在 bib”仅说明尚未登记，不代表文献不存在。** 具体看 \`CITATION_KEYS_SOURCE_INVENTORY.csv\`。
- 三处空缺：\`BRACKET_CLAIM_REGISTER.csv\` 中 G01（随机固溶体局域能量起伏）、G02（尺寸+弹性失配与位错阻力）、G03（第二相形貌/分布与硬度/塑性的实测关系）。
- Codex 完整任务：\`CODEX_EXECUTION_INSTRUCTIONS.md\`，含必须读取的 Skills、逐句证据门槛、文献元数据、DOI跨章去重、图表来源与正式稿保护要求。

## 期望 Codex 后续交付

在新的隔离 **Draft PR** 中，提交完整标注引文的4.3作者中文稿（只微调证据不匹配句）、每个旧引用键的真实性与适配表、G01–G03填补结果、正式真实的全文引用列表、未应用BibTeX草案、查询记录与待核证据。这一步只交付**审阅候选**，作者确认后再单独执行正式 LaTeX 回填及 PDF 编译。

## 执行方法

让 Codex 在本地工作区读取：
\`manuscript/workflow_audits/s43_citation_evidence_codex_request_20261104/CODEX_EXECUTION_INSTRUCTIONS.md\`

并使用此目录中的锁定正文和三个缺引声明。Codex 需要实际查原始全文和实验图表证据，不能只提供搜索计划、孤立DOI列表，不能拿论文标题或AI摘要冒充审稿可用证据。

## 保护线

不修改任何正式章节、\`manuscript/latex/bib/references.bib\`、Figure 7 图件或图注、PDF、冻结SHAP/排名、A–D实验原件；不训模型、不编译正式稿、不合并PR。现阶段 **DRAFT_READY**，等待作者审核Codex完成的全文和真实引用。
