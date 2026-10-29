# Codex 执行任务：前三章文献真实性审查、文献网络扩容及引证集成（2026-10-29）

**工程** `chenyifan030206-png/hea_v7`。**读取分支** `audit/literature-corpus-and-skill-20261029`，以PR #9头部为源基线（#9本身叠在#8 DOI修复和#7 4.1集成上）；**不得合并或覆盖其他未合并PR**。如果本地最新正式Windows稿与GitHub内容不同，以最新实际正式稿及用户确认内容为准，逐句移植文献修改，绝不复制旧版整章。

## 0. 固定边界和文件读取顺序
先读 `AGENTS.md`、最新 `manuscript/PROJECT_HANDOFF_LOG.md`、`local_skills/hea-v7-literature-writing-audit/SKILL.md`、`.agents/skills/hea-v7-literature-discovery/SKILL.md`、`manuscript/latex/main_elsevier.tex`、完整第1–3章及 `manuscript/latex/bib/references.bib`，再读以下本目录材料：
- `README.md`（统计与证据限制）
- `GITHUB_SKILLS_AND_API_REVIEW.md`
- `EXCEL_51_PROPOSALS_SEED.csv`（51行，5行原先缺DOI，30与50重复）
- `EXCEL_MISSING_DOI_RESOLUTION.csv`（已核实4项缺DOI，剩1项阻断）
- `EXCEL_SECONDARY_20_REFERENCE_LEADS.csv`（20条仅二级参考文献线索）
- `UPLOADED_PDF_SEEDS_SHA256.csv`（18个独立文件哈希：17论文PDF，1个验证码页面）
- `BACKWARD_DOI_NETWORK_DISCOVERY_ONLY.csv`（215独立自动提取DOI字符串，其中19条格式明显有问题；**所有215条都属于L0，不是已核验论文**）
- `SEED_ARTICLES_CLAIMS_VERIFIED_FROM_ABSTRACT.csv`（21条用户PDF或出版商摘要支持的独立论文及谨慎用途）
- `EXACT_SENTENCE_TO_SOURCE_REVIEW.csv`（21个**与GitHub第1–3章源码逐字核对存在**的句段锚点）
- `ACTIVE_CH1_3_BIB_KEY_DOI_MATRIX.csv`（现行29个引用键及DOI）
- 既有 `manuscript/workflow_audits/ch1_3_bibliography_global_20261029` 和 `ch1_3_citation_sequence_pdf_review_20261029` 审计。

项目Skill已安装在仓库标准目录 `.agents/skills/hea-v7-literature-discovery/SKILL.md`，在本仓库启动Codex会扫描；若不出现，重启Codex并检查所在工作目录和当前分支。无需从外部高星GitHub直接安装未经审查的代码。

## 1. 阶段A：建立正式文献数据库（先事实再正文）
1. **实际运行** `.agents/skills/hea-v7-literature-discovery/scripts/audit_tex_citations.py` 取得引用键、顺序、同DOI多键；再运行 `verify_and_expand.py` 分批核验 Excel 的DOI及215条网络线索。若Crossref/OpenAlex/API有限流或缺key，在SEARCH_LOG中记录并在许可范围内退避、分批或出版社人工核对，禁止凭“应该存在”认定通过。
2. 对每篇种子PDF及外部新候选建立`doi,title,authors,year,journal,article_type,alloy,process,state,method,performance,original_claim,evidence_locator,evidence_level,seed_source,oa_status,legal_fulltext_url,license,duplicate_of,fit_grade`；不能从用户上传文件中提取到全文的，走出版社OA、OpenAlex、Unpaywall DOI、作者仓储、arXiv或PMC；保存合法路径与访问时间，勿公开上传商业期刊全文。**给出实际OA全文获取量与不可获取原因**，不可称215篇全文都看过。
3. 以MSEA、Acta Materialia、Nature、npj Computational Materials、JAC、Materials & Design、Surface & Coatings Technology、Additive Manufacturing等相关期刊优先，执行至少六组Skill内固定检索式；从 17篇用户真实种子文章和文献图挑选12篇主题覆盖种子，逆向+正向引文至少一跳，交叉DOI去重；优先找原始实验、原始机器学习研究，综述只作总结。保留每条候选来源关系，不要泛称“高被引即证据强”。
4. 每条入正文候选至少 L1 论文身份和 L2 该句论点支持；涉及微观结构机制、处理状态或实验数值者需要L3/L4原图/结果/补充材料定位。只看标题/引文列表者严禁加入正文。`claim_reference_matrix.csv`中给每个旧句、旧键、新论文、DOI、实验条件、论文段落或图表、为何能支持、需要改动的最小中文文字。

