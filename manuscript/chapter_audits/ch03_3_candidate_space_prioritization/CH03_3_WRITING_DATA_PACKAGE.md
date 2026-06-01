# CH03.3 Writing Data Package

【章节定位】
- Methods 3.3 负责说明 virtual FeCoNiCrAlTi candidate space 的构建、model-output signals 到 validation-priority CAND list 的转换，以及候选角色分配 protocol。它不负责呈现 Results 4.4 的 CAND discovery 结果。

【当前封板状态】
- YELLOW
- 逻辑是否封板：部分封板；方法链合理，但 composition constraints source 需进一步确认。
- 数据是否齐备：部分齐备；scores/ranking/shortlist 可用，candidate-space constraints 和 SI plan 未封板。
- 引用是否齐备：基本齐备；direct multi-objective optimization citation 可选 TODO。
- 图表是否齐备：部分；Fig. 7 v4 prototype 存在但属于 Results 4.4，Table 2 booktabs plan 未确认。
- claim boundary 是否清楚：清楚。
- 是否可进入中文底稿：可进入中文骨架；不建议完整底稿。

【正式写作所需材料】

1. 已具备的数据
   - 文件路径：`reports/feature_optimized_mainline_final_innovation_seal/05_candidate_scores.csv`
   - 用于支撑：score components、warning labels、prioritization traceability。
   - 可写 claim：candidate prioritization protocol uses multiple evidence-role components。
   - 不可写 claim：ranking proves performance。
   - 文件路径：`reports/feature_optimized_mainline_final_innovation_seal/05_candidate_ranking.csv`
   - 用于支撑：full ranking traceability。
   - 可写 claim：ranking artifact exists for SI/Results support。
   - 不可写 claim：global optimum。
   - 文件路径：`reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv`
   - 用于支撑：validation-priority shortlist and experimental roles。
   - 可写 claim：CAND_00006/06220/00595/12941/00002 are shortlisted validation-priority candidates。
   - 不可写 claim：CANDs are experimentally validated。
   - 文件路径：`manuscript/figures/_prototype_redesign_v4/FIG7_V4_DESIGN_NOTE.md`
   - 用于支撑：Fig. 7 placement and CAND-center boundary。
   - 可写 claim：CAND-center is retained as center reference composition in v4 design note。
   - 不可写 claim：CAND-center is screened shortlist candidate。

2. 待补数据或待确认材料
   - 缺什么：candidate-space constraints source/range/step documentation。
   - 影响哪一段：P2。
   - 是否阻碍写作：阻碍完整底稿，不阻碍骨架。
   - 缺什么：SI full candidate pool/ranking details plan。
   - 影响哪一段：P4/P5。
   - 是否阻碍写作：阻碍完整底稿。
   - 缺什么：Table 2 booktabs plan。
   - 影响哪一段：P5 and Results 4.4。
   - 是否阻碍写作：不阻碍 Methods 3.3 骨架，但阻碍 later Results table。
   - 缺什么：Fig. 7 / Table 2 是否严格留在 Results 4.4 的用户确认。
   - 影响哪一段：P5/P6。
   - 是否阻碍写作：部分阻碍。

3. 可用图表
   - 主文图：Methods 3.3 不需要 CAND result figure；可选 protocol schematic 需用户确认。
   - 主文表：Methods 3.3 不建议放 final CAND composition table。
   - SI 图表：full candidate pool / scores / ranking details。
   - 不建议使用的图表：Fig. 7 作为 Methods result figure；Table 2 作为 Methods final CAND table。

4. 可用文献
   - verified citation keys：`Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`, `Lookman2019_ActiveLearning`, `Ling2017_MLMaterialsDesign`, `ZhangLing2018_SmallData`, `Dunn2020_Matbench`, `Gong2023_LaserCladdingOverview`, `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`。
   - 支撑什么 claim：HEA ML screening、prioritized materials design、small-data boundary、laser cladding route transition。
   - TODO 文献：direct multi-objective materials optimization reference if required。
   - 禁止使用的 pending/unresolved：未在 `manuscript/latex/bib/references.bib` 中出现的 key。

5. 逻辑链
   - Methods 3.2 提供 feature-optimized task model outputs。
   - Methods 3.3 定义 constrained virtual FeCoNiCrAlTi candidate space。
   - model outputs 转换为 evidence-role signals。
   - 协同优先级判断结合 benefit/safety/phase/applicability/feasibility。
   - 输出 CAND roles，不输出 optimum alloy。
   - nominal CAND composition 过渡到 Methods 3.4 validation route。

6. 段落功能
   - P1：virtual candidate-space motivation。
   - P2：composition constraints and experimental feasibility。
   - P3：conversion of model outputs into evidence-role signals。
   - P4：collaborative prioritization protocol。
   - P5：CAND role assignment and shortlist boundary。
   - P6：claim-boundary and no-optimum wording。
   - P7：transition to laser cladding validation route in 3.4。

7. 关键句骨架
   - 关键句骨架：本节应说明候选空间构建和优先级协议，而不是展示候选发现结果。
   - 关键句骨架：CAND 输出是 validation-priority compositions，不是 optimum alloys。
   - 关键句骨架：CAND-center 只作为 center reference composition，除非后续 artifact 明确确认其进入 shortlist。

8. claim boundary
   - 允许写：virtual FeCoNiCrAlTi candidate space、constrained composition space、collaborative prioritization protocol、validation-priority CAND compositions、applicability-aware prioritization、phase-compatibility support。
   - 禁止写：optimum alloy、global optimum、best alloy、experimentally validated candidate、coating validation completed、phase fraction prediction、CAND ranking proves performance、nominal composition equals actual coating composition、old C0/C1/C2/C3/R1 candidates。
   - 高风险替代表达：best alloy -> validation-priority candidate；ranked first -> primary validation-priority candidate；center candidate -> center reference composition。

9. 写作前检查清单
   - candidate-space constraints 是否封板：否。
   - SI full ranking plan 是否封板：否。
   - Fig. 7 是否留给 Results 4.4：建议是，待用户确认。
   - Table 2 是否留给 Results 4.4：建议是，待用户确认。
   - old candidate branches 是否排除：是。
   - 是否可写中文骨架：是。
