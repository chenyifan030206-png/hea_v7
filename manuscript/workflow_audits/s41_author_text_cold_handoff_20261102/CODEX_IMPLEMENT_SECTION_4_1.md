# CODEX — §4.1 作者定稿正文安全回填、引文复核、PDF 真实编译与 GitHub 提交

日期 2026-11-02。现阶段作者已明确要求进入 Codex 回填流程。本次授权仅覆盖已审批的 §4.1、必需的新增 BibTeX、编译 PDF 和审计；保留 A–D 唯一实验主线，禁止重写 4.2–4.7 和改变任何科学数据。**请执行，不要只返回计划。**

## 1. 首先读取，并以最新本地正式稿为权威

按次序实际阅读：AGENTS.md；最新 manuscript/PROJECT_HANDOFF_LOG.md；manuscript/WRITING_AND_CODEX_WORKFLOW_README.md（如当前分支不存在，请从 docs/writing-workflow-s41-polish-20261102 只读查阅）；.agents/skills/hea_manuscript_writer/SKILL.md、hea_citation_evidence_gate/SKILL.md、hea_citation_auditor/SKILL.md、hea_latex_qa/SKILL.md；local_skills/hea-v7-figure-style/SKILL.md 及引用的 reference 文件；manuscript/workflow_audits/s41_final_integration_20261028/handoff_package/local_skills/hea-v7-results-discussion-writing/SKILL.md 及其 Chinese rhetoric、section4 claim/evidence 文件。实读作者批准的 manuscript/latex/sections/01_introduction.tex、03_materials_methods.tex、04_results_discussion.tex、05_conclusions.tex 和实际主 LaTeX 文件、refs.bib、Figure4 wrapper、原有 PDF。

作者本轮上传的五段全文已存本目录 AUTHOR_4_1_AS_SUBMITTED.md，它是**唯一新的文字定稿基准**。本目录 SECTION_4_1_TEX_PREPARED.tex 仅做必要的 TeX 技术规范化，待 Codex 与本地正式文件精确对照后应用，禁止把 PR22 旧版草稿当成作者现行定稿。历史 AGENTS.md 对七组 VC、共格纳米析出的设想不优于作者最新 A–D 实验事实和现行 Results/Discussion Skill。

作者本地正式文件根：C:\Users\user\Desktop\科研小论文\hea_v7\manuscript。先执行 git status --short、git branch --show-current、git rev-parse HEAD、remote 和 LFS 检查，核对真实文件更新日期及用户未提交更改。任务 GitHub 基准：PR #23 codex/fig4a-release-sources-20261102、commit 450059eae8faf8579eb9b65fdcc84c1871b589ed（含六份冻结 CSV）；其未合并，不等于最新本地正式文本。必须确认最新本地正式源后再选择安全的隔离工作树/分支，不得用旧分支整文件覆盖。

新建本地可恢复备份（不可入库）和保护 SHA256 清单，覆盖活动 04_results_discussion.tex、references.bib、main_elsevier.tex、现有 main_elsevier.pdf、Fig4 wrapper/fig4.png、相关依赖。禁止 reset --hard、clean -fd、force push、隐式丢弃 stash、自动合并 PR，或重新训练/重绘科学图。

## 2. 只回填 §4.1 的批准全文

从当前活动 04_results_discussion.tex 提取 subsec:data_task_role 边界至下一个 subsection，保留一次现有 figure4 input 和 label。仅替换本节五段正文，不修改其它章节任何字节。对照本目录 AUTHOR_4_1_AS_SUBMITTED.md 和 SECTION_4_1_TEX_PREPARED.tex，确认如下规范化变动：

- 用户复制文本中的 图\~\ref{fig}、图a/b/c -> 对应正式 figure label 图~\ref{fig:data_task_role}a/b/c，现有 caption/label 保持不变；
- \~\cite 拼贴和游离句号 -> 语义相同的合法 ~\cite{...} 与对应句末位置；
- 文中百分号 -> \%，L1₂ -> L1$_2$，正确的 LaTeX 连接符、空格和标点；
- citation key 中的中文全角逗号 -> ASCII 逗号；
- 图例颜色准确表示“不同预测任务的数据归属”，不是高低性能值，已在预备 TeX 中微调；
- 语法缺漏“相结构数据在固溶体相关标签占比较高的，并同时保留……” -> “……占比较高的同时，也保留……”，已在预备 TeX 中微调；
- 用户结尾“提高模型的专注度和可解释性”按作者原文保留，不得自行改写；其科学证据是否足以支持需单独审核并列待决项。

每一处与批准原文的差异写入 AUTHOR_TEXT_SOURCE_MAP.csv，若某处已在最新本地正式稿修改过，登记 ALREADY_APPLIED，避免重复改变。不能借排版工作再改写整节语风。

## 3. 审核全部八个引用键，而不是只审核六篇

实际引用键为：
SmallDataMaterialsML2023
Borg2020_MPEAPropertiesPhases
Rickman2018_ParallelCoordinates
Rickman2019_MaterialsInformaticsHEA
CompositionHardnessHEA2023
Zhang2025_ElementalNumericHEA
He2025_BCCFCC_RHEA
Zhao2024DescriptorPhaseMap

截至 PR23 的活动 references.bib，原有六篇已入库，**两篇 Rickman 尚未入库**。首先核对 DOI/标题/期刊/作者/年份/卷/文章号与前 3 章的引用，复用已存在 DOI 的唯一 BibTeX key。对照本目录 RICKMAN_NEW_BIB_PROPOSALS_NOT_APPLIED.bib，仅对确实缺失且经过核验的两篇入库：
- Jeffrey M. Rickman (2018), Data analytics and parallel-coordinate materials property charts, npj Computational Materials 4, article 5, DOI 10.1038/s41524-017-0061-8；Publisher https://www.nature.com/articles/s41524-017-0061-8；
- Rickman et al. (2019), Materials informatics for the screening of multi-principal elements and high-entropy alloys, Nature Communications 10, article 2618, DOI 10.1038/s41467-019-10533-1；Publisher https://www.nature.com/articles/s41467-019-10533-1。2019 原文包含 Parallel coordinate plot and correlation analysis，适合本节引用。

