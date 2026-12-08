# Final Manuscript Framework: VC Mainline

> Historical planning below; current authoritative titles and Fig. 1–11 captions are recorded in `workflow_audits/title_heading_caption_integration_20261201/` and the active LaTeX sources.

## Manuscript mainline

Multi-objective collaborative screening framework  
→ feature-optimized surrogate evidence  
→ validation-composition prioritization  
→ VC validation compositions  
→ laser-cladding validation


---

## 1. Introduction

### Title
Introduction

### Section positioning
Introduction 应从合金设计问题进入，而不是从 316L、laser cladding 或 machine learning 本身进入。开篇逻辑应强调：核心问题不是把单一性能推高，而是在复杂 FeCoNiCrAlTi 成分空间中平衡强化收益、延性保持和相稳定。

### Logic chain
1. 合金设计的难点往往不是把强度或硬度单独推高，而是在强化收益、延性保持和相稳定之间找到可验证的平衡。
2. 多主元合金提供了比传统合金更高的成分自由度，但这种自由度也放大了相选择和性能折中的复杂性。
3. FeCoNiCrAlTi 体系具有清晰的设计吸引力：Fe/Co/Ni/Cr 支撑多主元基体，Al/Ti 提供有序相和析出强化可能。
4. Al/Ti 同时可能推动 B2、Laves、Ti-rich 等相风险，因此该体系不能用“元素越多、强化越强”来简单设计。
5. 传统试错和单目标机器学习容易把候选推向单一强化收益区域，忽略延性安全、相兼容性和模型适用域。
6. 本文提出 multi-objective collaborative screening framework，将强化收益、强度阈值、延性安全、相兼容性和适用域边界组织为互补证据线路。
7. 通过该框架筛选得到一组 validation compositions，即 VC 系列。这些成分是面向实验闭环的验证成分，不是计算阶段宣称的最优设计。
8. 实验叙事采用双出口：优先冲击 L1₂/γ′ 析出强化机制；若目标析出未被验证，则通过成分转移、相组成、涂层完整性和力学响应验证筛选框架的实验迁移能力。

### Key sentences
- 合金设计的核心难点不是单一性能最大化，而是强度、延性与相稳定之间的可控平衡。
- FeCoNiCrAlTi 体系同时包含析出强化机会和脆性相风险，因此非常适合检验多目标协同筛选策略。
- 本文中的机器学习模型被用作筛选证据，而不是实验事实的替代品。
- 本文提出 multi-objective collaborative screening framework，用角色清晰的证据线路识别 FeCoNiCrAlTi validation compositions。
- L1₂/γ′ 析出是优先冲击的机制窗口，但最终结论不被单一机制路径绑死。

### Claim boundary
- 不把 VC 写成全局最优或单一性能最佳成分。
- 不把模型输出写成实验事实。
- 不在 TEM 证据之前写 L1₂ 已被证明。
- 不把 nominal powder recipe 写成 actual coating composition。

---

## 2. Multi-objective collaborative screening framework

### Title
Multi-objective collaborative screening framework

### Section positioning
本节是概念框架章节，不报告模型性能、候选排序结果或实验结果。它需要说明：异质模型输出为什么能组成一个有内在逻辑的 collaborative screening framework。

### Logic chain
1. FeCoNiCrAlTi 候选设计不是单目标排序问题。强化收益、强度阈值、延性安全、相兼容性和适用域边界彼此制约。
2. 本文的 collaborative screening 不是多个模型的简单叠加，而是将不同模型输出定义为不同证据线路。
3. 强化收益线路由 HV regression 和 HV-high 支撑，用于识别硬度/强化潜力。
4. 强度阈值线路由 YS-high 和 UTS-high 支撑，用于判断候选是否具有强度收益可能。
5. 延性安全线路由 EL-good 支撑，但它不直接等同于涂层延伸率预测，而是作为 ductility-informed safety signal，用于降低脆硬和裂纹敏感性风险。
6. 相兼容性线路由 phase-risk 与相关 gate 信号支撑，用于控制 B2、Laves、Sigma 等相风险；它不是相含量定量预测。
7. 适用域线路由 OOD、calibration、uncertainty flags 和 held-out applicability 支撑，用于标记模型外推边界。
8. Pareto-guided prioritization 用于组织多目标冲突，避免把所有信号压缩成一个黑箱总分。
9. 最终输出 VC 系列成分，每个 VC 对应明确验证角色，例如析出靶向、相保守、局部扰动、延性保持或成分空间参考。
10. Fig. 1 应展示：data foundation and task-role definition → feature-optimized surrogate evidence → Pareto-guided prioritization → validation paths。

