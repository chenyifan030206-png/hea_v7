# CH03.1 Writing Data Package

【章节定位】
- Methods 3.1 负责把 Section 2 的 conceptual signal roles 落到 data foundation、task labels 和 task-role mapping，不进入 feature optimization、model training、candidate scoring 或实验验证。

【当前封板状态】
- YELLOW
- 逻辑是否封板：部分封板。
- 数据是否齐备：部分齐备；release inventory/QA 需要 SI 计划。
- 引用是否齐备：基本齐备。
- 图表是否齐备：部分；task-role table 未最终确认。
- claim boundary 是否清楚：清楚。
- 是否可进入中文底稿：可进入中文骨架；完整底稿暂缓。

【正式写作所需材料】

1. 已具备的数据
   - 文件路径：`02_final_model_composition.csv`
   - 用于支撑：HV regression、HV-high、YS-high、UTS-high、EL-good、phase-risk/support 的任务存在和角色。
   - 可写 claim：task-role design supports screening-level signals。
   - 不可写 claim：task labels equal experimental validation。
   - 文件路径：`CH03_1_TASK_ROLE_TABLE_DRAFT.md`
   - 用于支撑：task-role table 草案。
   - 不可写 claim：任务输出直接证明涂层性能。

2. 待补数据或待确认材料
   - 缺什么：release statistics、thresholds、positive ratios、duplicate QA、phase-label QA 的 SI placement。
   - 影响哪一段：P2/P4/P5。
   - 是否阻碍写作：阻碍完整底稿。
   - 缺什么：task-role table 是否主文。
   - 影响哪一段：P3。
   - 是否阻碍写作：部分阻碍。

3. 可用图表
   - 主文图：可选 Fig. 2 或 task-role table。
   - 主文表：task-role table，待决定是否复用 Table 1。
   - SI 图表：full label/task counts、threshold QA、duplicate QA、phase-label QA。
   - 不建议使用的图表：performance metrics、SHAP plots、CAND ranking、experimental validation figures。

4. 可用文献
   - verified citation keys：`Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`, `Dunn2020_Matbench`, `ZhangLing2018_SmallData`, `Lookman2019_ActiveLearning`, `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`, `Huang2019_PhasePredictionHEA`, `Guo2011_VEC`, `Zhang2008_SolidSolutionHEA`, `Troparevsky2015_SinglePhaseCriteria`。
   - 支撑什么 claim：data/descriptor construction、small-data boundary、HEA ML screening、phase-compatibility context。
   - TODO 文献：更具体 task-role design citation if required。
   - 禁止使用的 pending/unresolved：未验证 key。

5. 逻辑链
   - Section 2 定义信号角色。
   - Methods 3.1 说明数据基础和 label harmonization。
   - 任务按证据角色区分。
   - phase-support 只承担相兼容性支持。
   - applicability-domain 与 claim-boundary 控制过度外推。
   - 过渡到 Methods 3.2 feature-optimized modeling。

6. 段落功能
   - P1：curated data foundation motivation。
   - P2：record harmonization / label availability。
   - P3：task-role mapping。
   - P4：phase-support / phase-risk role。
   - P5：applicability-domain and claim-boundary handling。
   - P6：transition to feature-optimized modeling。

7. 关键句骨架
   - 关键句骨架：本节应说明数据基础如何把 Section 2 的信号角色落实为可建模任务。
   - 关键句骨架：各任务标签只提供筛选层级证据，不等同于涂层实验验证。
   - 关键句骨架：phase-support 只能写作相兼容性支持，不能写作相分数预测。

8. claim boundary
   - 允许写：curated data foundation、task-role design、screening-level label support、phase-compatibility support、applicability-domain control。
   - 禁止写：data prove coating performance、task labels equal experimental validation、phase fraction prediction、complete generalization、optimum alloy。
   - 高风险替代表达：failed gate -> applicability-domain indicator；poor generalization -> claim-boundary evidence。

9. 写作前检查清单
   - release statistics 是否放 SI/Results 4.1：待确认。
   - task-role table 是否主文：待确认。
   - `reports/task_deployment_role_policy.csv` 是否覆盖 final composition：否，不能覆盖。
   - 是否可写中文骨架：是。
