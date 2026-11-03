# §§4.3–4.5统一机制：文献与原始证据审查

日期：2026-11-03。来源PR30固定提交`53b2295793cfc68b9b3dfa6de49a05ef1817e513`；以最新本地正式稿只读核对。**研究审查材料，不是正文定稿/科学结论封板。**

## 实际完成与数量
- 40个独立已发表DOI身份；L3或L4特定结果全文审查12篇，其中L4 6篇；其余L2 11篇、L1 17篇。合法全文缓存/复用15份，未读部分不升级证据。
- 官方明确2025JIF达标13篇，其中证据已审且JIF达标11篇。其他期刊年份待核；未达到16L3/8L4目标已明示。
- 执行E1–E9检索及Crossref/OpenAlex单跳追溯，1813条引文关系。检索失败、无关结果、预印本排除均留痕。
- 登记349个实验文件及SHA；读取16份DOCX原始数值；逐张审查87个原生图像视场（包括SEM/OM）。281个预览项目不等于同等数量完成科学判读的显微图；附加截面审查见ADDITIONAL_NATIVE_SECTION_SURVEY.csv。
- 核对六任务60条显示排名及9相标签90条既有排名；HV回归保存数组与显示值一致。未加载模型，未运行SHAP。

## 最重要的源事实纠正
1. C/D原始UXD与OctoberEDS报告存在；不能继续称为未测或缺原始文件，但同一批次/试样对应需登记。
2. SeptemberC1/D1多数为侧面或边缘，不能冒充断口；OctoberCT/DT提供断口候选。
3. A、B高倍图均有韧窝状起伏；B低At不证明纯解理或B2致脆。
4. Fig7图面(c)UTS-high/(d)YS-high与现有caption相反。这里只报告，不改正式图。
5. A前10登记值均值可复现376.770，20值均值378.935；中间层点位来源仍未闭合。C/D不编造SD。
6. July15/22同名视场按日期区分并逐张复核；原始A拼接TIFF导致解码库退出，A/B拼接文件只登记头信息与SHA，不修复/重存，不将派生拼图冒充已解码原图。

## 阅读入口
- `MECHANISM_ALTERNATIVE_TESTS.md`：分环节判断与竞争解释。
- `AD_PRIMARY_EVIDENCE_LEDGER.csv`、`FRACTOGRAPHY_A_B_C_D_REVIEW.md`、`EDS_XRD_BOUNDARY.md`：四组同标准原始证据卡。
- `VERIFIED_PAPERS_30PLUS.csv`、`L3_L4_FIGURE_EXCERPT_LEDGER.csv`、`EXACT_CLAIM_TO_PAPER.csv`：身份、材料/制备/测试状态、量化发现、真实定位与不能支持的推论。
- `FIG7_TASKWISE_RANK_DIRECTION.csv`、`PHASE_GLOBAL_LABELWISE.md`、`SHAP_TO_MECHANISM_EVIDENCE_MAP.md`：排序/方向与实验之间的证据边界。
- `OPEN_GAPS_AND_STOP.md`：未决问题；不是补做实验清单。

## 范围、保密与日志
只新增本审计目录。所有原始实验、冻结模型/候选/SHAP、正式章节、参考文献、图件和PDF均保护；本阶段明确禁止正式编译。版权全文仅保留本地合规缓存，不提交GitHub；GitHub只含研究释义、定位、元数据和用户原图的审阅接触表。

一般项目规则要求交接日志更新，但本次任务书更窄地仅允许新审查目录，因此采用`AUDIT_HANDOFF.md`，不改正式PROJECT_HANDOFF_LOG或仓库管理文件。原工作区本来是dirty master，独立对象库/index发布仅本目录，不能把当前dirty工作区提交。
