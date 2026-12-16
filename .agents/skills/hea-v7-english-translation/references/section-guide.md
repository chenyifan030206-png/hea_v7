# 分章节翻译手册与 HEA_v7 实例

所有英文示例为针对 2026-12-15 参考稿自拟的译法或局部句子，非文献原文、非全篇定稿。实际翻译须对照作者锁定原文。若示例简化了句子，仅展示语言结构，不能用来替换完整段落。

## 0. 标题、摘要和关键词

当前标题已经是 `Machine learning-assisted multi-objective composition design of laser-clad Fe--Co--Ni--Cr--Al--Ti alloys for strength--ductility synergy`，保留，除非作者要求调整。此处的 strength–ductility synergy 在相关论文题名中确有使用（Zhu 2026）。不额外创造 AI-enabled intelligent evidence-coupled design 等组合。关键词暂按已有中文对应 high-entropy alloys; machine learning; laser cladding; multi-objective screening; 316L stainless steel，是否保留 substrate 关键词由作者根据投稿期刊决定。

摘要：一个研究问题，随后方法、关键定量结果、实验机制。不要引入引言式文献综述、逐图编号、未报告的数据或全部模型名称。推荐 6–9 个句子作为初稿编辑参考，而非字数规定。以正式结果和真实比较对象支撑动词。

- 原文要点：各性能数据覆盖差异使协同筛选困难。示例：`Differences in data coverage across mechanical properties and phase labels complicate the multi-objective design of laser-clad alloys.`
- 原文要点：75,885 候选，978 第一前沿，选取四组。示例：`Non-dominated sorting placed 978 of the 75,885 candidate compositions on the first Pareto front. Four alloys were selected for laser cladding after considering their applicability-domain scores and design roles.` 后一句如原文无 roles 细节，应保留原句含义，不新增筛选条件。
- 定量结果：`Alloy A reached a yield strength of 665.19 MPa and an ultimate tensile strength of 1040.35 MPa while retaining a total elongation of 26.61%.`
- 机制落点：`The fine substructures within dendrites and local Ti enrichment in interdendritic regions are consistent with additional barriers to slip, while the continuous dendrite cores can accommodate further plastic deformation.` 注意前后需保留原文其余成分与机制限定；此句不是直接观测位错。

文献学习：Wen 2019 摘要把设计方法和七次实验结果紧密相连；Sohail 2025 摘要给出强度与均匀延伸率配对，再解释组织和加工硬化；Liu 2025 MSEA 结合代理预测、实验性能与工艺差异。本文没有 Sohail 的直接 TEM 等证据，不复刻其强因果语气。

## 1. Introduction（保留现有六段逻辑）

1. 高强结构合金 → 位错障碍、塑性局域化、加工硬化；2. HEA 的成分与组织设计自由度；3. Fe–Co–Ni–Cr–Al–Ti 体系、Al/Ti 及竞争相；4. 激光熔覆的快速凝固、稀释及组织缺陷；5. ML 的具体研究进展及数据异质带来的问题；6. 本工作方法、四组材料、测试目标。避免统一改成 Nature 的短篇四段。

文献表达模式（自拟句式）：`Author et al. used [method] to investigate [alloy] and found that [specific result].` 若主语很长，拆分两句。真实材料学动作采用 introduced, designed, fabricated, deposited, investigated, observed, reported, identified。一般结论后集中引用多个支持来源；具体定量值紧邻对应引用，不能将相邻文献拼成一项新实验。

实例：`Wen et al. combined a machine-learning surrogate model with experimental design to search the Al–Co–Cr–Cu–Fe–Ni system for alloys with high hardness. After seven experiments, the hardness of the best fabricated alloy was approximately 10% higher than the maximum in the original training dataset.` 依据 Wen 2019 摘要/全文；中文源如写“7 轮实验迭代”，需核对是否等同七次实验，单列疑问，不擅改。

`The addition of Al and Ti affects the stability of the FCC matrix and the formation of ordered phases.` 若原句引用指出 γ′/L1₂ 或 B2，保留引用材料与特定结果，勿迁移为本材料相鉴定。使用 `a balance between strength and ductility` 表示需平衡；使用 `strength–ductility trade-off` 表示相互竞争。避免 `an urgent need to establish a novel paradigm`。

