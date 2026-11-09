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


## Codex dated audit addendum — 2026-11-09

The seven initial cards above are preserved as intake history. The row-level Codex audit and cards below supersede their evidence status, not the protected manuscript. Wen uses compression, Cao targets EM/UTS, Schultz/Gao already occur in local Section2.

### 1. Wen2025_RHEAMultiObjectiveExperimental

- **DOI**：10.1016/j.eng.2023.11.026
- **核实状态**：full_text_checked
- **独立关键论点**：不同 Pareto 权衡位置可通过聚类选取代表成分进入实验，而不只取最大单目标预测值。
- **材料/工艺/方法**：难熔合金；电弧熔炼。两个独立 SVR 任务、EI、NSGA-II 与 K-means；六轮每轮四组，共24组合金。室温与高温均采用圆柱压缩试样。
- **结果和证据位置**：Sec.2; Sec.3.2/3.3; Fig.1c, Fig.3; Sec.4.1 Fig.4/Table1：新前沿由E24/E19/E17/E21构成；高温YS范围714–1061 MPa，室温压缩断裂应变17.2–50%。
- **适用段落与引用方式**：P1/P5；优先支持 P5 代表性选样；具体案例用 Wen等+难熔合金+聚类+六轮24组；不复述 Introduction 的 Wen2019 七轮硬度设计。
- **不能支持的推论**：压缩断裂应变不是拉伸延伸率；不支持激光熔覆、四组A–D实测性能、本项目采用主动学习或NSGA-II。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2023.11.026

### 2. Khatamsaz2023_ConstrainedMOBO

- **DOI**：10.1038/s41524-023-01006-7
- **核实状态**：full_text_checked
- **独立关键论点**：可行域边界和多目标 Pareto 权衡应分开评价；满足约束的前沿仍有多种成分选择。
- **材料/工艺/方法**：Mo–Nb–Ti–V–W；DFT/力学模型与CALPHAD约束；GPC熵学习、GPR和EHVI；非新制备实验。
- **结果和证据位置**：Deployment of framework, Fig.2; Fig.4/Table2：约700次查询、21个满足约束的Pareto成分；高强侧富W，延性指标侧富Nb。
- **适用段落与引用方式**：P1/P3；P3 作为有约束权衡的具体计算案例；不要在P1和P3重复同一句方法概括。
- **不能支持的推论**：延性指标非实测拉伸延伸率；不能说本项目使用其BO、EHVI、约束分类器。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1038/s41524-023-01006-7

### 3. Aitchison1982_CompositionalData

- **DOI**：10.1111/j.2517-6161.1982.tb01195.x
- **核实状态**：abstract_checked
- **独立关键论点**：定和成分以单纯形为样本空间，常规独立变量假设不宜直接套用。
- **材料/工艺/方法**：成分数据统计理论及应用，不是合金实验；Summary讨论单纯形独立性与transformed-normal分布。
- **结果和证据位置**：Publisher Summary / Crossref abstract；44(2):139–160为DOI登记主文；139–177包含讨论，不能将后者简单判作伪造。
- **适用段落与引用方式**：P2；P2简短方法句，与Greenacre择一或一组使用；不扩展成一般综述。
- **不能支持的推论**：未获得并逐节核实全文；不证明本项目零值处理、缩放、PCA投影或距离保真。
- **判定**：method_only
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1111/j.2517-6161.1982.tb01195.x

### 4. Greenacre2021_CompositionalData

- **DOI**：10.1146/annurev-statistics-042720-124436
- **核实状态**：abstract_checked
- **独立关键论点**：成分比值携带相对信息；对数比变换要求正值，零值需要另行处理。
- **材料/工艺/方法**：统计方法综述，不是原始合金研究；摘要明确对数比、降维和零值问题。
- **结果和证据位置**：Publisher Abstract，Vol8:271–299；不是FULLTEXT检查。
- **适用段落与引用方式**：P2；P2仅作为clr与零值限制的方法来源；已有Aitchison时可不新增复引。
- **不能支持的推论**：不能把加epsilon、标准化PCA、asinh和jitter后的图形距离解释为完整Aitchison距离。
- **判定**：method_only
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1146/annurev-statistics-042720-124436

### 5. Schultz2025_ApplicabilityDomain

- **DOI**：10.1038/s41524-025-01573-x
- **核实状态**：full_text_checked
- **独立关键论点**：训练特征密度可用于识别模型适用域，但域内状态不等于每个预测都准确。
- **材料/工艺/方法**：KDE距离和阈值域分类；材料任务为溶质扩散激活能、反应堆钢辐照脆化、钢屈服强度、超导临界温度，另有Friedman合成数据；RF、bagged SVR/NN/OLS；非统一制备状态。
- **结果和证据位置**：Results: Definition of Model Types / Chemical Intuition / Notes of Caution; Methods Data Curation; Table3。
- **适用段落与引用方式**：P4；本地第2节已引。P4优先采用Li2023独立分布迁移案例；若复引，仅针对化学域与误差域不同这一新论点并说明理由。
- **不能支持的推论**：本项目T5不是其KDE模型；0.75/0.35不是正确率或置信概率；near-domain不能保证涂层性能。
- **判定**：reuse_only_if_needed
- **与前文去重**：local:manuscript/latex/sections/02_collaborative_screening_framework.tex:4
- **来源**：https://doi.org/10.1038/s41524-025-01573-x

