# SHAP 物理合理性审计

本审计基于 v2 冻结 HV regression 模型的逐样本 SHAP 派生结果。SHAP 仅用于描述符/模型行为解释，不作为机理证明。

## A. Top features summary

### FeCoNiCrAlTi mechanism-inspired
- 1. `FCC_stabilizer_sum`: mean(|SHAP|) = 21.363, mean SHAP = -4.536
- 2. `BCC_B2_stabilizer_sum`: mean(|SHAP|) = 17.222, mean SHAP = -0.528
- 13. `Laves_risk_heuristic`: mean(|SHAP|) = 6.948, mean SHAP = 0.872
- 14. `Cr_times_Al`: mean(|SHAP|) = 6.897, mean SHAP = -1.418

### physical/basic descriptors
- 3. `shear_modulus_GPa_weighted_std`: mean(|SHAP|) = 14.493, mean SHAP = -1.051
- 4. `VEC`: mean(|SHAP|) = 12.853, mean SHAP = 0.144
- 5. `atomic_radius_weighted_mean`: mean(|SHAP|) = 12.603, mean SHAP = -0.533
- 6. `atomic_radius_weighted_std`: mean(|SHAP|) = 11.365, mean SHAP = 1.352
- 7. `atomic_size_mismatch_delta`: mean(|SHAP|) = 10.198, mean SHAP = 0.912
- 8. `metallic_radius_weighted_mean`: mean(|SHAP|) = 10.011, mean SHAP = -0.140
- 9. `valence_electrons_weighted_mean`: mean(|SHAP|) = 8.896, mean SHAP = -0.729
- 10. `metallic_radius_weighted_std`: mean(|SHAP|) = 8.100, mean SHAP = 0.285
- 12. `melting_point_K_weighted_std`: mean(|SHAP|) = 7.197, mean SHAP = -0.434

### processing/context descriptors
- 11. `proc_POWDER`: mean(|SHAP|) = 7.711, mean SHAP = -0.505

### composition-related
- 15. `at_Cr`: mean(|SHAP|) = 6.514, mean SHAP = -0.023

## B. Physical plausibility

### `FCC_stabilizer_sum`
- Group: FeCoNiCrAlTi mechanism-inspired
- Trend sign from feature value vs SHAP: negative (correlation = -0.71)
- Plausibility: 该特征来自 FeCoNiCrAlTi 体系的机制启发描述符，适合用于讨论成分稳定化倾向与硬度响应之间的模型关联。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `BCC_B2_stabilizer_sum`
- Group: FeCoNiCrAlTi mechanism-inspired
- Trend sign from feature value vs SHAP: positive (correlation = 0.70)
- Plausibility: 该特征来自 FeCoNiCrAlTi 体系的机制启发描述符，适合用于讨论成分稳定化倾向与硬度响应之间的模型关联。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `shear_modulus_GPa_weighted_std`
- Group: physical/basic descriptors
- Trend sign from feature value vs SHAP: positive (correlation = 0.85)
- Plausibility: 该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `VEC`
- Group: physical/basic descriptors
- Trend sign from feature value vs SHAP: negative (correlation = -0.63)
- Plausibility: 该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `atomic_radius_weighted_mean`
- Group: physical/basic descriptors
- Trend sign from feature value vs SHAP: negative (correlation = -0.26)
- Plausibility: 该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `atomic_radius_weighted_std`
- Group: physical/basic descriptors
- Trend sign from feature value vs SHAP: positive (correlation = 0.76)
- Plausibility: 该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `atomic_size_mismatch_delta`
- Group: physical/basic descriptors
- Trend sign from feature value vs SHAP: positive (correlation = 0.82)
- Plausibility: 该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `metallic_radius_weighted_mean`
- Group: physical/basic descriptors
- Trend sign from feature value vs SHAP: weak/non-monotonic (correlation = 0.02)
- Plausibility: 该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `valence_electrons_weighted_mean`
- Group: physical/basic descriptors
- Trend sign from feature value vs SHAP: negative (correlation = -0.54)
- Plausibility: 该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `metallic_radius_weighted_std`
- Group: physical/basic descriptors
- Trend sign from feature value vs SHAP: positive (correlation = 0.81)
- Plausibility: 该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `proc_POWDER`
- Group: processing/context descriptors
- Trend sign from feature value vs SHAP: positive (correlation = 0.87)
- Plausibility: 该特征属于加工/测试语境信息，可能捕捉文献数据中的条件差异，主文中应谨慎处理。
- Interpretation strength: weak
- Writing decision: better written in Supplementary unless the manuscript explicitly discusses dataset context effects.

### `melting_point_K_weighted_std`
- Group: physical/basic descriptors
- Trend sign from feature value vs SHAP: positive (correlation = 0.84)
- Plausibility: 该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `Laves_risk_heuristic`
- Group: FeCoNiCrAlTi mechanism-inspired
- Trend sign from feature value vs SHAP: positive (correlation = 0.39)
- Plausibility: 该特征来自 FeCoNiCrAlTi 体系的机制启发描述符，适合用于讨论成分稳定化倾向与硬度响应之间的模型关联。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `Cr_times_Al`
- Group: FeCoNiCrAlTi mechanism-inspired
- Trend sign from feature value vs SHAP: positive (correlation = 0.88)
- Plausibility: 该特征来自 FeCoNiCrAlTi 体系的机制启发描述符，适合用于讨论成分稳定化倾向与硬度响应之间的模型关联。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

### `at_Cr`
- Group: composition-related
- Trend sign from feature value vs SHAP: positive (correlation = 0.85)
- Plausibility: 该特征直接来自组成空间，可用于解释模型对特定元素或组成组合的敏感性。
- Interpretation strength: moderate
- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.

## C. Potential warning signs
- Processing/context descriptors appear in the top-15 list. They are not necessarily leakage, but they may reflect literature-condition structure rather than intrinsic alloy chemistry.
- Several top descriptors are correlated alloy-statistics quantities. Individual feature ranking should not be overinterpreted as independent physical causality.
- Non-monotonic or weak trends should be described as model-response patterns, not as physical thresholds.

## D. Writing boundary
- Main text: descriptor groups and top physically interpretable descriptors may be discussed as model-behavior evidence.
- Supplementary: full top-15 feature list, context-descriptor caveats, and dependence grids.
- 不应把 SHAP 描述为机理的直接证明，也不应把它写成析出相已经完成验证。

## E. Recommended descriptor interpretation wording
- SHAP 分析表明，HV 回归模型主要依赖相稳定化相关描述符、弹性/尺寸错配统计量以及部分组成特征。
- 模型响应趋势显示，若干 FeCoNiCrAlTi 机制启发描述符与预测硬度变化存在可解释关联。
- 这些结果支持描述符层面的模型行为解释，而不是对具体强化机制的直接证明。
- 对于 processing/context 描述符，应将其理解为文献数据条件差异的控制信息，而非材料本征机制。
- 依赖图中的趋势线用于显示模型响应方向，不应写作临界物理阈值。
- 组成相关特征的贡献说明模型对 Al/Ti/Cr 等设计变量具有敏感性，但实际组织和相构成仍需实验表征确认。
- 物性统计量的重要性与固溶强化、尺寸错配和电子结构描述符在 HEA 设计中的常见作用相一致。
- 描述符解释结果为 CAND 设计提供可追溯依据，但候选性能仍需 316L 激光熔覆后的实验验证。