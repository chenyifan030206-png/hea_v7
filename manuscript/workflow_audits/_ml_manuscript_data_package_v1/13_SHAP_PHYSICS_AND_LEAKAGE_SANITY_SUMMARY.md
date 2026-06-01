# SHAP physics / leakage sanity 摘要

## SHAP metadata
- task: 
- model: 
- subset: 
- n_samples: 
- n_features: 
- no_retraining: True
- candidate_ranking_used: False

## PHYSICS_SANITY_AUDIT.md 摘录
# HV Regression SHAP Physics Sanity Audit

## 1. Audit Scope And Boundary

本审计只针对 `performance_hv_regression` 的派生 SHAP artifact，用于后续 Results 4.3 的描述符解释规划。读取依据包括：

- `hv_regression_shap_summary.csv`
- `hv_regression_shap_metadata.json`
- `hv_regression_shap_values.csv`
- `hv_regression_feature_values.csv`
- Methods 3.2 的 claim-boundary、figure/table/data plan 和 seal audit 文件

边界：

- SHAP 只能作为 descriptor/model-behavior interpretation，不能作为 mechanism proof。
- 本审计支持 Results 4.3 planning，不生成 Methods 3.2 正文。
- 本审计不重训模型、不重新生成 SHAP、不创建图、不改动 ML artifact。
- `hv_regression_shap_metadata.json` 显示该 artifact 来自 frozen fitted ExtraTreesRegressor，`no_retraining=true`，`candidate_ranking_used=false`，样本数为 530，特征数为 50。
- 这里的 observed SHAP trend 来自 `hv_regression_shap_values.csv` 与 `hv_regression_feature_values.csv` 的同名特征相关方向；它反映模型行为，不等于因果机制。

## 2. Top Feature Classification Table

