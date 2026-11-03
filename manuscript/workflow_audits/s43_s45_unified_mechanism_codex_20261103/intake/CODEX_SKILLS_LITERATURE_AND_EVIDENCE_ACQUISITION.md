# Codex 执行指令：统一 A–D 机制的只读文献深挖与原始证据配准

**当前只授权研究审查，未授权改正文或新实验。** 源于PR29；先阅读本目录 UNIFIED_MECHANISM_THESIS_AND_GATES.md、MECHANISM_SEARCH_QUERY_MATRIX.csv、SEED_EVIDENCE_GRADED.csv（19个种子DOI），以及已保存的10.08 PPT原生资料。

## 1. 实际使用仓库现有Skills

先读取 AGENTS.md、最新 manuscript/PROJECT_HANDOFF_LOG.md、 .agents/skills/hea-v7-literature-discovery/SKILL.md、 .agents/skills/hea_citation_evidence_gate/SKILL.md、 .agents/skills/hea_citation_auditor/SKILL.md、 .agents/skills/hea_manuscript_writer/SKILL.md，以及仓库 Results-and-Discussion writing、Figure-style local skills及其references。严格采用 L0文献线索→L1 DOI身份→L2摘要→L3合法全文特定实验/图表→L4原始表格数值单位核验的分层流程。

先对照 PR14 第四章37篇、PR16 4.5 PPT追加16篇、PR29 4.3准备材料及正式1–4章 references.bib，以归一化DOI去重。重复论文可为不同论点提供依据，但不得重复同一claim–evidence。核对期刊明确年份的官方2025 JIF，不能核验的标PENDING，不能用未注明年份的IF推断≥6。版权受限文章和PDF只存合规本地材料，不上传GitHub。

## 2. 首先完成同一结构的四组“实验凭证卡”

每组 A/VC4、B/VC1、C/VC5、D/VC6均按同一模板列：名义成分→T1–T5与本组成local SHAP（若不存在则写无）→真正middle-layer SEM原始视场/标尺→XRD及对应样件（缺则空）→涂层内部/基板界面EDS真实取线位置及counts或at.%单位→固定10点HV0.2来源→江西同版Rp0.2、UTS、At和真实应力应变记录→20260911原始断口高低倍率→可观察的损伤路径→解释的替代机制。

路径优先：
A SEM 20260715-DUAN(1)/20260715-DUAN/A1-09中间层.tif + 多道/A1/A1_vertical_SEM_stitched_raw.tif；B SEM B1-10中间层.tif + 多道/B1/B1_vertical_SEM_stitched_raw.tif；C 多道/C1/C1.JPG，D 多道/D1/D1.JPG及其拼接图，实际中间层位置待从原始复核。
A/B EDS在20260722-DUAN1/EDS/中有A1-M1、A1-X、A1-X2、B1-D1、B1-X1、B1-X2 docx，线数据1=A local，2=A interface，3=B interface，4=B local；均不可把通道counts当元素at.%。
XRD(1)/XRD/A.uxd和B.uxd为仅有已审计同级原始XRD，FCC dominant、B平均FWHM为A约1.97倍；不能从无标准峰宽推断位错密度。C/D不得承认已测FCC。
断口20260911-DUAN(1)/20260911-DUAN/A2-0..2、B2-0..1、C1-0..7、D1-0..10全部现有TIF，请逐张读图、记录倍率/标尺/真实位置，不根据用户设想挑选断口。
江西报告及ABCD_new_tensile_summary.csv以最新本地源版本查原文件/sha：A Rp665.19 UTS1040.35 At26.61；B646.16/740.93/.60；C578.10/896.69/8.69；D384.23/717.86/42.83，不能混旧A 75.5%和B .7%。
硬度严格中间层10个位置对应HV0.2；A PPT 376.77 vs旧20点均值378.935必须重建原点位索引，B 472.60注册10点，C399.92/D288.44仍需已有原始点源。不能新增/挑选点或凭图造SD；UTS−Rp0.2只是工程强度增量，不是加工硬化率。

输出 AD_PRIMARY_EVIDENCE_LEDGER.csv、ORIGINAL_MICROGRAPH_VIEW_MAP.csv、FRACTOGRAPHY_A_B_C_D_REVIEW.md、HARDNESS_TENSILE_VERSION_CROSSWALK.csv、EDS_XRD_BOUNDARY.md、FIG7_GLOBAL_LOCAL_SHAP_LINKS.csv，全部原始文件hash/测点/图像区域可追溯。允许制作可审查的原图接触表；不更改任何图像像素和科学事实。

## 3. 实际执行九条机制桥的高级文献检索

