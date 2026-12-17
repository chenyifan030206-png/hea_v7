# S4 experimental supplement — B/C/A addendum

Status: AUTHOR_ACCEPTED_CHAT_TEXT / NOT_CODEX_INTEGRATED. Source: 2026-12-10 approved chat. Combine with SI_S4_G_D_ADDENDUM.md; merge overlapping tables rather than duplicate. This is text and data extraction plan, not evidence of generated CSVs.

## S4.3 Elemental composition and derived material descriptors

Table S. Measured elemental compositions and composition-derived descriptors of the validation alloys.

| 参数 | D | B | A |
|---|---:|---:|---:|
| 实际Ti（at.%） | 1.90–2.05 | 7.97 | 3.82–4.52 |
| 实际Al+Ti（at.%） | 5.61–5.98 | 12.05 | 7.49–7.56 |
| 实际Fe（at.%） | 22.32–22.96 | 29.32 | 28.69–33.35 |
| 代表测区尺寸错配（%） | 3.62 | 5.14 | 4.19 |
| VEC | 8.040–8.054 | — | 8.019–8.099 |

C暂不加入这张实际成分对比表，待其可对应测区的完整定量数据得到核对后再补充。B的数据对应单个代表性测区，A和D的部分结果为三个测区的范围，不应将二者混淆为同一种统计口径。

B与C名义成分的描述符单独整理：

| Descriptor | B | C |
|---|---:|---:|
| Fe/Co atomic ratio | 1.316 | 1.200 |
| Al+Ti (at.%) | 10 | 10 |
| Atomic radius std. (pm) | 6.082 | 6.085 |
| Shear modulus std. (GPa) | 21.909 | 21.921 |

## S4.4 Comparative tensile-response analysis

为进一步分析各组合金在塑性变形过程中的承载响应，从原始工程应力–应变曲线中提取代表性应变位置对应的工程应力，并比较不同应变区间内的应力增量。对于具有不同初始屈服水平的合金，屈服后工程应力增长及其持续范围能够反映材料在塑性变形阶段的宏观承载特征。

结合屈服强度、屈服后工程应力增量、抗拉峰值对应应变及拉伸吸收功密度，进一步比较不同凝固组织条件下初始强化与后续承载之间的关系。各项曲线分析结果及完整数值记录见对应 Supplementary Data。

Table S. Comparison of the post-yield tensile responses of alloys A–D.

| Parameter | D | B | C | A |
|---|---:|---:|---:|---:|
| Post-yield stress increment (MPa) | 333.63 | 94.77 | 318.59 | 375.16 |
| Relative stress increase (%) | 86.83 | 14.67 | 55.11 | 56.40 |
| Peak strain (%) | 35.3408 | 0.5981 | 8.4979 | 24.3221 |
| Stress increment between approximately 1% and 2% strain (MPa) | 19.07 | — | 63.52 | 40.30 |
| Tensile energy absorption (MJ/m³) | 265.63 | 2.73 | 68.90 | 246.34 |

该表集成时可以与S4.1的机械性能汇总表合并，避免SI内部再次产生重复。核对相对增幅的精确算式及舍入；任何实际不一致只记录，不静默覆盖。

## Supplementary Data extraction plan

| 建议文件 | 内容 |
|---|---|
| Data_S15_mechanical_properties.csv | 硬度、标准差、拉伸指标及派生参数 |
| Data_S16_eds_compositions.csv | 原始测区定量结果及六元素归一化成分 |
| Data_S17_composition_descriptors.csv | 名义及实际成分对应的材料描述符 |
| Data_S18_tensile_response_analysis.csv | 代表性应变采样点、应力增量及积分结果 |

从真实冻结原始记录提取；不重新生成或修改实验数据。C缺失数据、4%/6%应变等完整采样值、原始EDS坐标只从真实数据读取；缺失标 PENDING 并记录原因，不能编造。