### Key sentences
- 本研究中的协同筛选并不是多个模型的简单拼接，而是将不同任务输出组织为具有明确功能的互补证据线路。
- 强化收益、强度阈值、延性安全、相兼容性和适用域边界共同决定验证成分的优先级。
- Pareto-guided prioritization 用于处理多目标冲突，而不是宣称某一成分为全局最优。
- EL-good 在本文中作为 ductility-informed safety signal，用于降低候选进入脆硬和裂纹敏感区域的风险。
- 最终输出的 VC 系列是 role-defined validation compositions，其价值在于实验闭环，而不是计算阶段的最优性声明。

### Figure plan
Fig. 1. Multi-objective collaborative screening framework

Recommended panels:
- a. Data foundation and task-role definition
- b. Feature-optimized surrogate evidence
- c. Pareto-guided validation prioritization
- d. L1₂-targeted and transferability validation paths

### Claim boundary
- 不报告 performance metrics。
- 不展示 VC 结果图。
- 不提前写实验完成。
- 不把 EL-good 写成涂层延伸率直接预测。

---

## 3. Materials and methods

## 3.1 Data foundation and task-role definition

### Title
Data foundation and task-role definition

### Section positioning
本节只描述数据组织和 task-role design，不报告模型性能或 VC 结果。

### Logic chain
1. 构建 verified releases，用于支撑性能与相风险相关任务。
2. 根据筛选功能定义不同任务，而不是让所有任务服务同一个目标。
3. HV regression 提供连续强化收益信号。
4. HV-high 提供高硬度阈值满足信号。
5. YS-high 和 UTS-high 提供强度阈值证据。
6. EL-good 提供 ductility-informed safety signal，用于降低脆性和裂纹敏感性风险。
7. phase-risk 提供相兼容性风险信号，不替代 XRD 或 TEM。
8. 所有任务输出后续都进入 validation-composition prioritization。
9. 本节不出现历史探索路线，不讨论淘汰数据，也不把任何非当前主线数据引入论文叙事。

### Key sentences
- 数据基础的价值不只在规模，而在于它能否支撑清晰的 task-role design。
- 每个任务标签都对应候选筛选中的一个证据功能，而不是孤立的预测任务。
- EL-good 被定义为 ductility-informed safety signal，用于降低候选的裂纹敏感性风险。
- phase-risk 只提供相兼容性风险信号，不能写成相含量定量预测。
- 本节只定义数据和任务角色，不提前讨论模型性能或候选结果。

### Table plan
Table 1 可作为 task-role mapping table，列出 task、label type、evidence role、allowed support 和不能支持的 claim。

---

## 3.2 Feature-optimized surrogate modelling

### Title
Feature-optimized surrogate modelling

### Section positioning
本节描述 modelling protocol 和 frozen surrogate outputs，不报告性能优势。performance、benchmark、OOF results 和 descriptor interpretation 属于 Results。

### Logic chain
1. 构建分层材料描述符，包括 composition、physical descriptors、thermodynamic heuristics、mechanism-inspired descriptors 和 processing/context descriptors。
2. 不同任务对应不同材料响应，因此采用 task-specific feature optimization。
3. 通过模型池、交叉验证、OOF 预测和受控 tuning 形成冻结 task-specific surrogate outputs。
4. 模型层的目标是为每条 evidence line 提供稳定筛选信号，而不是建立一个全能预测器。
5. 描述符解释工具在方法部分只作为后续模型行为解释工具，不在本节给出物理机制结论。
6. 适用域和不确定性信息作为 prediction-boundary indicators，不包装成完整 Bayesian uncertainty quantification，除非有明确 posterior 证据。
7. 本节输出冻结 surrogate evidence，供 3.3 的验证优先级协议调用。