## 2. Multi-objective screening framework

以方法功能为中心：各任务数据不同→分别建模→归一化响应→四目标 Pareto 排序→T5 适用域评价→参考权重组合与 A–D 选择→实验验证。不要重复 Introduction 综述或 Methods 公式。

示例：`The six prediction tasks share a common pool of material descriptors, but feature selection and model evaluation were performed separately for each task.`
`The first four scores were used as the objectives for non-dominated sorting. The applicability-domain score (T5) was used in candidate assessment.` 真实流程同时有 reference-profile scoring，应在后续句交代，不得暗示 T5 完全不参与任何评分。
`Alloy B was the highest-ranked candidate in the overall ranking. Alloy C was obtained by replacing 1 at.% Fe in B with Co.` 明确是排名而非全局最优；B/C 是局部成分扰动对，不写 randomized experiment 或独立验证集。

## 3. Materials and Methods

### 3.1 Data collection and task definition

逐项保留文献数据范围、数据来源、任务样本量、标签阈值、单位、去重/分组方式和相标签语义。术语：literature-derived dataset, data curation, atomic fraction, phase label, prediction task, regression, binary classification, multilabel classification。task-wise data release 不作为通用数据集名字；若确指冻结发布文件保留其标识。避免 “the data layer determines what the model can answer” 的抽象元叙述，直接写资料如何被整理。

`The literature records were organized into six task-specific datasets. Alloy compositions were expressed as atomic fractions, and the original literature sources, property labels, phase labels, and processing and testing conditions were retained.`

### 3.2 Descriptor construction and feature selection

明确 descriptor（表征材料的物理/化学变量）与 feature（具体进入模型的变量）的关系；物理性质加权统计量不是测得的合金物性。保留 Spearman 阈值、特征数量、公式、Extra Trees、特征重要性及遗传算法试探的真实方法。不要将 GA-style pilot search 升格为成熟 GA global optimization。

`Highly correlated descriptors were identified using the absolute Spearman rank correlation coefficient.` 公式中的阈值、保留规则接着明确。
`Feature subsets were selected separately for the six tasks.` 若原文说优化后的特征子集已锁定，可在方法中用 selected 或 fixed，不写 frozen artifacts。

### 3.3 Surrogate modeling and evaluation

方法写实际的分组方式、折数、种子、评分指标、参数选择流程。避免擅自新增 nested cross-validation、external validation、calibrated probabilities、Bayesian optimization。区分 CV、OOF predictions、test split；报告指标名及正类阈值。若 PR-AUC 计算实现有歧义，保持原符号并回查函数。

`Candidate combinations of feature subsets and models were evaluated by three-fold cross-validation.` 只有源协议确实如此时使用。`The final model was selected using a score that combined predictive performance, variability across random seeds, and a feature-parsimony term.` 后附完整公式和系数。

### 3.4 Composition screening and selection

数字与公式为硬保护：候选组成约束、T1–T5 定义、归一化、风险权重、适用域分类、参考窗口、惩罚、权重扰动及共识评分。reference profile 是一组本文规定的权重，不得描述为实验参考谱或材料轮廓。rank 0 = first Pareto front。明确不是所有 Pareto 非支配点均入实验。保持局部 Fe→Co 替换的原子百分比，别译成 relative 1% increase。

`The five reference profiles assigned different weights to the screening scores. Ranking stability was assessed by perturbing these weights and repeating the ranking procedure.` 具体参数与公式必须完整保留。

### 3.5 Laser cladding and characterization

采用过去时与对象主语：`Multi-track, multilayer deposits were fabricated on 316L stainless steel substrates by laser cladding.` 保留相同设定参数、取样位置、载荷、XRD 范围、步长、仪器与试样尺寸、扫描方式、腐蚀过程。
`Vickers microhardness was measured under a load of 0.2 kgf (1.961 N).` `The tensile specimens were machined into a dog-bone shape by wire electrical discharge machining.` 如果原文“线切割”未确认放电加工类型，用 wire cutting 暂译、列核对项；不可杜撰设备名称。
`The yield strength was taken as the 0.2% proof strength (Rp0.2).` 须保留正式测量定义。不要将 0.8 mm/min 自动换算为应变率，除非有标距和明确算法。十个压痕是 10 indentations，不是 10 replicate specimens。