所有引用按 claim-evidence 精确核验，记录材料、方法、实验/模型性质、实际结果、正文的哪一句受其支持、全文/摘要证据等级、官方 2025 JIF 来源。无法核验的指标记 PENDING，不编造。内部本研究 530/1067/538/617/4957 和相标签频数来自真实任务 CSV，不需要拿外部文献冒充数据来源；Li/Zhang 的硬度回归/分类先例、He/Zhao 的相选择分类先例不能代替本研究自身数据。禁止 DOI 重复条目、引用键别名、全文 BibTeX 重排和手写参考文献编号。编译后用 .bbl 和 PDF 验证 8 篇实际编号、首次出现次序及同组升序；需要更改时只移动该组 citation keys。

## 4. Figure4 科学与排版核验，勿擅自更换图片

正式图源为 manuscript/latex/figures/fig4/fig4_data_task_role.tex 与其中的 figures/fig4/fig4.png，采用 figure*。审核实际图4a颜色、九个描述符、Q25–Q75 色带、粗中位数、归一化纵轴、任务归属；图4b统计与四项阈值；图4c 4957 条相记录、九个标签出现频数和内部共现意义。图4a 历史全局去重 bug 有审计依据，PR23 冻结六份 CSV 已上传；即使本次聊天中展示了修正版图，也未授权 Codex 直接用聊天截图或旧绘图缓存替换正式 fig4.png。若活动图像仍是未修正版，明确报告 FIG4A_REPLACEMENT_AUTHORIZATION_PENDING，不得声称图片内容科学审查已通过。

特别区分原始任务成分总量（HV 377、UTS 238、phase 2563）与满足所有九轴数值条件后的 Fig4a 可绘制 unique compositions（HV 104、YS 115、UTS 85、EL 71、phase 388）；HV regression / HV-high 共用一批硬度记录。不同颜色代表任务集合，不代表性能标签正负。对 4c 的 IM/SS 等层级标签不写相体积分数。不得修改源 CSV、图件像素、冻结模型、排名。

检查正文第一次引用与跨双栏 Fig4 实际页的位置、图片是否截断、图注字号、Figure5/6 与 Table3/4 是否仍可连续阅读；如真的需要图像或浮动位置调整，提供建议和对照截图，请作者另外明确授权，默认不移动 figure* 或以负 vspace 压版面。

## 5. 结尾科学表述必须单独核对

作者原句“评估各项任务数据集的数值特征，合理确定了阈值，提高模型的专注度和可解释性”是作者确认文本，但 4.1 数据分布图并不能独立证明“模型可解释性提高”的量化收益。对照 §3 阈值设定、§4.2 OOF 指标与 §4.3 SHAP 是否存在支持，记录 EXACT_CLAIM、SUPPORT_STATUS、RECOMMENDED_MINIMAL_CHANGE。若缺乏证据，请保留用户原句并标记 AUTHOR_SCIENCE_DECISION_PENDING，提交最小修改建议，严禁擅自捏造比较或重写结论。引文的实际支撑层级也照此办理。

## 6. 必须实际编译正式 PDF 并逐页审查

在本地正式 manuscript/latex 目录，按已验证的流程串行执行：
1) latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex
或者：xelatex main_elsevier.tex -> bibtex main_elsevier -> xelatex main_elsevier.tex -> xelatex main_elsevier.tex。
记录每一步退出码、真实 .log/.blg/.bbl/.aux，确认 PDF 生成时间、字节数、SHA256、页数和新 BibTeX 引用编号。不要复制旧 PDF 后报告编译成功，也不能把 CI SUCCESS 当作页面 QA。

PDF 每一物理页面必须渲染检查：中文、公式、§4.1、Fig4/5/6、Table3/4、图注和参考文献，记录页码、是否出现漂移、巨幅空白、截断、字号过小、乱码等。要求 0 致命错误、0 未定义引用、0 duplicate labels 和新增 missing characters；对 overfull/underfull warning 以最新本地基线对照。不得为了凑旧版 20 页而强压图表。

## 7. 交付及验收

产生新目录 manuscript/workflow_audits/s41_author_final_integration_20261102/，至少含：
README.md、AUTHOR_TEXT_SOURCE_MAP.csv、CLAIM_CITATION_EVIDENCE.csv、BIBTEX_DOI_DEDUP.csv、CITATION_FINAL_PRINTED_NUMBERS.csv、SOURCE_DIFF.patch、PROTECTED_HASHES.csv、BUILD_COMMANDS_AND_STATUS.md、PDF_PAGE_QA.md、SCIENTIFIC_TEXT_REVIEW.md。
仅 stage 被授权的 §4.1 源码、必要 BibTeX、真编译 PDF（按仓库 LFS）、相关审计和必要交接日志。新分支与独立 Draft PR，保持 PR #18/#22/#23 等未合并，自动 push；CI 只有实际完成 SUCCESS 才能报告通过。保护其它章节、模型、数据、图件、原始计算、排名、实验资料不变。

最终回报新的 PR URL、确切 commit SHA、GitHub 最新真实 PDF 下载链接、页数与 SHA256、文献实际总数和八个本节编号、图表具体物理页、编译告警前后、保护哈希统计和待解决的科学/图源事项。**请实际执行本地回填、编译、逐页审核和上传，不要只回报计划。**
