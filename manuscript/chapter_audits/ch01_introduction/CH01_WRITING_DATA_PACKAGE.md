# CH01 Writing Data Package

【章节定位】
- Introduction 负责建立工程验证场景、HEA/MPEA 设计挑战、FeCoNiCrAlTi 成分空间复杂性、trial-and-error 与单目标 ML 的不足，并引出 Framework_v2_final 与 316L 激光熔覆验证路线。

【当前封板状态】
- YELLOW
- 逻辑是否封板：部分封板；主线合理，但 Fig. 1 和 citation map 未封板。
- 数据是否齐备：部分齐备；CAND 只可作为框架输出动机，不作结果。
- 引用是否齐备：部分齐备；基础 HEA/ML/laser cladding 文献可用，direct FeCoNiCrAlTi/L1_2 文献 TODO。
- 图表是否齐备：否；Fig. 1 final artwork/caption 缺失。
- claim boundary 是否清楚：清楚。
- 是否可进入中文底稿：可进入中文骨架；不建议完整底稿。

【正式写作所需材料】

1. 已具备的数据
   - 文件路径：`manuscript/latex/planning/00_full_manuscript_logic_plan.tex`
   - 用于支撑：Framework_v2_final、章节逻辑、CAND 输出类型。
   - 可写 claim：本研究提出面向验证优先级的多目标协同筛选框架。
   - 不可写 claim：CAND 已为 optimum alloy 或已完成涂层验证。
   - 文件路径：`manuscript/latex/bib/references.bib`
   - 用于支撑：HEA/MPEA 背景、ML-assisted design、laser cladding route。
   - 可写 claim：laser cladding 是相关验证路线。
   - 不可写 claim：本项目 coating validation 已完成。

2. 待补数据或待确认材料
   - 缺什么：Fig. 1 final artwork/caption。
   - 影响哪一段：P5/P6。
   - 是否阻碍写作：阻碍完整底稿，不阻碍骨架。
   - 缺什么：paragraph-level citation map。
   - 影响哪一段：P1-P6。
   - 是否阻碍写作：阻碍 prose seal。
   - 缺什么：direct FeCoNiCrAlTi/L1_2 references。
   - 影响哪一段：P6。
   - 是否阻碍写作：若写系统特异 L1_2 motivation，则阻碍。

3. 可用图表
   - 主文图：Fig. 1，待最终图文。
   - 主文表：无。
   - SI 图表：无必要。
   - 不建议使用的图表：Fig. 5、Fig. 6、Fig. 7、Table 2、实验验证图。

4. 可用文献
   - verified citation keys：`Yeh2004_HEA`, `Cantor2004_Equiatomic`, `Miracle2017_CriticalReview`, `George2019_NatRev`, `Tsai2014_Review`, `Zhang2014_Progress`, `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`, `Dunn2020_Matbench`, `ZhangLing2018_SmallData`, `Ling2017_MLMaterialsDesign`, `Lookman2019_ActiveLearning`, `Gong2023_LaserCladdingOverview`, `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`, `He2016_PrecipitationHEA`。
   - 支撑什么 claim：HEA 背景、ML 辅助筛选、small-data boundary、laser cladding route、precipitation motivation。
   - TODO 文献：direct FeCoNiCrAlTi / CoCrFeNi-Al-Ti / L1_2 references。
   - 禁止使用的 pending/unresolved：未在 references.bib 出现的 key。

5. 逻辑链
   - 工程验证需要可执行路线。
   - FeCoNiCrAlTi 成分空间具有 phase compatibility 与 property balance 复杂性。
   - trial-and-error 与 single-objective ML 不足。
   - Framework_v2_final 用多目标协同筛选组织信号。
   - 输出是 validation-priority CAND compositions。
   - 316L laser cladding 是 planned validation route。

6. 段落功能
   - P1：工程验证场景和 316L laser cladding carrier。
   - P2：HEA/MPEA 潜力与 FeCoNiCrAlTi 复杂性。
   - P3：trial-and-error 与 ML-assisted HEA design。
   - P4：single-objective limitation 与 strength-ductility / phase compatibility need。
   - P5：提出 multi-objective collaborative screening framework。
   - P6：validation-priority CAND 和 316L validation route。

7. 关键句骨架
   - 关键句骨架：本章应将 316L 激光熔覆定位为验证载体，而不是主创新来源。
   - 关键句骨架：FeCoNiCrAlTi 候选设计需要同时考虑硬度/强度信号、塑性安全、相兼容性和适用域边界。
   - 关键句骨架：本文输出的是验证优先候选成分，而不是最终最佳合金。

8. claim boundary
   - 允许写：多目标协同筛选、验证优先候选成分、316L 激光熔覆验证路线、相兼容性支持。
   - 禁止写：optimum alloy、completed coating validation、phase fraction prediction、SHAP proves mechanism、L1_2 proof。
   - 高风险替代表达：best alloy -> validation-priority CAND；validated coating -> planned validation route。

9. 写作前检查清单
   - Fig. 1 是否封板：否。
   - citation map 是否封板：否。
   - direct L1_2 reference 是否补齐：否。
   - claim boundary 是否可执行：是。
   - 后续中文底稿条件：只满足骨架，不满足完整底稿。