### 6. Liao2026_TransitionHEAMultiobjective

- **DOI**：10.1016/j.jallcom.2026.187111
- **核实状态**：abstract_checked
- **独立关键论点**：强度与延伸率的联合设计可产生不同折中组合。
- **材料/工艺/方法**：铸态过渡金属HEA拉伸数据库、双步特征筛选、Bayesian调参和NSGA-II；实验细节尚未核到全文。
- **结果和证据位置**：Publisher Abstract/Highlights：Co5.5Cr19.2Al17.5Fe27.3Ni30.5，1540.9 MPa/8.0%；另一成分1464.6 MPa/15.1%；仅摘要报告，不作为L4量化全文证据。
- **适用段落与引用方式**：P3；作为P3待下载备用；Wen已提供充分全文证据时不堆砌。
- **不能支持的推论**：不能写其具体制备/拉伸条件或用其宣称本研究性能已验证；不得沿用1540.9为屈服强度。
- **判定**：pending_fulltext
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1016/j.jallcom.2026.187111

### 7. Cao2025_HEADS_Multiobjective

- **DOI**：10.1021/acs.jctc.5c00143
- **核实状态**：abstract_checked
- **独立关键论点**：相预测与力学模拟可分层耦合后进行多目标计算设计。
- **材料/工艺/方法**：FeNiCrCoCuAlMg，HEADS：ML相分类→MD拉伸→DNN多任务回归→弹性模量和UTS优化。
- **结果和证据位置**：ACS Abstract及PubMed40591513；21(14):7051–7061；只核到摘要。
- **适用段落与引用方式**：P1/P3备用；仅计算流程备用，不与Wen实验案例并列宣称同等验证强度。
- **不能支持的推论**：MD拉伸不是实验；优化目标EM/UTS不是强度/延性；不能用于证明本项目涂层强塑性协同。
- **判定**：backup_only
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1021/acs.jctc.5c00143

### 8. Li2023_MaterialsDistributionShift

- **DOI**：10.1038/s41524-023-01012-9
- **核实状态**：full_text_checked
- **独立关键论点**：随机划分的优良基准结果不能保证模型在新增材料分布上的预测表现。
- **材料/工艺/方法**：Materials Project2018→2021，ALIGNN/XGB/RF/linear forest；DFT形成能，不是HEA涂层拉伸实验。
- **结果和证据位置**：Results Failure to generalize; Fig.1/Table3：新AoI测试形成能MAE0.297 eV/atom，原随机MP18测试MAE0.022 eV/atom；单位与测试集不同必须保留。
- **适用段落与引用方式**：P4；P4可用独立新文献支持高响应与域支持需分开，避免重复第2节Schultz概括。
- **不能支持的推论**：不可把形成能误差倍数移植为本项目误差；本文没有进行其数据追加或模型更新。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1038/s41524-023-01012-9

### 9. Liao2024_UnsupervisedExtrapolation

- **DOI**：10.1038/s41524-024-01358-8
- **核实状态**：full_text_checked
- **独立关键论点**：代表性选样可联合预测响应、成分差异与训练分布位置，避免从同一预测高值簇重复取样。
- **材料/工艺/方法**：Co–Al–W、Co–Ni、Ni基高温合金；179条训练记录；t-SNE、SHAP和成分相似度；电弧熔炼，1200°C/12h固溶、900°C/24h时效，DSC10 K/min。
- **结果和证据位置**：Results Unsupervised learning-based sampling, Fig.4a–d/Table1; Methods Experiments：每体系3组，共9组，其中3组合金γ′固溶温度提高约50°C。
- **适用段落与引用方式**：P5；P5仅用采样方法或具体选样案例；不引入其γ′机制为本项目强化依据。
- **不能支持的推论**：不是1 at.% Fe→Co同体系扰动实验；γ′相温度、热处理和DSC结果不能迁移为本项目证据。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1038/s41524-024-01358-8

### 10. Gao2024_LW_RHEA

