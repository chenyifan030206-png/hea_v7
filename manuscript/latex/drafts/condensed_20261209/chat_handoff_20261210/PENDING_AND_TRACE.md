# 待核问题与来源索引

## 不可静默修正的事项

1. P1：3.3/3.4完整审定精简正文缺失。已重新查找历史上下文，仍未获得确切全文。保留现行副本，不能把重新撰写的段落冒充原审定文本；已确认要求：Fig.3/完整模型池、交叉验证和选择流程、核心选择公式与解释保留，标准R²/AP/precision/recall/micro/均值SD迁SI；3.4保留T1–T4、T5独立评价、非支配、参考剖面、综合评分、权重扰动和选样工作，详细化学窗口/权重/惩罚迁SI。真实相风险权重0.45/0.35/0.20，扰动惩罚不含常规缺失项或最小相对分数修正。依据现有代码与P1记录。
2. 3.5以作者《优化.docx》最终稿为准，仅保留局部EDS面扫；4.5当前仍讨论线扫。不得擅自恢复被删方法，也不得未经作者同意删除图/分析；标明需协调方法与结果。
3. 4.2：macro AP原文0.752与九标签平均约0.7074不一致，最新稿暂不写macro。核对真实来源，不能用平均显示小数重算覆盖锁定值。Fig.5若FS0与最终OOF统计范围不同，保持原数据及真实口径，不能宣称严格同协议单因素增益。
4. 4.3：图示成分物性排名非完整排名；归因尺度不跨任务比较。逐条重新查原文证据、图文及全部引用，尤其尺寸/刚度抵消、局部组织解释等，不把SHAP当因果。S2.7须再次核对实际SHAP输出/算法及依赖图筛选条件。4.4的CLR零值、PCA、非线性缩放及扰动仅用于显示，最终坐标文件和代码需核对。
5. 4.4：A相兼容性得分与B/C均0.979，称A为较低竞争相风险方向时须联系实际角色选样来源，不将同分写成A风险严格更低。REP内部来源不当作另一个研究路线或新创新。逐剖面稳定性明细待从冻结本地文件提取。
6. P5：B/C组图发表审批、原始TIFF标尺及配准、断口空腔来源、C实际成分/缺陷解释等均沿用现有审计，不能凭图推出确定相/位错/起裂源；不得修改原图。硬度技术重复、单次拉伸、吸收功密度等保持真实口径。只有名义配比是主动设计变量。
7. P1首页真实作者顺序/归属及通讯身份待作者确认，参考WHL(2).pdf仅为机构地址与已知参考通讯信息，不复制作者名单。原PDF和图像本地保存，未经授权不上传。
8. 本次仅存储全文及规划，未编译、未验证全部引用、未生成S6–S14数据，需在后续Codex阶段对真实冻结数据和正式图逐一核验。

## 已定位的来源（路径按基线检查，缺失时先查树/本地冻结资料）

- 4.1–4.2：manuscript/workflow_audits/_ml_manuscript_data_package_v1/（09_OOF_PREDICTION_AND_ERROR_STRUCTURE.csv等）；manuscript/workflow_audits/s4_2_fig5_plotting_layer_alignment_20260609/FIG5A_FEATURE_GAIN_ONLY_V7_SOURCE.csv；现行Fig.4–6 wrapper及source。旧诊断表只用于追溯，不直接混用。
- 4.3：manuscript/workflow_audits/fig6_shap_final_v1_20260609/、s4_3_fig7_source_package_20260610/、s4_3_shap_formal_final_v4_20260609/、s4_3_s4_4_fig8_labelwise_shap_update_20260616/（均在manuscript/workflow_audits/）。24项依赖图的最终表、逐相标签top10及完整特征排序以最终版本为准。
- 4.4：manuscript/latex/figures/fig8/source/build_fig8_compmap_cloud_v8.py；父目录supplementary_data/Data_S5_validation_ranking.csv及SOURCE_TRACE_MAP.csv；原候选表与冻结评分。相风险/AD数据实际来源见SI S3。
- 4.5：manuscript/workflow_audits/s4_5_dbca_author_final_integration_20261209/；local_skills/hea-v7-s45-composition-mechanism/；父目录sections/04_results_discussion.tex。原图标签、位置、引用、数据由这些文件及对应真实源资料确定。
- 规范：manuscript/workflow_audits/condensed_manuscript_plan_20261209/，最新 manuscript/PROJECT_HANDOFF_LOG.md；本目录规则细化用户最新要求，并覆盖旧计划里可迁走Fig.2/3的提议（当前保留所有已有正文图）。

## 审阅稿字符统计（按中文正文近似汉字数，不含章节/状态标题）
4.1约633，4.2约900，4.3约2089，4.4约855。上一窗口给出的字数为预算不是实际统计；不据此要求再删字。审定后统计真实LaTeX主文/SI页数、汉字、段落和图表。
