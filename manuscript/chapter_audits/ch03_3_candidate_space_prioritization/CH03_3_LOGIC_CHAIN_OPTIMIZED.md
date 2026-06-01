# CH03.3 Logic Chain Optimized

【章节功能】
- Methods 3.3 负责用 constrained search-space logic 说明 virtual FeCoNiCrAlTi candidate space、collaborative prioritization 和 CAND role assignment。

【本节解决什么问题】
- 解决 3.2 的 model outputs 如何进入 constrained composition space，并转化为 validation-priority CAND route。

【为什么前一节还不够】
- 3.2 只说明模型实现和输出 artifact，不定义候选空间、分数整合、实验角色或 shortlist boundary。
- 模型输出本身不能等同于候选发现结论。

【本研究在本节的响应】
- 定义 virtual FeCoNiCrAlTi candidate space 和 composition constraints。
- 将 hardness/strength benefit、ductility safety、phase-compatibility support、applicability-domain indicators 和 feasibility 组合为协同优先级判断。
- 将 CAND 分为 primary、near-neighbor、perturbation、boundary 和 center reference roles。
- `CAND-center` 写为 center reference composition，除非 artifact 确认其为 shortlist candidate。

【需要哪些数据/图表支撑】
- `05_candidate_scores.csv`。
- `05_candidate_ranking.csv`。
- `05_candidate_shortlist.csv`。
- candidate-space constraints SI table。
- Fig. 7 / Table 2 later Results 4.4 assets。

【允许推出的 claim】
- 本节可定义 validation-priority prioritization protocol。
- 本节可说明 CAND roles and nominal compositions as planned validation priorities。
- 本节可说明 applicability-aware prioritization。

【不能推出的 claim】
- optimum alloy。
- global optimum。
- CAND ranking proves performance。
- experimentally validated candidate。
- nominal composition equals actual coating composition。
- Fig. 7/Table 2 作为 Methods 结果。

【与上一节的衔接】
- 接 3.2 的 feature-optimized task model outputs。

【与下一节的衔接】
- Methods 3.4 接收 nominal validation-priority compositions，定义 laser cladding and characterization route。

【关键句骨架】
- 关键句骨架：本节应说明候选空间和优先级协议，而不是展示候选发现结果。
- 关键句骨架：CAND-center 应作为中心参考成分处理，不应误写为筛选候选。

【写作风格提醒】
- Fig. 7 和 Table 2 留给 Results 4.4。
- full scores/ranking 放 SI。
- 不使用 old C0/C1/C2/C3/R1 或 final_v3。