- **DOI**：10.1038/s41524-024-01457-6
- **核实状态**：full_text_checked
- **独立关键论点**：不同筛选目标可按相结构和性能分层筛选后实验检验。
- **材料/工艺/方法**：Al–Nb–Ti–V–Zr–Cr–Mo–Hf；真空电弧熔炼、氩气保护、至少五次重熔；铸态XRD/EPMA；硬度500g/15s、五点均值，室温3.5wt.%NaCl极化；非本项目HV0.2。
- **结果和证据位置**：Results Fig.8硬度/比硬度，Fig.9及Table4腐蚀；三组目标均为bcc_A2；不从摘要最高值推每组合金指标。
- **适用段落与引用方式**：P1/P3备用；已在本地第2节引用且有相同方法论点，保留审核但不推荐在4.4重复采用。
- **不能支持的推论**：不是本项目FCC/相风险验证；不得将其样品A1–A3映射为本项目A–D。
- **判定**：duplicate_preceding_argument
- **与前文去重**：local:manuscript/latex/sections/02_collaborative_screening_framework.tex:4; remote:manuscript/latex/sections/04_results_discussion.tex:63
- **来源**：https://doi.org/10.1038/s41524-024-01457-6

### 11. Moitzi2024_TradeoffAlloys

- **DOI**：10.1038/s41524-024-01342-2
- **核实状态**：full_text_checked
- **独立关键论点**：多目标前沿在组成空间中可以形成分离区域，单一成分高值或二维邻近不足以概括权衡结构。
- **材料/工艺/方法**：MoNbTi与MoNbTiTa随机bcc固溶体；CPA、ab-initio训练MTP、固溶强化模型、Rice–Thomson本征延性指标、GP/NSGA-II。
- **结果和证据位置**：Results Fig.2/3：MoNbTi前沿连续，MoNbTiTa前沿存在两个分离的组成区域。
- **适用段落与引用方式**：P3；P3若需支持前沿空间结构，这是与Wen代表实验选样不同的具体计算证据。
- **不能支持的推论**：计算CRSS与本征延性指标非涂层UTS/EL，不能据此解释本项目胞状组织机制。
- **判定**：recommended
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1038/s41524-024-01342-2

### 12. Dolar2026_CollaborativeBO

- **DOI**：10.1016/j.matdes.2025.115331
- **核实状态**：partial_text_checked
- **独立关键论点**：异质组成—性能区域可由局部代理与协同采样分别处理。
- **材料/工艺/方法**：出版社可检索摘要及部分正文描述多个GP/局部数据、采样点共享与consensus；完整材料及试验条件本轮未闭合。
- **结果和证据位置**：Publisher Abstract及可检索Sec. collaborative BO/Fig.3；Crossref卷261:115331，印刷年2026，DOI含2025不等于发表年2025。
- **适用段落与引用方式**：P5备用；只作研究设计备用，待取得完整方法/结果后再考虑；不用于主推荐段。
- **不能支持的推论**：名称中的collaborative BO不等于本项目collaborative screening，不能借词声称方法相同；无本轮量化结果入稿资格。
- **判定**：pending_fulltext
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://doi.org/10.1016/j.matdes.2025.115331

### 13. Myung2025_MaterialExtrusionMOBO

- **DOI**：10.1039/D4DD00281D
- **核实状态**：partial_text_checked
- **独立关键论点**：多目标实验优化的结果是一组速度—质量折中，而不是两个目标同时最大的一点。
- **材料/工艺/方法**：材料挤出自主打印AM-ARES，不是金属激光熔覆；六项工艺输入，打印相似度与耗时两个目标；MOBO/MOSA/随机对照。
- **结果和证据位置**：出版社检索可读正文Sec.4/Fig.8A–C、Fig.9A–C说明少于100次实验得到前沿；直连HTML/PDF均403，未取得完整可复核全文，故仅partial_text_checked。
- **适用段落与引用方式**：P3备用；跨材料方法备用；Wen/Moitzi已足够时不为增加数量引用。
- **不能支持的推论**：不能声称其金属合金强度—延性效果；不满足高相关合金实验的直接证据等级。
- **判定**：backup_only
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://pubs.rsc.org/en/content/articlehtml/2025/dd/d4dd00281d

### 14. Khatamsaz2022_ConstrainedRHEA

- **DOI**：10.1016/j.actamat.2022.118133
- **核实状态**：abstract_checked
- **独立关键论点**：多信息BO可同时处理多个性能目标和设计约束。
- **材料/工艺/方法**：Mo–Nb–Ti–V–W；DFT延性指标与受约束优化；不是新制备的拉伸验证。
- **结果和证据位置**：NSF-PAR合法论文首屏/摘要，Acta Materialia236:118133；完整PDF下载TLS失败，未认定全文。由Wen2025和Khatamsaz2023参考文献追溯。
- **适用段落与引用方式**：P1/P3备用；与原池Khatamsaz2023方法重叠，仅保留上游来源，不同时堆入4.4。
- **不能支持的推论**：未核实全文结果数值，不能借后续2023论文的21个成分或700次查询填到2022论文。
- **判定**：pending_fulltext
- **与前文去重**：本地/分支前文无相同DOI引用
- **来源**：https://par.nsf.gov/servlets/purl/10343399