按 MECHANISM_SEARCH_QUERY_MATRIX.csv 英文检索式执行E1–E9九类定向召回，不只依赖笼统“HEA ML”关键词。每类优先收集2–4篇直接相关研究，目标约32篇**不同DOI且真实核验**的候选，力争至少16篇达到特定结果全文L3，至少8篇达到图表/数据L4。数量是目标不是造假配额；文献不可得或不相关如实报告。出版社OA/PMC/机构仓库→Crossref DOI/OpenAlex核验→one-hop backward+forward citation，记录搜索词、日期、引文边、合法全文路径和SHA。不得绕过付费墙或把下载的限制性PDF提交仓库。

优先原始研究：
- DOIs 10.1016/j.jallcom.2025.178461（CoCrNi(AlTiFe)x LDED胞壁B2和cleavage，必须读取真正Fracture Fig）；10.1016/j.msea.2025.148303（Al0.3CoCrFeNiTi0.15 DED vs SLM）；10.1016/j.jallcom.2025.181630（LDED Al富集导致裂纹敏感性）。
- 10.1038/s41467-025-56710-3（LPBF Ni35Co35Cr25Ti3Al2 胞壁Ti与原位同步辐射位错密度、滑移带演化、TEM）；10.1038/nmat5021（LPBF316L强塑胞状机制）；10.1016/j.ijplas.2024.104081（原位中子衍射胞壁/胞内，需复核单位）。
- 10.1038/s41467-025-64871-4（FCC/BCC纳米层片HDI经LUR量化，但A–D无HDI数据）；10.1016/j.msea.2025.149342（原位EBSD barrier-coordination，但其L12析出不能移植我方）。
- 10.1016/j.surfcoat.2025.131828（SS316稀释）；10.1016/j.jmrt.2025.10.074（能量密度与FCC/BCC、硬度UTS/At不完全同最优）。
- SHAP: 10.1038/s41524-022-00926-0 Giles（用户已提供PDF，RHEA温度屈服+SHAP）；10.1038/s41524-025-01811-2 Alvi（用户提供PDF，11目标SHAP方向）；10.1038/s41524-022-00704-y Lee（相类别局部解释）；10.1038/s41524-025-01578-6 Tao（SHAP->具体合金验证的方法参考，不加入我方L12机制）。FCC随机固溶强化原理10.1016/j.actamat.2016.07.040 Varvenne。
- B2反例10.1038/s41467-021-23689-6，不允许“任何BCC/B2必然脆断”的句子。

全文审查必须区分材料、元素、制备（laser cladding/LDED/LPBF/铸态/时效）、测试温度、相结构标签是否由XRD/TEM实际证实、工程还是均匀EL、静态拉伸还是疲劳、是否量化了微观机制。对于每篇精确记录支撑E1–E9中的哪一个机制链节点、DOI、论文Section/Figure/Table及具体实验数字、已在第1–4章用过的同一论点、不能支持的推论。不是所有文献都需要以“XXX等研究了”写进正文：一般理论先陈述观点再引用；仅具体合金/方法/实验结果对照才作者式引用。本项目自身数据不需外部文献来证明。

## 4. Fig7必须从真正SHA/SHAP原始数值核实

分别读取六项任务feature ranking和SHAP summary/dependence 原始文件（来源/哈希/模型版本/量纲/样本数）。检查：HV regression已有rank1 FCC_stabilizer_sum、rank2 BCC_B2_stabilizer_sum、rank3 shear_modulus weighted std，其他任务必须重新取数；温度是否输入候选评价；相关描述符贡献不能独立因果解释；phase-risk aggregated与B2、Laves等逐标签输出严格不同。若没有A–D组成级local SHAP，不能假造四个样件单独解释值。输出 FIG7_TASKWISE_RANK_DIRECTION.csv、PHASE_GLOBAL_LABELWISE.md、SHAP_TO_MECHANISM_EVIDENCE_MAP.md。

## 5. 交付、只读保护与停点

新建隔离审计目录 manuscript/workflow_audits/s43_s45_unified_mechanism_codex_20261103/，至少：
SEARCH_LOG.csv；DOI_REFERENCE_NETWORK.csv；VERIFIED_PAPERS_30PLUS.csv；L3_L4_FIGURE_EXCERPT_LEDGER.csv；JIF_2025_VERIFICATION.csv；CHAPTER_DOI_DEDUP.csv；EXACT_CLAIM_TO_PAPER.csv；CITATION_LOCATIONS_43_45.md；AD_PRIMARY_EVIDENCE_LEDGER.csv；MECHANISM_ALTERNATIVE_TESTS.md；OPEN_GAPS_AND_STOP.md；PROTECTED_HASHES.csv。文献无法满足门槛按真实数量报，不宣称“32篇全部全文审核通过”。

先记录git status/HEAD和受保护文件哈希，只添加审计文件。不得编辑正式章节/refs.bib/图像/冻结数据/源模型/候选排序/实验记录；不得重训、重测或重新造图。自动push独立研究分支、创建未合并Draft PR；报告各环节外部真实证据强度、四组内部证据支持程度和竞争假说，供作者及ChatGPT逐篇阅读复核。

**此处必须停止：不写4.3/4.5定稿、不回填LaTeX、不编译正式PDF。**