### Key sentences
- Surrogate models 在本文中提供筛选证据，而不是替代实验验证。
- Feature optimization 是 task-specific 的，因为不同性能任务对应不同描述符敏感性。
- 本节只描述模型构建和验证协议，性能优势留到 Results 中展示。
- 描述符解释被用作模型行为解释工具，而不是机制证明工具。
- 适用域和不确定性信息只作为预测边界标记，不被过度包装成完整 Bayesian uncertainty quantification。

### Claim boundary
- 不报告详细指标。
- 不解释 descriptor feature 为机制证据。
- 不引入 VC 排序结果。

---

## 3.3 Validation-composition prioritization

### Title
Validation-composition prioritization

### Section positioning
这是核心筛选方法章节，说明 VC compositions 如何从 FeCoNiCrAlTi virtual composition library 中被选出。不出现历史路线或已舍弃方法。

### Logic chain
1. 在 FeCoNiCrAlTi 六元成分空间中建立 virtual composition library。所有成分都是 nominal design targets，不等于最终实际涂层成分。
2. 从冻结 surrogate outputs 中读取五条 evidence lines：strengthening benefit、strength threshold、ductility safety、phase compatibility 和 applicability domain。
3. 对高度相关信号进行 grouping，避免 HV、YS、UTS 等相关指标在候选优先级中重复放大。
4. 构建 group scores：strengthening_benefit_score、strength_threshold_score、ductility_safety_score、phase_compatibility_score 和 applicability_domain_score。
5. 在 strengthening benefit、strength threshold、ductility safety 和 phase compatibility 四个目标上进行 Pareto front assignment。
6. applicability-domain score 不作为硬剔除项，而作为外推验证边界。
7. 通过 balanced、high-strength、ductility-preserving、phase-conservative 和 exploration reference profiles 检验不同实验目标下候选是否稳定。
8. 通过 weight-sensitivity consensus 降低单一权重选择对候选的影响。
9. 通过 chemistry plausibility review 计算 Al+Ti、Al/Ti、Ni/(Al+Ti)、FeCoNiCr sum 等比例，用于 precipitation-readiness tag 和 chemistry-plausibility note。
10. 最终输出 VC-1 至 VC-6 和 VC-S1。VC 按实验验证角色展示，而不是按内部运行编号或单一分数展示。
11. 提前声明：由于后续采用 laser cladding，nominal VC composition 必须通过 EDS/EPMA 转化为 actual coating composition 后才能进入实验讨论。

### VC table
| Manuscript ID | Nominal at.% composition | Validation role |
|---|---|---|
| VC-1 | Fe25Co19Ni23Cr23Al4Ti6 | Pareto-prioritized validation composition |
| VC-2 | Fe18Co15Ni29Cr24Al7Ti7 | L1₂-targeted validation composition |
| VC-3 | Fe22Co15Ni35Cr18Al5Ti5 | Precipitation-targeted validation composition |
| VC-4 | Fe22Co21Ni32Cr16Al4Ti5 | Phase-conservative validation composition |
| VC-5 | Fe24Co20Ni23Cr23Al4Ti6 | Local-perturbation validation composition |
| VC-6 | Fe20Co16Ni34Cr24Al4Ti2 | Ductility-preserving validation composition |
| VC-S1 | Fe19Co16Ni28Cr23Al6Ti8 | Composition-space reference |

### Key sentences
- Validation-composition prioritization 从 virtual composition library 出发，目标是识别具有明确实验角色的 VC 系列成分，而不是生成计算阶段的最优合金。
- Pareto front assignment 是多目标筛选的第一层，不是最终答案。
- Reference-profile consensus 用于降低单一权重选择对候选结果的影响。
- Chemistry plausibility review 提供 precipitation-readiness 判断，但不能替代 TEM 或 XRD。
- Nominal VC composition 必须通过后续 EDS/EPMA 转化为 actual coating composition 后才能进入实验讨论。

