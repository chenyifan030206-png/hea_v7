# Codex 正式任务：HEA_v7 §4.3 作者定稿回填 + BibTeX + LaTeX 编译 + GitHub Draft PR

**Authorization status**: AUTHOR_TEXT_APPROVED（用户 2026-11-04 明确确认“这版本可以了，给出指令让codex撰写”）。这次已经获作者单独授权进入第 4.3 节**正式 TeX 集成与编译**阶段；不限于先前的文献研究任务。但仍**不得直接改默认分支/合并PR**，不更改相邻章节的作者定稿。

## 0. 唯一锁定正文和输入版本

- **唯一正文**：仓库分支 \`handoff/s43-author-approved-20261104\` 中的 \`manuscript/workflow_audits/s43_author_approved_handoff_20261104/SECTION_4_3_AUTHOR_APPROVED_ZH.md\`。这是作者**当前最新认可**的 4.3 全部正文，包含10个正文段落和标题，禁止以 PR #38 提前的“verified cites”稿或 PR #35 更早候选正文替换。
- **引用核验输入**：独立 Draft PR #38，commit \`070517795d1455c007e8f2d024b9b4e2579941ab\` 下 \`manuscript/workflow_audits/s43_citation_evidence_codex_result_20261104/\` 的 README、\`VERIFIED_REFERENCE_LIBRARY.md\`、\`CLAIM_BY_CLAIM_CITATION_VERDICT.csv\`、\`FULLTEXT_FIGURE_EVIDENCE_INDEX.csv\`、\`BIBTEX_PROPOSALS_UNAPPLIED.bib\`、\`PENDING_VERIFICATION.md\`、\`G01_G03_BRACKET_CLOSURE.csv\`。PR #38 的 G03 PENDING 已由作者**新批准版本中的 Zhuang2025 引文**替换；按下述要求核验后集成。
- **正式源基线**：以作者**本地最新正式稿**及活跃 repo branch/HEAD 为准，而不是机械重置到 PR #38；保留 PR #12/#25/#33 以后已完成改动。禁止自动 merge/cherry-pick 整个 PR #38 或旧PR而覆盖新稿。
- 阅读 \`manuscript/WRITING_AND_CODEX_WORKFLOW_README.md\`（若只在 \`docs/writing-workflow-s41-polish-20261102\` 分支存在，则从该分支读）、AGENTS、最新 handoff 和专门的 writing/citation/figure/latex QA Skills；记录实际路径和 NOT_FOUND 项。重点执行README §6 作者审批后 Stage B。
- 现行唯一实验主线 **A–D**；不可恢复早期七组 VC 叙述。模型、SHAP/排序、实验数据、所有 Figure 7 像素及相关图源受保护。

## 1. 先做本地安全对账（必须真实执行）

检查 Windows 本地正式稿（常见路径 \`C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\`，以机器上真实位置为准）的 \`git status\`、HEAD、branch、修改文件、LaTeX主入口、\`bib\` 路径、最新 PDF 及旧版 §4.3。建立可恢复快照（内容hash与原件位置），输出 \`BASELINE_STATUS.md\` 和 \`PROTECTED_HASHES_BEFORE.csv\`。本地未提交修改须保护；若与作者当前已批准稿存在不同，不得静默覆盖，提供实质差异和必要最小合并决策。仅当确认是本节正常的更新时执行集成。不得改动已确认的§4.1、§4.2、§3.4、§3.5、其它 4.x、Conclusions。

## 2. §4.3 源文集成：以作者最新定稿为唯一标准

将锁定中文正文**完整、逐段**回填到活动 \`manuscript/latex/sections/04_results_discussion.tex\` 的 \`\\subsection{SHAP-based descriptor attribution of task-wise surrogate responses}\` 范围，保留标题、句序、段数、所有原有数值、6个任务、全部物理解释及引用对应。**严格禁止自由润色、缩写、重写或重新调整机制结论**。

仅允许**必要的 TeX / 引文技术性修复**，并在逐条 diff 中报告：
- 作者原稿的 \`图\\~\\ref{fig}\` 是写作占位符；改用正式已存在的 \`图~\\ref{fig:shap_descriptor_attribution}\`，后缀 \`(a)–(f)\` 按对应真实图面保留。不要新创重复 label。
- 作者原稿第一段 \`\\cite{Lundberg2017_SHAP，Lee2022_MPEAPhaseInterpretability}\` 的全角逗号改成 ASCII 英文逗号；只修语法，不改变作者证据逻辑。PR #38 已核实 Lee (2022) 实际是 breakdown + Ceteris Paribus，不是直接采用 SHAP；**如这一并列引用导致不准确，给出一句话的可选最小纠正及明确风险标记，未经新授权不随意改动锁定正文**。
- \`\\~\\cite\` 均修为 LaTeX \`~\\cite\`，调整引用位置到句号前以保持出版社数字引文规范；去掉双余句号。这些纯排版修复必须可逆且记入 diff。
- 保留 \`FCC stabilizer sum\`、\`BCC/B2 stabilizer sum\`、VEC、UTS-high/YS-high、Ni×Al、T1–T5 术语和所有 SHAP 数字；只有实际 TeX 必要时才处理 special characters；无需改 \`fig7.png\` 或任何脚本。
- 项目原 \`fig7.tex\` 的 caption 之前登记 (c)/(d) 次序反转：**先以真实图片+冻结任务映射确认** (c)=UTS-high、(d)=YS-high，若确认则仅把原 Figure 7 caption 的这两个面板任务名称交换；其余图注文本、图尺寸与实际图像全部保留。若资料发生新版本冲突，停止该图注编辑并记录 \`FIG7_CAPTION_PENDING.md\`，不能改图像或模型。
- 不引入作者原文之外的 B2 实证、位错密度、纳米析出、HDI应力等新机制说法。

## 3. 文献核验、BibTeX 实际回填与科学问题标记

- 逐项解析锁定全文 citation keys，逐个按 PR #38 \`VERIFIED_REFERENCE_LIBRARY\`/主稿已用Bib核对 DOI、正式出版信息和支持句子的范围。使用主稿已有 citation key/DOI 条目，不重复创建同 DOI。
- 尤其新增 \`Zhuang2025_TiEnhancedCladding\`，验证 DOI **10.1016/j.apsusc.2025.163085**、论文题名、作者、期刊卷页/文章号，以及文中**“合金化对硬度的影响还与第二相形貌、尺寸及分布有关”**能够被摘要还是全文哪一层支持。若确证 L2 能支持一般机制，记录 L2；如需定量或确切形貌，应取得L3原文图表。不可声称已完成L3而只读摘要。
- \`Yin2020_NiCoCrMisfit\` DOI 10.1038/s41467-020-16083-1、\`Zhang2026_DislocationMobility\` DOI 10.1038/s41524-025-01942-6 已在PR38 L3定位，可复用核验；\`Liang2026_SizeStiffnessMisfit\` DOI 10.1038/s41524-025-01910-0，注意“B1/B2”在该论文是失配组而不是 B2 晶体相、出版最终年份2026。
- \`Maresca2020_ScrewStrengtheningBCC\`、\`Varvenne2016_StrengtheningFCC\`、\`TodaCaraballo2015_SSH\`、\`Yue2025_TiSpinodalCladding\`、\`An2023_MultipleStrainHardening\` 在PR38留有全文欠缺，**实事求是补查**。只读摘要的记L2，不要虚称L3，若作者已批准文字的某句确实不被支持则记录句子/DOI/证据缺口、提供最小修改建议，不偷偷改原句。
- \`Feng2021_DuctileB2\` 原文针对循环加载与界面裂纹，不要误写本合金静态拉伸观察；\`Ren2023_RapidSolidification\` 支持非平衡溶质分配但不直接证明熔点离散度→延伸率因果；\`Lee2022_MPEAPhaseInterpretability\` 不是SHAP算法本身。
- 在作者批准的引文范围内按已有 \`bib/references.bib\` 真实增补新键，遵守期刊 elsarticle BibTeX 格式，保留不存在的 JIF 门槛为 PENDING。不得伪造参考文献或为追求 IF 随意替换。多次引用同一 DOI 正常，重点检查是否把同一泛泛论点重复当作新的独立实证。
- 生成 \`CITATION_CROSSWALK.csv\`（作者键→实际bib键→DOI→正式PDF编号→图/段支撑→L等级→前章是否出现），\`CITATION_SCIENCE_PENDING.md\`（未核项）与 \`BIB_DIFF.patch\`。**绝不手动指定文献数字编号**，按最终bib编译生成。

## 4. 正式编译、图表排版与 PDF 逐页 QA

- 在最新本地正式工作树串行真实运行 \`xelatex main_elsevier.tex\` → \`bibtex main_elsevier\` → \`xelatex\` → \`xelatex\`（使用本项目已验证的等价latexmk亦可），保存命令、退出码、stdout/stderr、完整 .log/.blg/.aux/.bbl、PDF文件sha256和页数。
- 核对 0 fatal errors，0 undefined citations/refs，0 duplicate labels，0 duplicate DOI/key；检查 first-appearance 顺序及同组引文升序（若样式排序实际不同按期刊模板标准），字体/缺字警告，overfull/underfull 前后差异。
- 渲染审查**全部页面**，重点检查§4.2→4.3→4.4连续性、Figure7是否紧接相应分析而非远离正文、图注不截断、四周留白、双栏溢出、参考文献编号和换页。Figure 7原图片可缩放但**不得改像素内容、颜色、数据或截断图件**；若需要浮动排版调整，应记录最小源码变更、前后实际页截图。
- 将活动源码编译的正式PDF按仓库既有LFS/构建规则加入 PR；切勿使用旧/不同基线PDF冒充新构建。CI可能只测静态完整性，不能代替真实PDF QA。

## 5. 交付：push 新集成分支 + Draft PR，等待作者审核

- 生成审计目录 \`manuscript/workflow_audits/s43_final_integration_20261104/\`，包含 \`README.md\`、\`AUTHOR_APPROVED_SOURCE_SHA256.txt\`、\`AUTHOR_TO_TEX_DIFF.patch\`、\`ACTIVE_BASELINE_DIFF.patch\`、\`CITATION_CROSSWALK.csv\`、\`CLAIM_TO_SOURCE.csv\`、\`BIB_DIFF.patch\`、\`BUILD_QA.md\`、\`PDF_PAGE_QA.md\`、\`PROTECTED_HASHES_BEFORE_AFTER.csv\`、\`PENDING_VERIFICATION.md\`、\`SOURCE_TRACE_MAP.csv\`，必要时PDF截图/日志。
- 按项目规范新建隔离 \`codex/s43-final-integration-20261104\`，**只提交§4.3活动正文、必要新Bib条目、Figure7(c)/(d)准确图注最小修复、该次实际编译PDF和审计日志**。未改动所有其他章节、冻结SHAP/图像、任何数据及实验原件。
- 本地正式源与分支基线若存在不一致，保护新版本，禁止强制push/自动合并；记录差异并以最新有效正式本地源集成。
- 自动push到GitHub创建**Draft PR（未合并）**。反馈commit、PR、PDF可点击链接、引用计数/新增文献及其证据等级、Figure7页码和(c/d)核对、实际PDF页数、编译/CI结果及所有未闭合科学问题。不得声称没有执行过的检查已通过。
