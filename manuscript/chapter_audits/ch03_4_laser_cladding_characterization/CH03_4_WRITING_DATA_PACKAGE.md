# CH03.4 Writing Data Package

【章节定位】
- Methods 3.4 负责定义 316L 激光熔覆验证路线和表征计划，承接 Methods 3.3 的 validation-priority CAND compositions，并为 Results 4.5-4.7 建立实验数据入口。

【当前封板状态】
- ORANGE
- 逻辑是否封板：部分封板；路线逻辑合理。
- 数据是否齐备：否；指定 current experiment plan 未找到。
- 引用是否齐备：部分；laser cladding 和 L1_2 motivation 有基础文献，具体 EDS/EPMA/XRD/HV 方法文献缺失。
- 图表是否齐备：否；实验矩阵和 characterization role table 仅为审计草案。
- claim boundary 是否清楚：清楚。
- 是否可进入中文底稿：可进入中文骨架；不可进入完整底稿。

【正式写作所需材料】

1. 已具备的数据
   - `05_candidate_shortlist.csv`：提供 CAND nominal compositions。
   - `CH03_3_CAND_ROLE_TABLE_DRAFT.md`：提供候选角色边界。
   - `05_GLOBAL_CLAIM_BOUNDARY_REGISTER.md`：提供 no-validation、no-optimum、nominal-vs-actual 边界。
   - `manuscript/latex/bib/references.bib`：提供 laser cladding、mechanical trade-off、L1_2 motivation 基础文献。

2. 待补数据或待确认材料
   - current experiment plan。
   - 316L substrate information。
   - powder particle size and inventory。
   - powder route and CAND_00006 100 g recipe。
   - single-track matrix。
   - multi-track / double-layer samples。
   - aging treatment plan。
   - EDS/EPMA, XRD, HV/strength-ductility, TEM protocols。
   - dilution-rate boundary。

3. 可用图表
   - 主文图：无已确认；可选 protocol schematic。
   - 主文表：experiment matrix table / characterization role table，待实验计划确认。
   - SI 图表：full process parameters、raw EDS/EPMA、full HV indents、TEM acquisition details。
   - 不建议使用的图表：任何结果图、corrosion/wear、NanoIndent mainline。

4. 可用文献
   - verified citation keys：`Gong2023_LaserCladdingOverview`, `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`, `He2016_PrecipitationHEA`, `Gludovatz2014_CantorToughness`, `Li2016_TRIPHEA`, `Zhang2014_Progress`。
   - 支撑什么 claim：laser cladding route、coating validation context、strength-ductility framing、L1_2 motivation。
   - TODO 文献：direct FeCoNiCrAlTi/L1_2 TEM reference、EDS/EPMA/XRD/HV methods references if required。
   - 禁止使用的 pending/unresolved：未在 references.bib 中出现的 key。

5. 逻辑链
   - CAND nominal compositions 需要实验路线。
   - 316L 是验证载体，不是创新点。
   - powder route 实现 nominal composition。
   - single-track/multi-track 生成 coating specimens。
   - EDS/EPMA + dilution 定义 actual composition。
   - XRD/HV/strength-ductility/TEM 分别支撑 Results 4.5-4.7。

6. 段落功能
   - P1：validation-route motivation。
   - P2：316L substrate and route boundary。
   - P3：powder route and nominal composition。
   - P4：single-track matrix。
   - P5：multi-track/double-layer route。
   - P6：aging treatment。
   - P7：EDS/EPMA + dilution。
   - P8：XRD + mechanical characterization。
   - P9：TEM-based L1_2 verification transition。

7. 关键句骨架
   - 关键句骨架：本节应把 CAND nominal compositions 转化为 planned 316L laser cladding validation route。
   - 关键句骨架：nominal powder composition 不等于 actual coating composition，后者需要 EDS/EPMA 和 dilution analysis。
   - 关键句骨架：L1_2 只能作为 TEM-based verification target，不能在实验前写成 proof。

8. claim boundary
   - 允许写：316L laser cladding validation route、nominal powder composition、actual coating composition to be verified、phase constitution to be examined、mechanical response to be evaluated、TEM-based L1_2 verification。
   - 禁止写：coating validation completed、nominal equals actual、L1_2 proof、phase fraction prediction、corrosion/wear current mainline、NanoIndent mainline、CAND experimentally validated。

9. 写作前检查清单
   - current experiment plan 是否找到：否。
   - powder route 是否确认：否。
   - process matrix 是否确认：否。
   - characterization protocols 是否确认：否。
   - 是否可写中文骨架：是。
   - 是否可写完整中文底稿：否。