### Claim boundary
- 不把 VC 写成已验证合金。
- 不把 precipitation-readiness 写成 L1₂ 证据。
- 不把 Pareto front 写成唯一判据。

---

## 3.4 Laser-cladding validation and characterization

### Title
Laser-cladding validation and characterization

### Section positioning
本节以正式方法学风格描述实验路线和 characterization route，不提前报告结果。

### Logic chain
1. 采用 laser cladding 作为 VC 系列成分的实验验证场景。316L 是 validation substrate，不是主创新对象。
2. 粉末路线采用 FeCoNiCr 等原子基粉 + Fe/Co/Ni/Cr/Al/Ti 调控粉。所有配方均为 nominal powder recipes。
3. 明确 composition transfer 逻辑：nominal design → laser-cladding dilution → actual coating composition。
4. 单道实验用于筛查成形连续性、裂纹、孔隙、熔宽/熔深、dilution rate 和初步硬度。
5. 多道/双层样用于正式 EDS/EPMA、XRD、HV map 和 TEM 表征。
6. VC-2、VC-3、VC-4 服务 L1₂-targeted validation。
7. VC-1、VC-5、VC-6 服务 transferability validation。
8. 若要讨论 L1₂，必须依赖 TEM/SAED/HRTEM/STEM-EDS。
9. 若没有标准拉伸延伸率，力学响应应写为 hardness response、coating integrity、crack resistance 或 ductility-informed indicators。

### Key sentences
- Laser cladding 被用作验证场景，而不是本文创新本身。
- Nominal powder composition 只定义设计输入，actual coating composition 必须由 EDS/EPMA 确认。
- 低稀释率控制是连接 nominal design 与 actual coating composition 的关键实验边界。
- L1₂-targeted validation 需要 TEM-based evidence；没有 TEM 不能写 L1₂ 已被证明。
- 若 L1₂ 未被观察到，实验仍可通过 composition transfer、phase constitution 和 mechanical response 检验框架可迁移性。

### Claim boundary
- 不写实验已完成，除非后续真实数据支持。
- 不把 316L 写成主创新。
- 不用 nominal powder recipe 代替 actual coating composition。

---

## 4. Results and discussion

## 4.1 Data adequacy and task-role support

### Title
Data adequacy and task-role support

### Section positioning
本节只报告 data readiness，目标是证明 task system 能支持 multi-objective screening。

### Logic chain
1. 展示各任务的数据覆盖、标签分布、样本规模和 release QA。
2. 说明每个任务如何对应 Section 2 中的一条 evidence line。
3. 说明数据体系足以支撑 screening，而不是只服务单一模型。
4. 对 EL-good 和 phase-risk 的解释边界再次收束：它们是安全边界信号，不是直接实验结论。
5. 为 4.2 模型性能与 4.4 VC 选择铺垫。

### Key sentences
- Data readiness 不是简单样本数量，而是任务覆盖和证据角色是否匹配。
- 数据释放和 QA 结果确保不同证据级别没有混入同一主线。
- 本节说明数据能支撑筛选问题，下一节说明模型输出是否可靠。
- EL-good 和 phase-risk 的角色在本节被限定为安全边界信号。
- 本节不讨论 VC 优先级。

---

## 4.2 Screening performance of feature-optimized models

### Title
Screening performance of feature-optimized models

### Section positioning
本节报告 model performance as screening evidence，不写成实验验证。

### Logic chain
1. 展示 feature optimization 前后性能变化。
2. 展示不同任务的 benchmark 结果和最终 model-feature configuration。
3. 展示 OOF parity、residual 和 error quantile。
4. 展示 tuning audit，作为路线稳健性证据。
5. 得出结论：feature-optimized models 具有作为筛选证据的能力。
6. 不写 coating validation，不写 VC 实验成功。

