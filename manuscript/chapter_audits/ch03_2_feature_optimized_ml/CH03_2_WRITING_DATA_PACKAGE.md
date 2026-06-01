# CH03.2 Writing Data Package

【章节定位】
- Methods 3.2 负责说明 task-role datasets 如何转化为 feature-optimized task models，包括 descriptor groups、task-specific feature optimization、model implementation、validation/evaluation protocol 和 output artifacts。

【当前封板状态】
- YELLOW
- 逻辑是否封板：部分封板。
- 数据是否齐备：部分齐备；SI implementation tables 未完成。
- 引用是否齐备：基本齐备。
- 图表是否齐备：部分；Fig. 3 未确认。
- claim boundary 是否清楚：清楚。
- 是否可进入中文底稿：可进入中文骨架；完整底稿暂缓。

【正式写作所需材料】

1. 已具备的数据
   - 文件路径：`02_final_model_composition.csv`
   - 用于支撑：task-specific feature subset and model mapping。
   - 可写 claim：feature-optimized task models were implemented。
   - 不可写 claim：detailed model superiority 或 coating validation。
   - 文件路径：`03_performance_synthesis.csv`
   - 用于支撑：performance assessment artifact availability。
   - 可写 claim：assessment artifacts were generated。
   - 不可写 claim：Methods 3.2 中报告详细性能结果。
   - 文件路径：`reports/derived_shap_for_manuscript_v1/PHYSICS_SANITY_AUDIT.md`
   - 用于支撑：later Results 4.3 planning。
   - 可写 claim：SHAP physics sanity supports later descriptor interpretation planning。
   - 不可写 claim：SHAP proves mechanism。

2. 待补数据或待确认材料
   - 缺什么：selected features SI table。
   - 影响哪一段：P3。
   - 是否阻碍写作：阻碍完整底稿。
   - 缺什么：hyperparameters/model families/evaluation setup SI table。
   - 影响哪一段：P4。
   - 是否阻碍写作：阻碍完整底稿。
   - 缺什么：OOF paths and SHAP provenance SI table。
   - 影响哪一段：P5/P6。
   - 是否阻碍写作：部分阻碍。
   - 缺什么：Fig. 3 main text/SI decision。
   - 影响哪一段：P1-P4。
   - 是否阻碍写作：部分阻碍。

3. 可用图表
   - 主文图：Fig. 3 descriptor hierarchy + feature optimization workflow，待确认。
   - 主文表：compact model implementation table，待确认。
   - SI 图表：selected features、hyperparameters、model families、OOF paths、SHAP provenance。
   - 不建议使用的图表：Fig. 5 detailed performance、Fig. 6 SHAP interpretation、Fig. 7 CAND、experimental validation figures。

4. 可用文献
   - verified citation keys：`Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`, `ZhangLing2018_SmallData`, `Lookman2019_ActiveLearning`, `Dunn2020_Matbench`, `Pedregosa2011_Scikit`, `Lundberg2017_SHAP`, `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`。
   - 支撑什么 claim：descriptor-based ML、small-data validation discipline、benchmark/evaluation、SHAP method、HEA ML context。
   - TODO 文献：direct feature-selection protocol reference if required。
   - 禁止使用的 pending/unresolved：未验证 key。

5. 逻辑链
   - task-role datasets 需要 descriptor representation。
   - descriptor groups 连接 composition/physical/thermo/FeCoNiCrAlTi-specific/context information。
   - feature optimization 是 task-specific method，不是机制发现。
   - model implementation 需要 leakage-controlled evaluation。
   - OOF/performance synthesis 是 Results 4.2 输入。
   - SHAP/descriptor outputs 是 Results 4.3 输入。
   - 过渡到 Methods 3.3 candidate-space prioritization。

6. 段落功能
   - P1：descriptor representation motivation。
   - P2：descriptor groups and feature matrix structure。
   - P3：task-specific feature optimization。
   - P4：model implementation and validation protocol。
   - P5：performance synthesis / OOF artifact as assessment input。
   - P6：descriptor/SHAP output generation and boundary。
   - P7：transition to candidate-space prioritization。

7. 关键句骨架
   - 关键句骨架：本节应说明特征优化如何服务不同 task-role model 的实现，而不是证明材料机制。
   - 关键句骨架：OOF 和 performance synthesis 是后续 Results 4.2 的评估输入，在 Methods 3.2 中只作 artifact 说明。
   - 关键句骨架：SHAP provenance 可说明 no-retraining artifact，但物理解释应留到 Results 4.3。

8. claim boundary
   - 允许写：feature-optimized task models、task-specific feature selection、descriptor-group representation、leakage-controlled evaluation、OOF prediction artifact、descriptor-level model-behavior output。
   - 禁止写：feature selection proves mechanism、SHAP proves mechanism、model performance proves coating validation、universal generalization、optimum alloy、CAND ranking in Methods 3.2。
   - 高风险替代表达：feature proves mechanism -> descriptor-level model-behavior consistency；SHAP mechanism -> SHAP physics sanity planning。

9. 写作前检查清单
   - Fig. 3 是否封板：否。
   - SI selected features 是否完成：否。
   - SI hyperparameters/model families 是否完成：否。
   - SI OOF/SHAP provenance 是否完成：否。
   - PHYSICS_SANITY_AUDIT 是否存在：是。
   - 是否可写中文骨架：是。
