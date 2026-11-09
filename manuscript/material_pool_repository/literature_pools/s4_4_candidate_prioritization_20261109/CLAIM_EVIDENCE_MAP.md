# Section 4.4 — paragraph claims × literature evidence (initial review)

**Writing principle:** Begin with a concrete scientific finding, then cite suitable literature. Use the “作者等 + 具体合金 / 方法 + 实际发现” pattern for a distinctive single study only. Avoid seven consecutive “某某等研究了……” sentences. Citations should support the claim, not decorate it.

## Proposed claim chain

| Paragraph | Core argument (suitable summary sentence) | Primary references | Evidence from this project | Next-paragraph trigger |
|---|---|---|---|---|
| P1 | **性能目标之间的竞争及设计可行性要求，使虚拟成分筛选同时保留多目标响应、筛选边界和实验代表性。** | Khatamsaz2023; Wen2025 | Six frozen surrogate tasks, mapped T1–T5 | How are candidate responses distributed? |
| P2 | **六元原子分数受定和约束，候选成分的邻近关系应通过相对成分信息进行描述。** | Aitchison1982; Greenacre2021 | Figure 8(a) clr/display coordinate source; 75,885 frozen candidate records | Why is average response not enough? |
| P3 | **同一 Pareto 前沿可以保留强度收益、延性安全与相兼容性之间不同取舍的组合。** | Liao2026 (if full-text review passes; alternatively prior method citation, without unnecessary duplication) | Figure 8(b), rank 0/1/2, T1–T4 | What about training-domain support? |
| P4 | **较高的模型筛选响应不自动意味着候选具有充分的适用域支持。** | Schultz2025 | Figure 8(c), near-domain/OOD and T5 | How to pick experiments from the front? |
| P5 | **验证成分应体现可对照的预测差异与成分邻近关系，而不是仅从高分区集中取样。** | Wen2025 if needed; project frozen registry is primary evidence | Five reference profiles; A–D selection; no new factual paper citations necessary for A–D scoring | Which pairwise evidence supports selected roles? |
| P6 | **B/C是1 at.% Fe→Co的局部响应对照；A/D提供不同延性安全和相兼容性权衡并延伸至域外位置。** | The current project's source dataset/figures, not external literature for its own scores | Figure 9 / A–D T1–T5 score matrix | Next section: measured coating composition, phases, mechanical response |

## Paper cards: exact contributions and intended use

### 1. Wen et al. (2025) — Wen2025_RHEAMultiObjectiveExperimental
- **关键结论（可概括到正文）：** 多目标合金筛选需要将预测与有代表性的实验选样及反馈联系起来。
- **文献内对应的具体研究和结果：** 结合机器学习、遗传搜索、聚类与实验设计；经过六轮反馈共制备表征24种难熔HEA，4种表现出较好的高温屈服强度和室温塑性组合。
- **用途：** P1/P5；总结性论点引用；需要具体案例时用Wen等+合金体系+方法+结果。
- **不应据此推导：** 难熔HEA的高温强度/室温塑性不能等同于本研究激光熔覆室温拉伸。
- **可核验来源：** [Publisher](https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2023.11.026)；DOI: 10.1016/j.eng.2023.11.026；核查层级：`publisher_full_html_checked`；门槛：`NEEDS_CODEX_FULL_REVIEW`。