## 2. 阶段B：现有正文逐句引用复核与扩充
1. **优先审核高风险**：原有He2016错误DOI已在PR8更正；旧Xu2022伪匹配已换Wu2022，不能回滚。当前全局Bib同DOI `10.1002/adem.200700240` 两个键 `Zhang2008_SolidSolutionHEA` 与 `Zhang2008_SolidSolutionRules`，先核论文身份并合并同一篇重复Bib，检查它们是否在全文第4/5章或SI被引用，再跨文件重定向；2条没有DOI的 `Lundberg2017_SHAP` 和 `Pedregosa2011_Scikit` 不能据此宣判假文献，先找正式书目/合法原文。
2. Excel建议编号30与50是同一篇Gao2024 DOI `10.1038/s41524-024-01457-6`，只算一篇；原提议缺的5个DOI有4个在`EXCEL_MISSING_DOI_RESOLUTION.csv`中通过出版商身份查验，其中 Peng2020 `10.1016/j.msea.2019.138803` 是**800°C时效析出研究**；Dong文章虽然刊在2024年，DOI为`10.1016/j.optlastec.2023.110302`，**使用RSM而非本文NSGA-II**；Gao2025原Excel标题残缺仍`BLOCKED`。
3. 区分第1章综述与原创工作重复。可按`EXACT_SENTENCE_TO_SOURCE_REVIEW.csv`21处逐一处理：local chemical order可用Li2019 Nat Commun原始研究；AlTi竞争相可用Wu2022、Peng2020（但时效）、Hao2025（但时效）、Gerdt2025（L-DED）；激光熔覆稀释可追溯Cai2018；相特征设计可用Zhang2020 Acta / Zhao2024 J Mater Chem A / Liu2025 Mater Chem Phys；适用域可用Schultz2025；多目标HEA实验可用Gao2024 npj和Zhu2026 MSEA。要让**句子内容对应实验条件**，严禁原句换DOI不改作者归属。
4. 在每段优先一篇直接原始研究而非机械引用超过3篇；非必要重复可以为后文的不同命题新增独立来源，但**真正同一实验的引用允许重复**。首次编号按整篇行文先后自动升序（本地正式稿与远端PR7 PDF不同），并列组编号升序。低编号在后文合法再次出现；不能为制造连续序号随意换来源。
5. 仅对确实需要消除错引/更换引证的句子做最小调整，不改变已审定中文语言风格、引言科学论证顺序、第三章公式、候选数量/范围、A–D及激光熔覆工艺。遇到第2章历史七VC、TEM断言、AP与PR-AUC不一致等跨范围问题，单列阻断与推荐修改，不在纯文献PR里擅自修科学实验。
6. 不修改4.1/4.2–4.7、数据、图件、模型、候选分数/排序、任何实验原始记录，也不重训/重筛。**不是现阶段实验的证据不可写成本文实测**。

## 3. 必须交付且上传GitHub
- 研究方法和查询日志 `SEARCH_LOG.csv`（search string,source,date,results,API/error,filter）。
- `LITERATURE_LIBRARY_VERIFIED.csv`：去重且已核验的正式素材库，区分L1/L2/L3/L4和合法全文状态；每条都带原文可回查定位或明确空缺。
- `BIBLIOGRAPHY_NETWORK.csv`：双向引文边与来源记录；不得将raw 215线索误写为215真实独立论文。
- `CLAIM_TO_REFERENCE_FINAL.csv`：正文按章节实际**原句→旧引用→候选→正式入稿键→DOI→证据位置→必要文字微调→为什么支持**。
- `BIB_PROPOSALS.bib`：候选；实际用到的才合入正式 references.bib，新增和淘汰按DOI去重。
- `REJECTED_AND_UNRESOLVED.csv`：错误、引用不符、没有合法全文、无法确认、工艺不匹配、无须替换的合法重复等。
- `SOURCE_CHANGELOG.md` 与 `PDF_CITATION_AUDIT.md`：实际合并改动、完整引用编号表、页数、图表位置、重复条目、无定义和警告。
- 完整本地稿编译 `xelatex -> bibtex -> xelatex -> xelatex`（或当前工程现有等效构建），重新逐页目检；文献顺序依据实际生成的`.bbl`和PDF，不以CSV“建议序号”为准。

## 4. PR与结束条件
完成审计后先给出分层证据和精准diff，再提交独立**Draft PR**；不得合并PR #1–#9或将旧GitHub正文覆盖较新的Windows正式稿。报告实际新增了几篇身份L1、摘要L2、全文L3/L4、实际替换几处、多余重复几处、仍存疑几处，及谁在什么证据条件下能安全引用。必须实际访问论文、运行脚本、编译与核验后才能标为完成。**不要只回复计划。**
