---
name: hea-v7-literature-discovery
description: 审核HEA_v7前三章引用、批量查找真实高质量文献、DOI与论点匹配、全文合法获取、从PDF引文网络扩充素材、核对Elsarticle编号和BibTeX时使用。
---

# HEA_v7 文献检索、证据核验和正文引用 Skill

## 先读与修改边界
阅读 AGENTS.md、最新 manuscript/PROJECT_HANDOFF_LOG.md、local_skills/hea-v7-literature-writing-audit/SKILL.md、现行1–3章、bib/references.bib，以及 manuscript/workflow_audits/ch1_3_literature_expansion_20261029/ 的全部资料。作者最终确认的正文和四组A–D主线优先于旧日志。默认只制作引用审阅材料；不修改冻结模型、实验、图表、排序、3.4/3.5与4.1。

## 文献可信分层
- L0 Discovery：Excel标题、另一篇论文的参考文献或DOI字符串；仅是线索，不可用于正文。
- L1 Identity：DOI登记、出版社和Crossref/OpenAlex的真实题名、作者、刊名、年份核对完成；确认“哪一篇”。
- L2 Abstract：原论文摘要直接支持相应定性论点，且材料、工艺、性能指标匹配。
- L3 Full text：全文定位到PDF页/章节/段落、图表编号；确定具体实验与论断，记录page及证据。
- L4 Quantitative：原图/原表/补充材料核对性能值、单位、试样条件及统计口径。
用于论文的证据不得超过已达到的级别。任何L0候选不允许自动入稿。DOI存在不等于引用正确，作者与标题一致也不等于支持论文中的具体声称。

## 研究边界检查
每条文献明确 alloy, process, as-clad/as-built/aged/annealed, substrate, response, method, measured-vs-predicted, and limitation。区分激光熔覆/L-DED/LPBF、FCC/L1₂和BCC/B2、时效析出与沉积态、UTS与YS、断后伸长率与均匀延伸率、相预测与实验相鉴定。Sohail的可变形B2证据不能推成“所有B2脆化”；Kaspar的均匀化组织观察不能改挂到一篇只研究激光功率的论文。本文自身T5、Pareto加权、候选数量、真实拉伸值须由项目源数据证明，不能引用外部论文为其背书。

## 检索工作流（记录每次查询）
1. 逐句分解原文：claim_id, section, exact_sentence, existing_citation, material, process, state, property, need_new_source, required_level。先检查旧Bib、PR7–PR9、Excel与18篇独立种子PDF去重。
2. 主题检索英文关键词（中文用于辅助）：(FeCoNiCr OR CoCrFeNi) AND Al AND Ti AND (L12 OR gamma prime OR B2)；AlCoCrFeNiTi AND (laser cladding OR L-DED OR directed energy deposition)；(high entropy alloy AND multiobjective AND strength ductility AND machine learning)；(phase prediction AND descriptor AND high entropy alloy)；(surrogate AND out-of-distribution AND applicability domain)；(laser cladding AND dilution AND microstructure)。分学科、年份和MSEA/Acta/JAC/Materials Design/Surface Coatings/npj/Nature期刊进行多轮召回，不以一条模糊web搜索代替定向检索。
3. 种子论文选择6–12篇，逆向参考文献和正向引文各采1跳，近五年高度相关研究最多再扩1跳；每条边记录seed DOI、引用DOI、方向、工具、抓取日期、原始标题。不同种子多次提到同文献只算一篇，不作为真实性权重。
4. 优先Crossref works DOI查证正式信息、OpenAlex works查召回/引用边/OA位置、Semantic Scholar Graph references/citations补充；Publisher、arXiv、机构仓库、PMC/Europe PMC核对可访问全文。严格去重：归一DOI主键，标题标准化辅键，preprint与正式版共用work-family。遇404/429要记录错误、限速/重试或回退，不自造结果。
5. **2026接口注意**：OpenAlex可免密钥做基本查询，大规模及深分页建议免费OPENALEX_API_KEY（禁止提交到仓库）；Unpaywall仅用/v2/{doi}?email=...获取单篇OA状态，其/v2/search已于2026-09-18退役。按各官方API现行文档检查字段和限额。
6. 合规全文：先读用户已上传PDF并计算sha256，优先出版社OA及其许可、机构知识库作者手稿、arXiv/PMC、OpenAlex best_oa_location/Unpaywall；不可绕过付费墙或把受限PDF全文直接提交公开GitHub。全文只能取得摘要时标abstract_only。记录URL、版本、许可、获取日期、页码和本地哈希。
7. 逐句证据审查：原文一句给exact_sentence、旧引用、可替换的真实新研究、原文证据定位、具体研究材料/条件、适用范围、建议最小文字改动。分A相同合金+状态，B相近体系直接实验，C方法类，D背景，X错配/待证。强调一条完整科研论断，不能笼统列举论文。

## 引用规则
- 同一文献在后文正确重复引用可保留旧编号（Elsevier正常规则）；用户偏好后文独立论点优先采用**真实、直接支持的新研究**。不要为消除“旧编号回跳”而假换来源。
- 数字格式按正文首次出现分配参考文献编号，同一组多个引用按实际编号升序。由 elsarticle-num/BibTeX 生成，不手动改数字，不因调换bib顺序而改号。注意本地正式稿和GitHub旧稿不同，必须检查实际编译输入。
- 先核对身份、论点证据，再新增Bib键；同DOI多键应合并，并全局重定向。检查作者、题名、online versus issue year、期刊、卷页、文章号、DOI、BibTeX转义。DOI错误/不匹配者标BLOCKED，不能为了数量纳入。
- 必须在完整本地稿依次XeLaTeX/BibTeX/XeLaTeX/XeLaTeX并逐页检查PDF引用编号、图表位置、未定义引用。未经实际编译不得称成功。

## 成果结构与停止条件
输出 SEARCH_LOG.csv、SOURCE_SEEDS.csv、REFERENCE_GRAPH.csv、VERIFIED_LIBRARY.csv、CLAIM_TO_SOURCE.csv、PENDING_VERIFICATION.csv、BIB_PROPOSALS.bib、CODEX_EXECUTION.md 和编译 QA。单行书目至少含 doi,title,authors,year,journal,type,alloy,process,state,method,property,quantitative_finding,source_seed,verification_level,fulltext_status,license,locator,fit_grade,limitations,bibkey,duplicate_of。
每段至少审查原始研究与近期进展；找到真正新增的独立证据维度后再推荐，连续一轮针对性检索无新增即收束。未获得可靠结果标阻断而不是补写。

## 开源启发（仅借鉴公开流程思想，不复制非MIT源码）
K-Dense-AI/scientific-agent-skills（MIT）：分层检索、覆盖与审计；
Imbad0202/academic-research-skills（CC BY-NC 4.0）：人工核准与引文真实性门控；
Goutham-Eda/reproducible-lit-review（MIT）：种子、逆向/正向文献网络、可追溯收束；
ZhijianWei/literature-review-skill：Crossref/OpenAlex优先与DOI去重；
Master-cai/Research-Paper-Writing-Skills（MIT）：段落论点与引用贴合。
上述项目Star数只是成熟度筛选线索，不代替代码/版权/学科证据质量审查。详细审核报告与官方API链接位于本次audit目录。