| feature | rank / mean(\|SHAP\|) | descriptor family | physical relevance | expected direction or trend | observed SHAP trend | judgment | manuscript use | forbidden claim |
|---|---:|---|---|---|---|---|---|---|
| FCC_stabilizer_sum | 1 / 21.363 | X_feconicralti_mechanism | FCC 稳定化倾向与硬度/相稳定设计相关，但在硬度任务中应谨慎解释 | 较高 FCC 倾向可能对应较软或更延性相稳定背景，方向依数据体系而定 | negative | supporting-only | SI or brief main-text contrast | 不能写成 FCC 相含量预测或硬度机制证明 |
| BCC_B2_stabilizer_sum | 2 / 17.222 | X_feconicralti_mechanism | BCC/B2 稳定化倾向与 Al/Ti 相关有序相、硬化潜力和 HEA 相选择有合理联系 | 较高 BCC/B2 stabilizer signal 可能提高硬度相关模型输出 | positive | reasonable | main text | 不能写成 B2/L1_2 proof 或相分数预测 |
| shear_modulus_GPa_weighted_std | 3 / 14.493 | X_phys_basic | 剪切模量差异可对应弹性错配和固溶强化相关描述符 | 较高 modulus mismatch 可能提高硬度相关模型输出 | positive | reasonable | main text | 不能写成直接证明强化机制 |
| VEC | 4 / 12.853 | X_phys_basic | VEC 是 HEA 相稳定和结构倾向常用描述符，与 FCC/BCC 倾向相关 | VEC 趋势可能呈体系依赖；高 VEC 不必然提高硬度 | negative | reasonable with caution | main text with caution | 不能写成单一 VEC 准则决定硬度或相结构 |
| atomic_radius_weighted_mean | 5 / 12.603 | X_phys_basic | 平均原子半径反映组成尺度背景，但物理指向弱于 mismatch 指标 | 方向可能受元素共线性和数据组成域影响 | negative | supporting-only | SI | 不能写成独立机制变量 |
| atomic_radius_weighted_std | 6 / 11.365 | X_phys_basic | 原子半径离散度与晶格畸变/尺寸错配有关 | 较高半径离散度可能提高硬度相关模型输出 | positive | reasonable | main text | 不能写成晶格畸变已被实验证明 |
| atomic_size_mismatch_delta | 7 / 10.198 | X_phys_basic | 尺寸错配是 HEA 固溶强化和相稳定讨论中的核心描述符之一 | 较高 size mismatch 可能提高硬度相关模型输出 | positive | reasonable | main text | 不能写成机制证明或涂层硬度验证 |
| metallic_radius_weighted_mean | 8 / 10.011 | X_phys_basic | 平均金属半径有组成背景意义，但与 atomic radius mean 信息重叠 | 无稳定预期方向；可能反映组成域 | weak/mixed | supporting-only | SI | 不能写成独立物理驱动因素 |
| valence_electrons_weighted_mean | 9 / 8.896 | X_phys_basic | 与 VEC 高度相关，具有相稳定背景意义 | 趋势可能与 VEC 相近且受共线性影响 | negative | supporting-only | SI | 不能重复强化 VEC claim 或写成机制证明 |
| metallic_radius_weighted_std | 10 / 8.100 | X_phys_basic | 半径分布离散度与 size mismatch 家族一致 | 较高离散度可能提高硬度相关模型输出 | not in requested trend set; likely supportive by family | supporting-only | SI | 不能写成额外独立机制 |
| proc_POWDER | 11 / 7.711 | X_processing_context | 工艺上下文变量可反映数据来源/制备差异，但对 FeCoNiCrAlTi nominal composition 解释不够直接 | 若粉末样本具有系统性硬度差异，模型可能利用该上下文 | positive | caution | SI or avoid in main text | 不能写成粉末路线本身证明候选硬度 |
| melting_point_K_weighted_std | 12 / 7.197 | X_phys_basic | 熔点离散度可反映元素热物性差异和组成复杂性 | 较高热物性差异可能与强化/相复杂度有关，但非直接机制 | positive | supporting-only | SI | 不能写成热力学机制证明 |
| Laves_risk_heuristic | 13 / 6.948 | X_feconicralti_mechanism | Laves 风险启发式可提醒脆性/相风险，但对 hardness 可能有正贡献与脆性风险共存 | 可能随硬质/脆性相风险提高而提高硬度输出 | positive | caution | SI or caution note | 不能写成 Laves 相预测、相分数预测或有益机制证明 |
| Cr_times_Al | 14 / 6.897 | X_feconicralti_mechanism | Cr-Al interaction 与 FeCoNiCrAlTi 体系中的相稳定/氧化/有序化背景有关，但不是直接实验证据 | 较高 Cr-Al interaction 可能被模型识别为硬度相关 composition interaction | positive | reasonable with caution | main text or SI | 不能写成 Cr-Al 机制已证明 |
| at_Cr | 15 / 6.514 | X_comp | Cr 含量对固溶强化、相稳定和涂层体系有组成意义 | 较高 Cr fraction 在该数据域中可能提高硬度相关输出 | positive | supporting-only | SI or brief main-text support | 不能写成单元素决定硬度 |

## 3. Main-Text Candidate Features

以下特征若在 Fig. 6 / Results 4.3 中使用，适合承担“descriptor-level sanity check”或“model-behavior consistency”功能，而不是机制证明功能。

| feature | presence | rank / mean(\|SHAP\|) | observed trend | main-text suitability | note |
|---|---|---:|---|---|---|
| BCC_B2_stabilizer_sum | present | 2 / 17.222 | positive | yes | 与 FeCoNiCrAlTi 中 Al/Ti/BCC-B2 相关硬化倾向有合理联系，但不能写成 B2/L1_2 证明。 |
| VEC | present | 4 / 12.853 | negative | yes, with caution | 可用于相稳定/电子结构描述符合理性讨论；趋势需写成模型行为，不写成单一准则。 |
| atomic_size_mismatch_delta | present | 7 / 10.198 | positive | yes | 与尺寸错配/固溶强化描述符族一致。 |
| atomic_radius_weighted_std | present | 6 / 11.365 | positive | yes | 与半径离散度、晶格畸变相关描述符族一致。 |
| shear_modulus_GPa_weighted_std | present | 3 / 14.493 | positive | yes | 与弹性模量错配和硬度相关描述符族一致。 |
| Cr_times_Al | present | 14 / 6.897 | positive | yes or SI | 可作为 FeCoNiCrAlTi-specific interaction descriptor，但必须谨慎，不能写成直接机制。 |