## 4. Results and Discussion

### 4.1 Dataset coverage and characteristics

数据事实→不同任务覆盖差异→为何分任务。`The parallel-coordinate plot in Fig. 4(a) compares the compositional coverage of the six datasets.` 明确线条、中位数与四分位距属于展示；nominal compositions 与 records 区别。
`The hardness dataset contains 377 distinct nominal compositions, whereas the ultimate tensile strength task covers 238.` 数值按最终源复核。不要把数据分布差异翻译成数据质量低、随机噪声大或样本独立性已保证。

### 4.2 Model performance

先量化特征筛选前后，再评价 OOF 表现，最后描述误差分布。`Feature selection reduced the number of descriptors for hardness regression from 180 to 50 and increased the out-of-fold R² from 0.787 to 0.811.`
`The predictions were more dispersed at the high-hardness end of the range.` 不用 tail extrapolation error，除非检验了外推。用 increased from X to Y；增加量用 by；相对百分比、百分点区分。阈值分类的 precision、recall 与 PR-AUC 保持独立；不要用 accuracy 统称。

### 4.3 SHAP analysis

段落顺序：具体任务的模型输出与 SHAP 尺度→mean absolute SHAP value→dependence plot 的方向和变化区间→已有材料理论所支持的解释→筛选指标。
`The standard deviation of the atomic radius had the highest feature importance in the YS-high, UTS-high and EL-good classifiers.` 只有源特征的数学定义确为标准差才如此写；否则查 descriptor 字典。
`The SHAP contribution increased with atomic radius variation in the YS-high model but generally decreased in the EL-good model.` 不升级为该物理量一定导致强度升高、延性降低。材料解释下一句单独处理：`This contrast is consistent with the competing effects of local strengthening and plastic deformation in multicomponent alloys.` 如果中文有更具体机制，译文须完整保留；不要用空洞总结代替。不要直接横比不同任务的 SHAP 数值尺度。

### 4.4 Pareto fronts and candidate selection

`Of the 75,885 candidate compositions, 978 were assigned to the first Pareto front.` `Alloys B and C lay within the near-domain region, whereas A and D were classified as out-of-domain candidates.` 必须核对最终域定义和表格。`The applicability-domain map differed from the distribution of the mean screening score.` 不称为真实成分的空间聚类或相图。用 compositional map、centered log-ratio transformation，不用 design landscape 反复指代图。

### 4.5 Experimental validation and strength–ductility mechanisms

第一段 Fig.9 总体对照：scores / microhardness / engineering stress–strain curves / XRD patterns。后续保持 D → B → C → A：D 延性参照，B 硬度高而早断，C 局部 Fe→Co 扰动后的响应，A 强塑性匹配。组织描述一般以实际视场、形貌和元素信号为对象，讨论位错时区分观察和机制解释。不要每个样品套相同排比式开头。