### Key sentences
- Feature-optimized models 的价值是提供可靠筛选信号，而不是直接输出实验结果。
- OOF 误差结构比单一指标更适合评估模型是否可用于候选筛选。
- tuning audit 只作为模型路线稳健性检查，不改变冻结筛选结果。
- 各任务模型性能共同支撑 multi-evidence prioritization。
- 本节的结论限定在 screening performance。

### Figure plan
Fig. 5. Screening performance of feature-optimized models

Recommended panels:
- task-wise benchmark
- feature optimization effect
- OOF parity / residual
- error quantile
- compact tuning audit summary

---

## 4.3 Descriptor interpretation and applicability domain

### Title
Descriptor interpretation and applicability domain

### Section positioning
本节解释模型行为和预测边界，不宣称机制已被证明。

### Logic chain
1. 展示 descriptor importance。
2. 讨论 VEC、atomic size mismatch、modulus mismatch、BCC/B2 stabilizer、Cr–Al interaction 等描述符是否符合材料直觉。
3. 展示 OOD、calibration、uncertainty flags 或 applicability-domain map。
4. 说明 OOD 候选不是被模型认证，而是需要实验闭环。
5. 为 4.4 选择 VC 提供解释性和边界依据。

### Key sentences
- Descriptor interpretation 用于检查模型是否依赖材料上有意义的信号，而不是证明机制。
- 描述符解释不提供 L1₂、B2 或 phase constitution 的直接证据。
- Applicability-domain evidence 使外推风险显性化。
- OOD 候选不是被模型认证的候选，而是需要实验闭环的候选。
- 本节提供解释性和边界，而不是候选成功结论。

### Figure plan
Fig. 6. Descriptor interpretation and applicability-domain evidence

Recommended panels:
- descriptor importance distribution
- mean absolute contribution summary
- descriptor dependence
- applicability-domain / OOD summary

---

## 4.4 Selection of validation compositions

### Title
Selection of validation compositions

### Section positioning
这是核心 screening-result section。只使用当前主线，不出现历史路线或已舍弃方法。

### Logic chain
1. 从 FeCoNiCrAlTi virtual composition library 出发。
2. 展示 Pareto front assignment，说明多目标空间中存在大量非支配候选。
3. 说明仅靠 Pareto front 不足以得到实验样品，因此加入 reference-profile consensus。
4. 展示 weight-sensitivity consensus，说明 VC 选择不是单一权重偶然结果。
5. 展示当前框架内部的 ablation，说明 phase compatibility、ductility safety、chemistry plausibility 和 applicability-domain evidence 都参与了 VC 形成。
6. 展示 VC-1 至 VC-6 和 VC-S1。
7. 将 VC 分为两条实验路径：VC-2/VC-3/VC-4 服务 L1₂-targeted validation；VC-1/VC-5/VC-6 服务 transferability validation；VC-S1 作为 composition-space reference。
8. 不使用过强的最优性语言。

### Key sentences
- Pareto front assignment reveals a broad non-dominated region, so candidate selection requires additional profile consensus.
- Reference-profile consensus reduces dependence on a single arbitrary weighting scheme.
- Ablation results show that phase compatibility, ductility safety, chemistry plausibility and applicability-domain evidence all contribute to VC selection.
- The selected VC series should be interpreted as validation compositions, not final experimental conclusions.
- The VC set is designed to support both L1₂-targeted validation and transferability validation.

### Figure plan
Fig. 7. Selection map of validation compositions

Recommended panels:
- virtual composition library
- Pareto front assignment
- reference-profile consensus
- evidence-line contribution / role assignment
- selected VC map

### Table plan
Table 2. Role-defined validation compositions

Recommended columns:
- VC ID
- nominal at.% composition
- validation role
- evidence-line support
- precipitation-readiness tag
- chemistry-plausibility note
- applicability-domain flag
- validation objective

---

## 4.5 Composition transfer and phase constitution

### Title
Composition transfer and phase constitution

### Section positioning
这是第一个实验验证结果章节。必须先验证 actual composition，再讨论 phase constitution 或 properties。

