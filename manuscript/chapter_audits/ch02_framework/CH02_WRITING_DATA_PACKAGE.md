# CH02 Writing Data Package

【章节定位】
- Section 2 是 Framework_v2_final 的概念核心，解释为什么 FeCoNiCrAlTi 候选发现采用多目标协同优先级判断，而不是单一性能最大化。

【当前封板状态】
- YELLOW
- 逻辑是否封板：部分封板；概念链合理。
- 数据是否齐备：基本齐备；只作框架支撑，不报告结果。
- 引用是否齐备：部分齐备；paragraph-level citation map 缺失。
- 图表是否齐备：否；Fig. 1 和 Table 1 未最终确认。
- claim boundary 是否清楚：清楚。
- 是否可进入中文底稿：可进入中文骨架；不建议完整底稿。

【正式写作所需材料】

1. 已具备的数据
   - 文件路径：`reports/feature_optimized_mainline_final_innovation_seal/99_final_innovation_seal_report.md`
   - 用于支撑：final innovation seal 主线、warning/claim-boundary 角色。
   - 可写 claim：framework 使用 claim-boundary evidence 约束筛选解释。
   - 不可写 claim：warning label 是 failure label。
   - 文件路径：`02_final_model_composition.csv`
   - 用于支撑：多任务信号存在。
   - 不可写 claim：模型指标细节或实验验证。
   - 文件路径：`05_candidate_shortlist.csv`
   - 用于支撑：CAND route availability。
   - 不可写 claim：CAND 是 optimum alloy。

2. 待补数据或待确认材料
   - 缺什么：Fig. 1 final artwork/caption。
   - 影响哪一段：P1-P7。
   - 是否阻碍写作：阻碍完整底稿。
   - 缺什么：Table 1 main text or SI decision。
   - 影响哪一段：P3/P7。
   - 是否阻碍写作：部分阻碍。

3. 可用图表
   - 主文图：Fig. 1，待最终确认。
   - 主文表：Table 1 compact signal-role mapping，待用户确认。
   - SI 图表：完整 signal/task/evidence mapping。
   - 不建议使用的图表：Fig. 5、Fig. 6、Fig. 7、Table 2。

4. 可用文献
   - verified citation keys：`Lookman2019_ActiveLearning`, `Ling2017_MLMaterialsDesign`, `Dunn2020_Matbench`, `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`, `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Huang2019_PhasePredictionHEA`, `Troparevsky2015_SinglePhaseCriteria`, `Gong2023_LaserCladdingOverview`。
   - 支撑什么 claim：multi-signal prioritization、descriptor basis、phase-compatibility context、validation route。
   - TODO 文献：direct multi-objective materials optimization if required。
   - 禁止使用的 pending/unresolved：未验证 key。

5. 逻辑链
   - 单一性能最大化不足。
   - curated data foundation 提供 task-role basis。
   - hardness/strength/ductility/phase/applicability 分别承担不同证据角色。
   - 协同优先级判断按证据角色组合信号。
   - CAND 是 validation-priority route output。
   - QA layer 提供 claim-boundary evidence。

6. 段落功能
   - P1：说明 single-property maximization 不足。
   - P2：定义 knowledge-guided data foundation。
   - P3：定义 multi-task signal roles。
   - P4：说明 collaborative prioritization by evidence role。
   - P5：连接 validation-priority CAND route。
   - P6：说明 QA and claim-boundary layer。
   - P7：用 Fig. 1/Table 1 收束。

7. 关键句骨架
   - 关键句骨架：本节应强调 FeCoNiCrAlTi 候选筛选不是单一硬度或强度最大化。
   - 关键句骨架：多任务信号应按证据角色参与适用域感知的协同优先级判断。
   - 关键句骨架：CAND 输出是验证优先候选成分，而不是全局最优合金。

8. claim boundary
   - 允许写：适用域感知的协同优先级判断、claim-boundary evidence、applicability-domain indicators、phase-compatibility support。
   - 禁止写：warning-labeled prioritization 作为主文术语、optimum alloy、phase fraction prediction、completed validation。
   - 高风险替代表达：warning-labeled prioritization -> 内部用语；主文用“适用域感知的协同优先级判断”。

9. 写作前检查清单
   - Fig. 1 是否封板：否。
   - Table 1 是否封板：否。
   - 是否避免 Methods/Results overlap：是。
   - 是否可写中文骨架：是。
