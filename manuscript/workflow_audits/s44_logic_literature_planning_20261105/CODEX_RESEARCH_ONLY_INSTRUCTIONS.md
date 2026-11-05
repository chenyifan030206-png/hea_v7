# Codex 4.4 科学数据和文献补查指令（仅研究准备，不修改正式稿）

这是**研究规划**不是正式回填授权。先阅读：
1. \`SECTION_4_4_LOGIC_FIGURE_PLAN.md\`
2. \`SECTION_4_4_LITERATURE_POOL.md\`
3. 写作README分支 \`docs/writing-workflow-s41-polish-20261102\` 的 \`manuscript/WRITING_AND_CODEX_WORKFLOW_README.md\`、read actual skills: \`hea-v7-results-discussion-writing\`, \`hea-v7-literature-discovery\`, \`hea_citation_evidence_gate\`, \`hea_reference_metadata_reconciler\`, \`hea_claim_boundary_reviewer\`, \`hea_data_lookup\`, \`hea_latex_qa\`. 记录NOT_FOUND。
4. 作者批准的 §3.4 源（A–D）；§4.1–4.3 最新作者审阅稿；旧§4.4 七组VC仅作为上游数据定位；PR14/PR16/PR31参考池及其审计。

## 研究工作（按优先顺序）

A. **从冻结计算记录只读提取**75,885的各T1–T5、Pareto等级/五种profile、AD标签，A–D四行/候选ID、200次权重扰动f20/f50/f100、中位rank/IQR。对照原始源和审计摘要；无文件就保留OPEN，不跑新模型/生成新排序/模拟补缺。提供\`S44_SOURCE_RECONCILIATION.csv\`和\`A_D_FROZEN_PROFILE_AND_SENSITIVITY.csv\`。
B. **真实打开Fig8/9**，比对原像素panel顺序、fig8_compmap_coordinates_v7.csv、build_fig8_compmap_cloud_v8.py，核实PCA52%、CLR零值参照处理、A–D坐标与当前7VC标记冲突。只写\`FIG8_9_REDESIGN_REQUIREMENTS.md\`，**不画正式替换图、不修改TeX/源数据**。若作者后续授权绘图，必须全Python非AI制图且实际比较坐标、字体/PNG/SVG/PDF。
C. 在旧PR14池已有候选P44-01..06的基础上，按**具体论点**审查出版社/全文图表/材料条件，查2026 Materials & Design P44-07（10.1016/j.matdes.2026.116097）全文及JIF；有更贴近的 MSEA/Acta/npj 研究可添到候选，但先查前三章、4.1–4.3 DOI、PR14/16/31完全去重。同一研究若支撑独立科学论点可复用，不要为了补数而强塞。JIF2025≥6必须官方来源确认才能计入；L2和L3分别记录，不冒称L4。
D. 形成完整\`SECTION44_CLAIM_TO_SOURCE.csv\`，每段按Fig8a/b/c、profile、Fig9、4.5承接逐条记录：图中观察→真实数字/统计口径→解释→匹配文献，适合**后续作者正文阶段**。关键：Fig8二维坐标只显示成分相对关系；T5不是Pareto优化目标；T3不是实测延伸率；当前七组VC不进入现行A–D论文主线；不将预测高优先级直接称实验成功。
E. 公开交付 GitHub 新隔离Draft PR，文件包括README、旧文献与新文献DOI去重表、L0–L4、官方JIF出处、合法全文图/段位置（不上传版权PDF）、Fig8/9溯源与A–D 200扰动真实性及所有PENDING。此阶段**不撰写4.4正式正文、不修改活动TeX/Bib/PDF、冻结模型/实验/图件、不合并PR**。

验收：将可核数据与暂未核内容分层，给出具体替代文献和必要更改建议；作者先审阅科学逻辑和文献池，另行确认后才开展中文4.4润色、随后独立授权正式回填。
