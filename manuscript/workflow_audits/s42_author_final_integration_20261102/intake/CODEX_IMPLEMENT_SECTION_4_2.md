# CODEX 正式任务：§4.2 作者定稿回填、图件核验、编译与 Draft PR

任务号：S42_AUTHOR_FINAL_INTEGRATION_20261102。作者已认可当前 §4.2 七段正文并另行授权启动 Codex 回填。只允许精准集成本节与必要的 TeX 技术处理；禁止再次润色全文、添加参考文献、改动任何图像/原始数据/模型/排序/实验记录。

## 0. 本次权威输入

- 作者锁定文字：manuscript/workflow_audits/s42_author_locked_codex_handoff_20261102/AUTHOR_APPROVED_4_2.md（标题后七段，**无任何外部引文**）。
- 最小 LaTeX 适配稿：同目录 SECTION_4_2_TEX_READY.tex（已放入正确 label、Figure 5/6 input 各一次、Fig4/5/6 实际引用标签；仅转义百分号与 L1$_2$）。
- 远端正式稿参照：PR #25，commit 93a1fe494377538027a725b7029d79c18f616dea，已修复 Figure4 排版，PDF 实编21页；PR #25 未合并。PR #26 是旧的研究规划，不得将其中的文献或中文候选段落自动合并。
- 本地最新正式稿是权威源，通常位于 C:\Users\user\Desktop\科研小论文\hea_v7\manuscript；务必比较当前 commit、修改时间、未提交变更与远端 PR25。不能以旧仓库分支全文件覆盖本地新稿。

## 1. 开始前必须实际阅读

按顺序：
1. AGENTS.md、最新 manuscript/PROJECT_HANDOFF_LOG.md、当前正式 §3.4/3.5/4.1–4.3、真实主 TeX、BibTeX、Fig5/6 wrapper 与生成文件、现行 PDF。
2. 从 docs/writing-workflow-s41-polish-20261102 分支**只读**查看 manuscript/WRITING_AND_CODEX_WORKFLOW_README.md 的“作者批准后才执行回填”及编译保护流程，不整体合并分支。
3. .agents/skills/hea_manuscript_writer/SKILL.md、hea_citation_evidence_gate/SKILL.md、hea_citation_auditor/SKILL.md、hea_latex_qa/SKILL.md。
4. manuscript/workflow_audits/s41_final_integration_20261028/handoff_package/local_skills/hea-v7-results-discussion-writing/SKILL.md 与其 references/chinese_rhetoric_and_paragraph_protocol.md、section_4_logic_and_evidence_gates.md；local_skills/hea-v7-figure-style/SKILL.md 与 panel_and_caption_checklist.md。
5. 若要核对 Figure5/6 上游，仅只读 PR #26 的 manuscript/workflow_audits/s42_figure_logic_literature_draft_20261102/ 图源对账；它不是本次定稿正文。

历史规划关于七组 VC、L1₂ 共格强化等内容不能替代当前作者批准主线。唯一实验验证主线是 A–D，且本节不涉及实验稿修订。

## 2. 保护现场后精准回填

- 先执行 git status --short / git branch --show-current / git rev-parse HEAD / git remote -v，检查 LFS 与本地 dirty 变更；制作**仓库外恢复备份**及 SHA-256 表。禁止 reset --hard、clean -fd、force push、清空 stash 或擅自丢弃用户本地变动。
- 保护全文所有非 §4.2 文件，包括其它章节、4.1最新内容、references.bib、Fig4/5/6 及 wrapper、所有数据、模型、SHAP、冻结排序和 A–D 原始实验。
- 在当前 manuscript/latex/sections/04_results_discussion.tex 定位 §4.2 的 \subsection{Feature-optimized surrogate performance and final out-of-fold diagnostics} 与 \label{subsec:surrogate_performance}，精确替换到下一 subsection 前的正文。保留图5和图6 input **各一次**，不要整文件覆盖或增加重复 label。若最新本地稿已有部分变化，做段落 diff 并登记 ALREADY_APPLIED。
- 与 AUTHOR_APPROVED_4_2.md 全段逐句比较。可做的修改只涉及真实图标签（fig:feature_optimization_gain、fig:surrogate_oof_diagnostics、fig:data_task_role）、合法 TeX 数学/百分号/L1$_2$、空格和箭头字形兼容性，记录逐项技术差异。不许改任何指标、大小关系、已有科学结论或增加解释文字。

## 3. 本节零引用；审核文献编号时尤其注意

**作者最终 4.2 不包含任何外部 \cite。** 不要从旧 §4.2 或 PR26 文献池重新加进 Li/Zhang/Zhu/Rickman 等，也不新增 BibTeX。旧 §4.2 的若干引用移除后，整篇 References 的实际收录总量以及 4.3以后编号可能因为 BibTeX 自动重排而改变，这是自然结果。**不得为了保住旧参考文献数字而机械增加文献**。确认全篇：
- 所有剩余 \cite 键真实存在，DOI 不重复，编号按首次出现顺序、同组升序；
- 用编译后的 .bbl/PDF 实际编号制作 CITATION_OLD_NEW_CROSSWALK.csv；
- 不删除现有 references.bib 源条目、不重排全文文献数据库、不直接修改 .bbl。
- 未使用的原有文献如非本轮任务范围，保留源条目即可。