### Logic chain
1. 通过 EDS/EPMA 确认 actual coating composition。
2. 计算 nominal-to-actual deviation 和 dilution rate。
3. 若可能，加入 dilution tolerance：稀释后 VC 是否仍处于合理成分区间或相风险区间。
4. 通过 XRD 分析 phase constitution。
5. 将实际相组成与 VC role 对照：precipitation-targeted、phase-conservative、ductility-preserving 等角色是否体现预期趋势。
6. 不写相含量定量结论，除非有可靠定量方法。
7. 这一节为力学响应和机制讨论提供实验基础。

### Key sentences
- Composition transfer 是涂层验证的第一层，而不是实验细节。
- Nominal powder recipe cannot be treated as actual coating composition.
- Dilution tolerance 决定模型设计能否迁移到 laser-clad coating 场景。
- Phase constitution 必须由 XRD/TEM/EDS 联合支撑。
- phase-risk 只能和实验相组成做方向性对照，不能写成相含量定量预测。

### Figure plan
Fig. 8. Composition transfer in laser-clad validation compositions

Recommended panels:
- EDS/EPMA composition map
- nominal vs actual composition
- dilution rate
- line scan / area scan

---

## 4.6 Mechanical response and crack resistance

### Title
Mechanical response and crack resistance

### Section positioning
本节报告 hardness、coating integrity、crack resistance 和 mechanical response。如果后续有标准 tensile 或 micro-tensile data，可讨论 strength–ductility balance；否则措辞必须保持保守。

### Logic chain
1. 展示 HV / hardness map。
2. 展示裂纹、孔隙、压痕裂纹或涂层完整性。
3. 若有 YS/UTS/EL 或微力学数据，再展示 strength–ductility 关系。
4. 如果没有直接延伸率，EL-good 对应 crack-resistance-related indicators。
5. 对照 VC role 解释：VC-1 是否表现出综合响应，VC-6 是否体现更好的裂纹安全趋势，VC-2/VC-3/VC-4 是否支持析出靶向路径。
6. 不能仅凭硬度提升写 strength–ductility synergy。

### Key sentences
- Hardness enhancement supports first-round strengthening validation, but not strength–ductility synergy by itself.
- Crack density, indentation cracking and coating integrity provide practical proxies for ductility-informed safety in coating validation.
- EL-good is evaluated through crack-resistance-related indicators unless direct tensile ductility is available.
- VC roles help explain mechanical response differences across compositions.
- The mechanical response must be interpreted together with actual composition and phase constitution.

### Figure plan
Fig. 9. Mechanical response of validation compositions

Recommended panels:
- hardness map
- coating cross-section / crack observation
- HV comparison
- optional strength–ductility plot if data available

---

## 4.7 Mechanistic interpretation and transferability criteria

### Title
Mechanistic interpretation and transferability criteria

### Section positioning
这是最终讨论章节，保留两个有效 outcome paths：L1₂-targeted mechanism closure 或 transferability validation。

### Logic chain
1. If TEM/SAED/HRTEM/STEM-EDS resolves L1₂/γ′, discuss precipitation-assisted strengthening and connect it with VC-2/VC-3/VC-4 precipitation-readiness tags and mechanical response.
2. If L1₂ is not observed and FCC/BCC/B2 or other non-equilibrium structures appear, discuss laser-cladding rapid solidification, substrate dilution and processing history.
3. If results deviate from precipitation-targeted expectation, do not frame it as model failure. Frame it as processing context reshaping composition–phase–property relationships.
4. Descriptor interpretation, chemistry tags and phase-risk can only provide design logic; they cannot provide mechanism proof.
5. Final design criteria should summarize which evidence combinations reliably guide FeCoNiCrAlTi validation compositions.

