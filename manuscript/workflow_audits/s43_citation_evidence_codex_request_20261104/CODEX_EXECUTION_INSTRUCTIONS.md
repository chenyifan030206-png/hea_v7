# Codex 任务：4.3 全量引文真实性审查、三个 [] 补引与作者原文交付

**授权边界：只允许新增 citation research / 作者审阅文件，不允许改活动正文、BibTeX、论文图、PDF 或冻结计算。** 这是 WRITING_IN_REVIEW，不是 SOURCE_INTEGRATED。基线 PR #33 commit \`3051ca2b90e9b0af4f4b2577fd0b5de53419c66d\`。作者原文版本必须按本目录的 \`AUTHOR_LOCKED_SECTION_4_3_WITH_BRACKET_GAPS.md\` 执行（5062字符；恰有 **3 个字面 []**）；不可使用 PR #35 较旧/另写的润色候选替代。

## A. 先读取并执行本地科研 Skills 和写作 README

1. \`AGENTS.md\`、\`manuscript/AGENTS.md\`、\`manuscript/PROJECT_HANDOFF_LOG.md\`、\`manuscript/REPOSITORY_MANAGEMENT.md\`。
2. \`manuscript/WRITING_AND_CODEX_WORKFLOW_README.md\` (若仅在 \`docs/writing-workflow-s41-polish-20261102\` 则从该已知分支读取，而非假称主分支存在)，特别是§4 引文审核及 §6 两阶段作者闸门。
3. \`.agents/skills/hea-v7-literature-discovery/SKILL.md\`、\`.agents/skills/hea_citation_evidence_gate/SKILL.md\`、\`.agents/skills/hea_citation_auditor/SKILL.md\`、\`.agents/skills/hea_reference_metadata_reconciler/SKILL.md\`、\`.agents/skills/hea_claim_boundary_reviewer/SKILL.md\`；参考 \`manuscript/workflow_audits/s41_final_integration_20261028/handoff_package/local_skills/hea-v7-results-discussion-writing/SKILL.md\` 的措辞与图表讨论规则。真正打开它们及必要的 references，记录技能版本及路径；遇到不存在的文件标 NOT_FOUND。
4. 取正式 \`manuscript/latex/bib/references.bib\`、1–3章、4.1–4.2 的现有 cited DOI、文献池 PR #14/#16/#31 和审计文献组。相同 DOI 可在不同科学论点复用，但禁止重复单一论点的机械引文堆砌。项目仅 A–D 四组合金，现有 SHAP 冻结数据不能重算或改画。

## B. 任务 1：核实作者原文中 **每一个** citation key 对应的真实文献及科学适配性

- 从 **锁定源正文** 自动解析所有 \`\\cite{...}\`，逐个引用组展开，获得 key、具体句子、准确 claim、全文位置和前后语言的适用范围。**不能只检查三个 [] 或只核 DOI 身份**。
- 每条核验 DOI、作者、题名、出版年份、期刊、卷、页码/文章号、出版商正式页面、是否 preprint/正式版同一族、旧 BibTeX key 是否已经存在。metadata由DOI/出版社/Crossref交叉核对，绝不生成不存在的作者、卷期或DOI。
- 特别核实 \`Lee2022_MPEAPhaseInterpretability\` 的原文是否真的直接使用 SHAP（很可能是 breakdown + Ceteris Paribus；若如此，拆开“SHAP定义”和“多主元相分类可解释性先例”的支撑而不是误称它是SHAP文章）；\`Maresca2020_ScrewStrengtheningBCC\` 的实际BCC螺位错理论与正文简述是否匹配；\`Feng2021_DuctileB2\` 的应力集中/裂纹是否来自循环加载而非静态拉伸；\`Guo2025_CellDislocation\` 的LPBF材料/位错和组织证据；\`Ren2023_RapidSolidification\` 是否支持熔点离散度对延伸率的直接因果关系；\`Yue2025_TiSpinodalCladding\` 的材料、Ti区间及 B2/Laves 图证据；\`Liang2026_SizeStiffnessMisfit\` 的真实出版年份/DOI与尺寸-刚度协同或抵消；\`An2023_MultipleStrainHardening\` 强塑性机制和实验变形条件。
- 每个机制性 claim 优先取得实际全文段落、图/表、实验材料及工艺方法，至少 L3/FULLTEXT_CONFIRMED 方能把特定机制写得如此具体；涉及数字要 L4。只有 L2 ABSTRACT_CONFIRMED 时仅允许宽泛观点，并用审计标记而非伪称全文。标题/DOI仅L1不能支撑内容。
- 每个引用判断 KEEP / KEEP_WITH_PRECISE_SCOPE / REPLACE / SPLIT / PENDING，并给出**确切原句—论文真实发现—为什么适配或不适配**。对不匹配的句子给**最小必要**改动方案；禁止大面积重写作者已批准文字。

## C. 任务 2：填补三个且仅三个显式 []；禁止为填空而编造

读取 \`BRACKET_CLAIM_REGISTER.csv\`，标记 G01/G02/G03（每句精确文本和证据需求已提供）。按论点检索高质量原创实验或强化理论研究：
- **G01:** 多元固溶体尺寸/局域弹性差异导致位错-溶质相互作用能起伏。检索 \`random FCC solid solution solute misfit volume local modulus misfit dislocation energy landscape first principles\`。
- **G02:** 尺寸+弹性差异变化导致可增大的滑移阻力，但需要适用边界。检索 \`elastic stiffness size misfit coupled strengthening concentrated alloys edge dislocation critical stress atomistic\`。
- **G03:** 合金化导致第二相**形貌/尺度/空间分布**改变局部硬度或强塑表现的**真实实验**。检索 \`AlCoCrFeNiTi laser cladding B2 morphology size distribution SEM TEM HV tensile strength ductility\`、\`LDED HEA intercellular intermetallic phase hardness morphology\`。优先利用 PR14/16/31 文献网络做一跳 backward + forward DOI 搜索；原作者上传论文可按引用表追踪。
- 优先正式期刊 IF2025≥6（能核官方来源时才标正式通过）；MSEA、Acta Materialia、npj Computational Materials、Nature Communications 及高相关实验研究；论文真实性和**能支持当前句子**高于IF。至少选择最切题的 1–2 篇/空，避免同一研究反复支撑相同论点。若最好的证据恰已在原文同句附近（Varvenne/Yin等），允许**复用已有真实文献**但说明理由，不为追求新颖性强行替换。
- 要区分 general physical mechanism、different alloy analogy、same-family laser-cladding direct support。实验样件 A–D 没有TEM/HDI/B2/Laves的直接证明，不可从外部文献搬成作者实验结论。
- 若某处真实全文无法找到，则该处保留 \`[CITATION_PENDING:G0x]\` 并写精准英文检索式、需核图表与原因，不得虚构 citation key 或硬塞关联度低的文献。

## D. 任务 3：向 GitHub 上传供作者和 ChatGPT 审核的**完整正文 + 真实参考文献**

在新的隔离审阅分支 \`codex/s43-full-citation-validation-20261104\`，将全部新文件放置于 \`manuscript/workflow_audits/s43_citation_evidence_codex_result_20261104/\`（若当地日期有变化用实际日期，但README标明本任务来源）：
1. \`SECTION_4_3_FULL_AUTHOR_TEXT_WITH_VERIFIED_CITES.md\`：**完整、连贯、无省略** 4.3 作者中文原文，按 G01–G03 插入已核实 \`~\\cite{...}\`，其他引文只作最小必要修正。不得把三处直接删去以假装完成。
2. \`AUTHOR_ORIGINAL_TO_CITED_DIFF.patch\` + \`MINIMAL_EDIT_REASONS.md\`：逐句列所有变化，不擅改 SHAP 数字、图号、结论、章节架构；若必要的科学措辞调整，请独立标出供作者审阅，不能静默变更。
3. \`CLAIM_BY_CLAIM_CITATION_VERDICT.csv\`：逐个引文标示 source DOI/出版社URL、材料/加工条件、实验方法、图表或段落位置、L0–L4、适配判决、可支持/不能支持的具体文字、与1–4.2是否同一 DOI/同一 claim。
4. \`G01_G03_BRACKET_CLOSURE.csv\`：三个[]各自所选 DOI、引用 key、全文证据位置、仍缺证据点；全部3项要有具体状态：CONFIRMED_L3/L4 或 PENDING，绝不含糊。
5. \`VERIFIED_REFERENCE_LIBRARY.md\`：**真实完整参考文献列表**（作者、年份、文章标题、期刊、卷期、页码/文章号、DOI、出版商链接、JIF官方年份/来源或PENDING），与正文提及的每一个 citation key 一一对应。
6. \`BIBTEX_PROPOSALS_UNAPPLIED.bib\`：校验过的新条目，只提出草案、不碰 \`manuscript/latex/bib/references.bib\`，已存在的 DOI 复用仓库 key，消除重复 DOI。
7. \`DOI_DUPLICATION_AND_PRE43_ARGUMENT_MAP.csv\`、\`SEARCH_LOG.csv\`、\`FULLTEXT_FIGURE_EVIDENCE_INDEX.csv\`、\`PENDING_VERIFICATION.md\`、\`README.md\`（计数、实际证据等级、引用删改、保护文件核验）。
8. 可选 \`CITATION_FIT_COUNTEREXAMPLES.md\`：收集明显不能支持正文论点的引用及精确替代方案，避免未审过的文献混入主稿。

不可上传版权受限全文PDF；可登记 DOI、图号、简短关键事实与合法链接，不复制大量原文。新文件支持公开回溯，但正式投稿引文编号由最终 LaTeX/BibTeX编译时生成。

## E. 验收/停止条件

- 对原文所有 \`\\cite{...}\` 的 **每个引用键**均输出真实性判定及 claim-level 证据；不是只统计找到了多少 DOI。
- G01/G02/G03分别有足够证据或明确PENDING，保留作者全稿每一段。记录最终未填 [] 总数。
- 原文的作者版本校验哈希和完整diff可追溯；作者已批文字最小修改；不能用PR35别的候选稿替代。
- 先运行 git status/BASE_SHA和保护哈希核对；不得更改活动 \`sections/*.tex\`、\`references.bib\`、图、冻结模型、PDF、exp 原始资料、4.1/4.2。
- Codex可以push**独立研究分支**并创建**未合并Draft PR**，向作者交付 PR URL、commit、各引用审核状态、3空是否闭合、剩余科学问题。这里停止。**不允许正式回填、PDF编译或自动合并。**
