# R03 SI 规划（待最终整合审核）

基线：V3 原 SI 三节，S1 描述符与特征选择、S2 模型评价、S3 成分筛选；原 S1 图、S1–S26 公式和 S1–S6 表均保留。SI_PROPOSED_COMPLETE.tex 是依据现有 SI 加入三块内容的完整候选稿，不是活动 SI；增量文件是后续统一集成的优先输入，避免覆盖 R04/R05/R06 其他新增材料。

| 对应方法 | 原 SI 现状 | 本轮计划 |
|---|---|---|
| 2.2 | S2 已载九类非互斥标签、未知值处理和阈值 | 保留，不重复；Table 1 在正文 |
| 2.3 | S1 已有186/180/179字段、物性表、热力学缺失处理、代理变量、加工测试编码、Spearman、ExtraTrees 80棵树、GA-style预算及随机种子 | 保留；额外复核完整描述符清单在 Data_S2/Data_S3，不迁移图2或新增未经核实计算 |
| 2.4 | S2 有双种子评价、AP、micro AP、模型族敏感性，但未完整列出八种二分类和六种多标签基础分类器 | 在原 Model-family sensitivity check 前插入 S2_candidate_models.tex；不新增模型训练 |
| 2.5 | S3 已有化学窗口、D的34/6、T5聚合、预警、惩罚、扰动及排序；未见完整支配关系和常规评分全部符号说明 | 在 Weight perturbation and ranking stability 前插入 S3_pareto_definition.tex；明确四目标、原式及符号；常规和扰动评分保持不同，不重算 |
| 2.6 | 现有 V3 SI 不含机械性能计算节 | 建议新增 S4（S4_mechanical_calculations.tex），仅恢复原主文硬度统计及工程应力增量、相对增幅、积分定义，不添加实验值；原S1–S26编号不变（新增S27–S28待编译核对） |

## 数据索引及待核
原 Data_S1–S18 文件完整保留（S6含两文件），补充数据文件不等于 SI 图表；后续 R04/R05/R06 需要时统一编制 Data 索引，不擅自补图。Data_S15 为力学性能、Data_S16 为 EDS、Data_S17 为描述符、Data_S18 为拉伸响应分析。EDS 热图稳健偏差参数、物理位置/单位对应仍待原始记录核验；不自行认定 z-score/MAD 或填入公式。Fig.4 相数据及 Fig.6(d) macro 历史待核项继续保留。现有 SI 硬编码 externaldocument 路径为 V3 构建目录，最终 R08/R09 必须统一 main/SI jobname 并双向重编译。新增 SI 内部符号和 cross-reference 需要编译验证。S4新增符号 eta_post 只是对原有百分数公式的命名，非新增指标。