## 4. 对照 Figure 5 / Figure 6 和冻结数据（只读）

作者确认的 Figure5 前后指标：
- HV regression 180→50，R² 0.787→0.811，Δ +0.024；
- HV-high 180→120，PR-AUC 0.931→0.943，Δ +0.012；
- YS-high 180→135，0.833→0.866，Δ +0.033；
- UTS-high 180→137，0.827→0.860，Δ +0.033；
- EL-good 180→62，0.834→0.852，Δ +0.018；
- phase-risk 179→148，micro PR-AUC 0.924→0.932，Δ +0.008。

Figure6 应逐子图核对：a1 R²=.811 / MAE=59.5 HV / RMSE=92.4 HV / Spearman ρ=.907；a2 HV-high PR-AUC=.943, P=.903, R=.818, TP=130/159；b1=UTS-high 的 PR-AUC=.860/P=.834/R=.778，b2=YS-high 的 PR-AUC=.866/P=.811/R=.773（正文先说YS再说UTS，不能错置）；c EL-good PR-AUC=.852, recall=.816, precision=.761, false-positive=79/308, Brier=.149；d phase micro PR-AUC=.932, macro=.752，SS=.977、FCC=.969、BCC=.963、IM=.818、L1₂=.720、B2=.666、Laves=.578、Sigma=.269。Fig4c用于对照类别不均衡；标签 prevalences 与 Figure6(d) 必须核对分母/标签顺序，不能默认为同口径。

**已知上游口径待核**：旧 _ml_manuscript_data_package_v1/06_FEATURE_OPTIMIZATION_BEFORE_AFTER_PERFORMANCE.csv 有 HV after≈0.818、HV-high≈0.949，而活动 Figure5/6 为 0.811/0.943。只读追溯 frozen version、数据切分、OOF、绘图脚本和原始 result 记录，写出确切来源、SHA和未闭合项。不得重训或替换作者定稿数字以使其“看起来一致”；若活动图仍有源数据问题，记 AUTHOR_SCIENCE_DECISION_PENDING，不作虚假科学通过声明。

Figure4 在 PR25 的 PDF 物理第11页（印刷页9），接近4.1正文；本次绝不破坏该布局。Figure5 为单栏，Figure6 为跨双栏，若浮动异常，先核对图形实际位置、图注、宽度和文字清晰度；未经新授权不改图像像素、缩放裁剪或调图源。

## 5. 真编译与完整 PDF 质检

以当前最新本地正式 manuscript/latex 目录执行 XeLaTeX→BibTeX→XeLaTeX→XeLaTeX；可用真实等价的 latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex，保留每一步命令、退出码、log/aux/bbl/blg。不得把 PR25 的旧PDF当作新构建。

检查 0 fatal/undefined cite/ref/duplicate label/missing glyph，记录 overfull/underfull 与本地最新基线差异。新 PDF 页数自然变化不视为错误；不要为固定21页牺牲可读性。实际渲染审核**所有物理页**，重点4.1/4.2/4.3阅读连续性、Figure4/5/6、Table3/4和参考文献，核验图5/6是否靠近首次引用、子图字母和 caption 是否对应、是否有巨大空白/裁剪/乱码。GitHub CI 不代替真实 PDF 检验。

## 6. 交付及保护范围

建立 manuscript/workflow_audits/s42_author_final_integration_20261102/，至少交付：
- README.md（真实本地基线commit与正式稿路径、工作范围）；
- AUTHOR_TEXT_MINIMAL_DIFF.md（批准的七段与TeX实际技术差异）；
- FIG5_FIG6_CLAIM_NUMERIC_CHECK.csv（各图指标源、单位、分类计数）；
- METRIC_PROVENANCE_CHECK.md（旧数值/活动数值/证据层级/数据层版本及待核）；
- CITATION_OLD_NEW_CROSSWALK.csv（旧 4.2 引文移除后全文编号与篇数变化）；
- SOURCE_DIFF.patch、PROTECTED_SHA256.csv；
- BUILD_AND_WARNING_AUDIT.md（真实命令/退出码/编译日志/PDF SHA/页数）；
- PDF_ALL_PAGES_QA.md（每页核验，含 Fig4/5/6 物理页号）；
- PENDING_SCIENCE_AND_LAYOUT.md（未核项）。

只 stage 经授权的 §4.2、必要本节排版技术项、该次真实编译 PDF（遵循Git LFS）、审计目录和必要 handoff log；其它科学源/图/数据 hash 应与受保护基线一致。自动 push **新分支并创建新的未合并 Draft PR**；不合并 PR25、PR26、当前 handoff PR 或主分支。CI 状态仅在实际完成且有日志时报告。最终给出 PR URL、commit SHA、PDF 下载URL和sha256、页数、真实文献条数/编号、图表实际物理页码、编译告警及保护核验。

**请实际完成“最新本地正式稿对照 → 保护备份 → §4.2最小回填 → 来源与引用审核 → 串行编译 → 全页视觉检查 → push+Draft PR”，不要只写计划。**