- 整体结果：`The measured hardness and total elongation followed the rankings of T1 and T3, respectively, whereas the measured strengths did not follow the ranking of T2.` 不把四点排序一致解释成精确预测或统计意义上的普适泛化。
- XRD：`The main diffraction peaks of all four alloys were indexed to the FCC phase.` 如果峰宽仅为观察，用 broader diffraction peaks；若实际使用 FWHM，首次定义 full width at half maximum。单相/晶粒尺寸/位错密度结论需额外证据与计算；保留原文限定。
- SEM：`The SEM micrograph in Fig. X(a) shows elongated columnar dendrites and a region of finer cellular structures.` 用位置（upper right, along the boundary, within dendrite cores）连接高低倍；不凭形貌将 dendrite 译成 grain 或将胞壁称为晶界。`C exhibited a transition from columnar to equiaxed solidification morphologies.` CET 如果原文实际指柱状晶向等轴晶转变，可用 columnar-to-equiaxed transition (CET)；若仅混合形貌则避免确立凝固过程的直接观察。
- EDS：`The Ti signal was stronger along some interdendritic regions than within the adjacent dendrite cores.` 定量测区给 at.%、分母及范围。`Ti enrichment was accompanied by a decrease in the Fe and Cr signals at several positions along the line scan.` 信号图不能改写为浓度或元素体积分数图。robust deviation heatmap 的归一化规则与图注严格按计算定义，不跨通道比较绝对量。
- 力学：`Compared with B, alloy C exhibited lower microhardness but higher ultimate tensile strength and total elongation.` 下一句给具体值。`The engineering stress increased by 375.16 MPa between yielding and the tensile maximum in alloy A.` 用清晰的 stress increment from yielding to UTS 定义 Δσ，而非硬化率或流动应力。`The area under the engineering stress–strain curve up to fracture was used to calculate the absorbed energy per unit volume.` 不称 fracture toughness，不把能量密度当作冲击韧性。
- 断口：`Dimples of different sizes were distributed across the fracture surface, with tearing ridges between adjacent cavities.` 有孔状凹陷但来源未确认，使用 pore-like cavities；断裂机制可说 `The dimpled morphology is consistent with ductile fracture by microvoid coalescence.` 如果原文为准解理或混合断裂，保持真实形貌证据和原定分类，不把全部 B/C/A/D 一律写为 ductile fracture。
- 解释：`Fine substructures within the dendrite cores can shorten the distance available for dislocation glide and may contribute to the higher initial resistance to plastic deformation.` 文献 Wang 2018 证明其 LPBF 316L 中相应机制，不能当作本研究实测。`The sustained rise in engineering stress is consistent with continued work hardening before the tensile maximum.` 区分工程应力和真应力加工硬化率。对于无原位/TEM 的位错储存机制用已批准的推断语言，不逐句防守。
- 段落闭环：从某个明确的性能差值回到对应组织差异，不使用 `This establishes a new mechanistic paradigm` 等。若 B 最高硬度、A 最高 YS/UTS，不将 hardness 与 yield strength 写成等价指标。

## 5. Conclusions

当前批准参考结构为五条：模型预测、SHAP、候选排序、四组实测响应、A 的组织与强塑性匹配。保持编号，不逐段重复 4.5。`The results demonstrate that retaining different non-dominated combinations of strengthening and ductility-related scores is useful for selecting compositions for experimental validation.` 限定在本研究支持的范围；不得推出全局最优、工业普适性或已经证明所有相兼容机制。对 T2 排序差异保留明确表述。

## 6. Figures, tables, SI 与规范

`Fig. 9. Screening scores and experimental results for alloys A–D: (a) screening scores; (b) Vickers microhardness; (c) engineering stress–strain curves; (d) XRD patterns.` 必须核对实际图件和图注，不自行假定图件含义。若 b 为均值 ± SD，则按实际写 `Error bars indicate the standard deviation of 10 indentations per alloy.` 不能写 error bars represent measurement uncertainty、95% CI。

不同组图统一 caption 结构：对象→面板映射→倍率/区域（需要时）→EDS/统计说明。用 SEM micrographs, fractographs, EDS elemental maps, EDS line scan。图中字词沿用词表；不存在明确同视场/放大对应则不写 magnified view of the boxed region。公式和 SI 的变量定义应与主文一致。表格用 `Nominal compositions of alloys A–D (at.%)`，标题/表头与正文不必逐句重复。

## 7. 人工审稿模拟（逐段检查）

材料专家：相、组织和断口术语是否正确？事实是否足以支持具体机制？能否分辨 nominal 与 local EDS？机器学习专家：目标是否与标签对应？OOF 是否误成独立测试？T5 是否误入 Pareto？指标是否正确？一般期刊读者：能否不用解读抽象复合名词而理解方法？每个数值有无比较基准？期刊编辑：标题、摘要和图注是否准确、术语、拼写、缩写、引用格式是否统一？

最终审计报告记录所有待作者决定的问题，不在正文留下 TODO 或解释翻译过程。
