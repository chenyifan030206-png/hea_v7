# HEA_v7 第1–3章文献真实性、引文网络与Skills交接包

**日期** 2026-10-29。**源头** 未合并PR #9（已叠加PR #8 DOI修复与PR #7 Section4.1集成）。**状态** 本目录是已核对的种子、逐句审查、待Codex继续全文复核与整合的交接材料；本分支**没有直接重写正式论文**。

## 可复核事实和正确口径
- 用户原始Excel含6个工作表，主要是**51条建议引用记录**和**20条二级参考文献线索**。建议序号不是发表文献真实序号。其中30与50为**同一篇Gao2024**：`10.1038/s41524-024-01457-6`。51条中原来5条未给DOI，其中4条现已查到出版商论文：Peng2020、Lian2025、Huang/Martin/Zhuang2019、Dong2024；“Gao2025 FeCu...”因题名不完整仍无法可靠唯一定位。
- 当前上传目录有25个PDF文件，按SHA256去重得到**18个独立文件**；其中**17个为论文PDF，1个 `main（fcc相下加工硬化）.pdf` 实际只有机器人验证码页面**，不能视为已取得论文全文。重复文件不作多篇独立论据。
- PDF参考文献初筛提取**223处DOI样式字符串、215个不同字符串**，其中**19个明显不完整/受文本拼接污染**；其余仍只是L0线索，尚未做Crossref和论文身份逐条核验。大量Nature/npj论文的参考文献因网页抽取换行/不含DOI，实际引文图还不完整；Codex须通过OpenAlex与SemanticScholar重新扩展。
- 已按论文摘要或出版社实际原始页面对**21篇示范论文**记录原始研究对象、方法、主要发现及限制，评级为L2（摘要），不冒充逐页图表L3/L4。
- 基于PR9活跃Github源码，**第1–3章有29个独立被引用的BibTeX键**，无缺失键、无这些键之间DOI重复，先前He与Xu错误DOI不在现行Bib中。**整个Bib库99条存在一组未使用的相同DOI重复键**：Zhang2008_SolidSolutionHEA / Zhang2008_SolidSolutionRules 同指 `10.1002/adem.200700240`；另外两条机器学习基础书目无DOI，需按作品性质审查，不能直接认作假文献。
- `EXACT_SENTENCE_TO_SOURCE_REVIEW.csv` 的**21个句段锚点**已经在PR9第1–3章逐字匹配（但不是更近期本地Windows正式稿的校对结果）。任何自动替换先核实际编译的本地最新来源，不得覆盖旧、新稿差异。

## 文件导航和用途
1. `CODEX_EXECUTION_FULL.md`：完整且可执行的Codex任务书，强制真实检索、证据分层、逐句中文引用最小修改、最终编译及审计。
2. `GITHUB_SKILLS_AND_API_REVIEW.md`：5+高星及小型检索Skills评价、许可、实查Star数据、2026官方API变更。项目根路径 `.agents/skills/hea-v7-literature-discovery/SKILL.md` 是已安装可自动发现的项目Skills；附两套Python标准库检索核验脚本。
3. `EXCEL_51_PROPOSALS_SEED.csv`：Excel建议引用顺序、作者、DOI、章节、缺失/重复标记（保留原始编号供可追溯，不是BibTeX正式新编号）。
4. `EXCEL_MISSING_DOI_RESOLUTION.csv`：四个经过出版商真实论文验证的缺失DOI和一条阻断；尤应注意Peng 800°C时效与Dong RSM工艺优化不能越界。
5. `EXCEL_SECONDARY_20_REFERENCE_LEADS.csv`：原始Excel另列的20条二级追溯文献（尚未全部逐篇核验，不能直接入Bib）。
6. `UPLOADED_PDF_SEEDS_SHA256.csv`：18个原始独立PDF哈希及原始研究身份/验证码异常。
7. `BACKWARD_DOI_NETWORK_DISCOVERY_ONLY.csv`：215条带来源种子的L0 DOI字符串，19条明显格式污染的单独标记。
8. `SEED_ARTICLES_CLAIMS_VERIFIED_FROM_ABSTRACT.csv`：21篇已获得身份与摘要支持的定量/定性研究例子，包含材料与工艺限制。
9. `EXACT_SENTENCE_TO_SOURCE_REVIEW.csv`：21条原文句段与旧引用、新候选、严格论点适用性及“保留/待审核/推荐替换”决定。
10. `ACTIVE_CH1_3_BIB_KEY_DOI_MATRIX.csv`：当前29个已引用Bib键的DOI静态检查矩阵。
11. 项目原文PDF、19篇原始文件、用户Excel保留用户侧/受控资料，不在公开GitHub重复发布带版权的PDF。

## 风险与执行边界
- 不能把推断或模型预测当成A–D的实验相鉴定；不能从一篇论文的时效析出结果推出另一合金沉积态已有同样纳米析出。
- 数字引文按整篇**首次引用顺序**由BibTeX自动生成，同一源后文合法复用会出现小编号；只要求**同一并列引用组内升序**。用户偏好后文换成独立论文，但只有新论文直接支持一条独立论点才可替换。
- 第2章旧七VC、3.3中AP和PR-AUC定义、正式PDF浮动图件等为另行列出的论文一致性问题；文献任务不自行篡改实验/方法事实。
- 本次尚未运行新分支的完整XeLaTeX编译和真实PDF渲染。Codex必须执行并汇报；不等同CI通过或论文可立即合并。

**Codex入口**：先打开本README，再按 `CODEX_EXECUTION_FULL.md` 顺序实际执行。新分支仍为审阅用途，禁止自动合并。