### Key sentences
- If L1₂ precipitates are resolved by TEM, they provide the strongest mechanistic closure for precipitation-assisted strengthening.
- If L1₂ is not resolved, the validation outcome can still support transferability through composition transfer, phase constitution and role-dependent mechanical response.
- Laser cladding introduces non-equilibrium processing histories that may shift phase-selection pathways away from equilibrium expectations.
- Descriptor interpretation and chemistry tags cannot substitute for microstructural evidence.
- The final design criteria should explain which evidence combinations are reliable for FeCoNiCrAlTi validation compositions.

### Claim boundary
- 只有 TEM/SAED/HRTEM/STEM-EDS 支撑后，才能写 L1₂-related precipitate evidence。
- 若未观察到 L1₂，仍可讨论 transferability validation，但不能写机制闭合。

---

## 5. Conclusions

### Title
Conclusions

### Logic chain
1. 总结本文建立 multi-objective collaborative screening framework。
2. 总结框架整合 strengthening benefit、strength threshold、ductility-informed safety、phase compatibility 和 applicability-domain evidence。
3. 总结 feature-optimized surrogate models 支撑多条 evidence lines。
4. 总结 validation-composition prioritization 从 virtual composition library 中筛选 VC 系列。
5. 总结实验验证围绕 composition transfer、phase constitution、mechanical response 和 mechanism / transferability criteria 展开。
6. 根据最终实验结果，收束为 L1₂-targeted mechanism closure 或 transferability validation。
7. 明确 VC 是 validation compositions，不是计算阶段的最优性声明。

### Key sentences
- This work establishes a multi-objective collaborative screening framework for FeCoNiCrAlTi validation compositions.
- The framework integrates strengthening benefit, strength threshold, ductility-informed safety, phase compatibility and applicability-domain evidence.
- The selected VC series provides role-defined validation compositions for experimental closure.
- L1₂-targeted validation provides the mechanistic ceiling, while transferability validation provides a robust experimental path when the target precipitate is not resolved.
- The conclusions are framed around validation-priority design, not global alloy optimality.

---

## Experiment planning block

### Logic chain
1. 实验候选来自当前 multi-objective collaborative screening framework。
2. 主文使用 VC-1 至 VC-6；内部编号不进入主文叙事。
3. VC-2、VC-3、VC-4 服务 L1₂-targeted validation。
4. VC-1、VC-5、VC-6 服务 transferability validation。
5. VC-S1 作为 composition-space reference。
6. 粉末路线为 FeCoNiCr 基粉 + Fe/Co/Ni/Cr/Al/Ti 调控粉。
7. 新主线需要 Co 粉。
8. 所有配方是 nominal powder recipes，actual coating composition 由 EDS/EPMA 确认。
9. 单道 7 × 2 = 14 条，用于工艺窗口和成分转移初筛。
10. 多道样优先 VC-1、VC-2、VC-3、VC-4；资源允许加入 VC-6。

### Experimental candidate table
| Manuscript ID | Nominal at.% composition | Experimental role |
|---|---|---|
| VC-1 | Fe25Co19Ni23Cr23Al4Ti6 | Pareto-prioritized validation composition |
| VC-2 | Fe18Co15Ni29Cr24Al7Ti7 | L1₂-targeted validation composition |
| VC-3 | Fe22Co15Ni35Cr18Al5Ti5 | Precipitation-targeted validation composition |
| VC-4 | Fe22Co21Ni32Cr16Al4Ti5 | Phase-conservative validation composition |
| VC-5 | Fe24Co20Ni23Cr23Al4Ti6 | Local-perturbation validation composition |
| VC-6 | Fe20Co16Ni34Cr24Al4Ti2 | Ductility-preserving validation composition |
| VC-S1 | Fe19Co16Ni28Cr23Al6Ti8 | Composition-space reference |

### Key sentences
- VC 编号用于论文和实验设计，内部 artifact ID 只用于项目追踪，不进入主文叙事。
- VC-2、VC-3 和 VC-4 是 L1₂-targeted validation 的核心候选。
- VC-1、VC-5 和 VC-6 用于检验筛选框架在真实涂层制备中的迁移能力。
- nominal powder recipe 不能等同 actual coating composition。
- Co 粉是新主线配粉的必要新增项。