## 4. Supporting-Only Features

| feature | presence | rank / mean(\|SHAP\|) | observed trend | use boundary |
|---|---|---:|---|---|
| FCC_stabilizer_sum | present | 1 / 21.363 | negative | 可作为与 BCC/B2 signal 相对照的支持信号；不宜单独主导主文叙述。 |
| atomic_radius_weighted_mean | present | 5 / 12.603 | negative | 放 SI 更稳妥；平均量易与组成域共线。 |
| metallic_radius_weighted_mean | present | 8 / 10.011 | weak/mixed | 放 SI；与 atomic radius mean 信息重叠，物理方向不清。 |
| valence_electrons_weighted_mean | present | 9 / 8.896 | negative | 放 SI；与 VEC 重叠，避免重复 claim。 |
| melting_point_K_weighted_std | present | 12 / 7.197 | positive | 放 SI；可作为热物性差异支持，但不是主机制。 |
| at_Cr | present | 15 / 6.514 | positive | 放 SI 或主文一句支持；不能单元素化解释。 |

## 5. Caution Features

| feature | presence | rank / mean(\|SHAP\|) | observed trend | caution reason | recommended use |
|---|---|---:|---|---|---|
| proc_POWDER | present | 11 / 7.711 | positive | processing-context feature 可能混合数据来源、制备路线和样本域差异；对 FeCoNiCrAlTi nominal composition 的解释不是纯物理描述符 | SI or avoid in main-text interpretation |
| Laves_risk_heuristic | present | 13 / 6.948 | positive | 硬度正贡献可能来自硬质/脆性相风险相关模式；对 strength-ductility 或 validation-priority CAND 叙述需要谨慎 | SI with caution note |

## 6. Leakage / Non-Physical Feature Check

检查对象：`hv_regression_shap_summary.csv` 的 top 50 selected features、`hv_regression_shap_values.csv` header、`hv_regression_feature_values.csv` header、`hv_regression_sample_metadata.csv`。

| check item | present in selected feature columns? | evidence | judgment |
|---|---|---|---|
| row_id | no, except `release_row_id` identifier column outside feature set | SHAP/feature values CSV 第一列为 `release_row_id`，未出现在 `hv_regression_shap_summary.csv` feature list | not a selected model feature |
| sample_id | no | selected features 未见 `sample_id` | no evidence of leakage |
| source_id | no | selected features 未见 `source_id` | no evidence of leakage |
| split_flag | no | selected features 未见 `split_flag` | no evidence of leakage |
| target proxy | no obvious target proxy in top feature names | metadata 中 `oof_y_true/oof_y_pred` 位于 sample metadata，不在 SHAP feature columns | no direct target leakage observed |
| file-order artifacts | no selected feature indicating file order | `row_number` and `release_row_number` are in sample metadata, not SHAP feature list | no direct file-order leakage observed |
| deployment-only flags | no obvious deployment-only flag in selected features | selected features include `proc_POWDER`, `proc_CAST`, `is_room_temperature_test`; these are processing/context variables, not deployment-only ranking outputs | caution for context features, not direct leakage |
| candidate ranking outputs | no | metadata states `candidate_ranking_used=false`; selected features do not include score/ranking/CAND output columns | no evidence of ranking leakage |

结论：未发现明显 row/sample/source/split/target/ranking leakage feature。需要注意的是 `proc_POWDER`、`proc_CAST`、`is_room_temperature_test` 属于 processing/context feature，不能在 Results 4.3 中解释为 FeCoNiCrAlTi 成分机制。

## 7. Results 4.3 Writing Boundary

Allowed:

- descriptor-level sanity check
- model-behavior consistency with HEA descriptors


## 边界
- 可支持：descriptor-level sanity check、model-behavior consistency。
- 不能支持：SHAP proves mechanism、L1_2 proof、phase fraction prediction、coating validation。