### 2. Khatamsaz et al. (2023) — Khatamsaz2023_ConstrainedMOBO
- **关键结论（可概括到正文）：** 多目标材料设计需要同时检验候选的性能收益和可行性约束。
- **文献内对应的具体研究和结果：** 研究利用主动学习判别设计约束边界，并结合贝叶斯优化处理合金设计中多目标与约束。
- **用途：** P1/P5；一般性论点后引用。
- **不应据此推导：** 不得声称本研究采用该文贝叶斯优化或主动学习算法。
- **可核验来源：** [Publisher](https://www.nature.com/articles/s41524-023-01006-7)；DOI: 10.1038/s41524-023-01006-7；核查层级：`publisher_abstract_checked`；门槛：`NEEDS_CODEX_CLAIM_AUDIT`。

### 3. Aitchison (1982) — Aitchison1982_CompositionalData
- **关键结论（可概括到正文）：** 固定总和的元素原子分数组成受单纯形约束，适合用相对比例坐标讨论。
- **文献内对应的具体研究和结果：** 建立成分数据统计建模框架，强调单纯形上比例信息与传统无约束变量的差异；正式主文页码139–160。
- **用途：** P2；与Greenacre合并支撑一个方法结论。
- **不应据此推导：** 不能据文献推定本项目二维投影实际计算代码的变换与缩放参数。
- **可核验来源：** [Publisher](https://academic.oup.com/jrsssb/article/44/2/139/7027742)；DOI: 10.1111/j.2517-6161.1982.tb01195.x；核查层级：`publisher_abstract_bibliography_checked`；门槛：`NEEDS_CODEX_METHOD_CHECK`。

### 4. Greenacre (2021) — Greenacre2021_CompositionalData
- **关键结论（可概括到正文）：** 定和成分应优先解释元素间相对比例关系而非无约束绝对坐标。
- **文献内对应的具体研究和结果：** 综述成分数据含比例信息且受总和约束的统计特征，并讨论相关变换方法。
- **用途：** P2；与Aitchison作为同一方法句的参考。
- **不应据此推导：** 不能直接把图上邻近推断为相组成或力学性能的因果关系。
- **可核验来源：** [Publisher](https://www.annualreviews.org/content/journals/10.1146/annurev-statistics-042720-124436)；DOI: 10.1146/annurev-statistics-042720-124436；核查层级：`publisher_abstract_checked`；门槛：`NEEDS_CODEX_METHOD_CHECK`。

### 5. Schultz et al. (2025) — Schultz2025_ApplicabilityDomain
- **关键结论（可概括到正文）：** 模型给出的高响应与样本是否处于可信特征覆盖范围是两个需要分别评价的问题。
- **文献内对应的具体研究和结果：** 提出通用适用域识别方法，并在多个材料预测任务与模型上检验域内/域外划分的可用性。
- **用途：** P4；一般性方法结论后引用。
- **不应据此推导：** 不得声称本研究T5采用Schultz具体算法；不得把T5写为定量预测误差或概率。
- **可核验来源：** [Publisher](https://www.nature.com/articles/s41524-025-01573-x)；DOI: 10.1038/s41524-025-01573-x；核查层级：`publisher_full_html_checked`；门槛：`NEEDS_CODEX_CLAIM_AUDIT`。

### 6. Liao et al. (2026) — Liao2026_TransitionHEAMultiobjective
- **关键结论（可概括到正文）：** 强度与塑性多目标优化应保留不同权衡位置的候选，不能用单一分数取代Pareto结构。
- **文献内对应的具体研究和结果：** 摘要确认采用机器学习、SHAP与NSGA-II优化抗拉强度和延伸率；报道优化成分强度与延伸率组合，实验细节尚待全文核对。
- **用途：** P3；支持总结性多目标论点；具体性能数值经全文核实后才可写。
- **不应据此推导：** 不得声称本研究采用NSGA-II；不得写两种实验合金已验证等未完成全文复核信息。
- **可核验来源：** [Publisher](https://www.sciencedirect.com/science/article/pii/S0925838826011795)；DOI: 10.1016/j.jallcom.2026.187111；核查层级：`publisher_abstract_checked`；门槛：`NEEDS_CODEX_FULL_TEXT_CHECK`。

### 7. Cao et al. (2025) — Cao2025_HEADS_Multiobjective
- **关键结论（可概括到正文）：** 多目标合金设计可将相响应预测与力学模型耦合为不同层级的计算证据。
- **文献内对应的具体研究和结果：** 研究提出机器学习、分子动力学模拟与多目标优化组合的计算框架。
- **用途：** 备用P1/P3；仅在确有新增证据缺口时采用。
- **不应据此推导：** MD拉伸模拟不是实验实测；也不能替代本项目激光熔覆验证。
- **可核验来源：** [Publisher](https://pubs.acs.org/doi/10.1021/acs.jctc.5c00143)；DOI: 10.1021/acs.jctc.5c00143；核查层级：`publisher_abstract_checked`；门槛：`BACKUP_ONLY`。


## Source-to-claim safeguards

- A–D's Pareto ranks/T1–T5 and B/C local perturbation are **current project data**, not discoveries reported by these cited papers.
- None of the cited outside optimization methods (Bayesian optimization, genetic search, NSGA-II, molecular dynamics) can be attributed to the present project's computation unless the actual source scripts establish it.
- Distinguish introductory generalization (“designs benefit from multiple criteria”) from a single paper's verified result (e.g. Wen 24 compositions / six loops).
- Liao 2026 is currently publisher **abstract-checked** only. Avoid claims about numbers of experimentally tested alloys, exact conditions, or mechanisms pending full-text study.
- Aitchison 1982 formally lists pages 139–160 in the publisher record; the existing BibTeX's 139–177 needs a separate publisher-consistent correction proposal.
