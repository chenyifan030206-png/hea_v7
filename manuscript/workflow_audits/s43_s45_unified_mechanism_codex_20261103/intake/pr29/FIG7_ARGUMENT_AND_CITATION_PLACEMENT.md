# §4.3 Figure 7 图像与论证链第一阶段审核（仅研究资料，非正文改稿）

**基准**：PR #28 `f75c3797c13e77a641d80229b9dbd6be39e7d930`；活动文件 `manuscript/latex/sections/04_results_discussion.tex`；`manuscript/latex/figures/fig7/fig7.tex` 及所指 Fig7 PNG。历史本地审计 `manuscript/workflow_audits/_ml_manuscript_data_package_v1/13_SHAP_PHYSICS_AND_LEAKAGE_SANITY_SUMMARY.md` 仅已较完整核对 HV regression，不能自动推及其他五个任务。这个阶段**不修改正式 TeX、图片、BibTeX、PDF**。

## 1. Figure 7 的核心论点

**为什么六个预测任务的描述符贡献存在共性与差异；这些差异在强化、高强度阈值、延性安全和相兼容性评价中各有什么作用？**

按图件和已定稿的 §4.2 问题逐层展开：

| 图 | 必须先读的视觉信息 | 可支持的分析 | 文献用途 | 未获得证据不得写 |
| --- | --- | --- | --- | --- |
| (a) HV regression | 真实排序前3: FCC_stabilizer_sum #1、BCC_B2_stabilizer_sum #2、shear_modulus_GPa_weighted_std #3；第4 VEC；第6 radius std；第7 δ | 相倾向/模量与尺寸差异共同进入硬度模型；并与 Fig6a 硬度连续性和尾部误差相联系 | Varvenne et al. FCC固溶强化理论作为对应的物理**背景** | 不能因为 SHAP 显著就判定发生B2/固溶强化；不能把平均半径当成错配或以 rank1直接证明 FCC 是高硬度源 |
| (b) HV-high | 核对顶部特征具体顺序、正负贡献颜色与 0.5 模型阈值 | 同样硬度样本派生的分类决策与回归任务为何关注不同特征 | 本任务是自己的图，不必为分类 SHAP 添加综述文献 | 不能把两条硬度任务当两批独立合金 |
| (c) YS-high、(d) UTS-high | 按 fig7.tex 标签顺序 **c=YS、d=UTS**，核对图像真实排版和源码，测试温度是否占高位、符号方向 | 文献数据库中温度/测试背景对高强度预测的作用，再检查两项强度任务差异 | Giles et al. 2022 实际 SHAP 以 test temperature 为首位并有 δ/G相关特征，适合做定向比较 | 不能宣称模型已经做过因果性的“测试条件校正”，不能由 SHAP 推断YS屈服机制vsUTS持续硬化机制已验证 |
| (e) EL-good | 确认 test temperature、elastic mismatch、radius/melting point 排序、依赖图区间及数据稠密度 | 延性任务与硬度任务的描述符贡献不同，并与 Fig6c 79个假阳性相衔接 | 如需材料机理只用具体变形实验；没直接证据则不用引文 | 不能把 “较高/较低δ必然改善延性” 当成结论；SHAP依赖图高端稀疏时不描述稳定趋势 |
| (f) phase-risk | 全局 SHAP 与逐类别 SHAP 严格分开；需核对 labels B2/L1₂/Laves 的真实 top features、概率输出、基线与聚合权重 | VEC等总体特征与各相标签的差别；Al/Ti/Ni 的相兼容性解释 | Lee et al.2022 class-specific local explanation；Tao et al.2025 FCC+L1₂ 元素/SHAP→候选→实验；JMRT Ti-x coating 相表征 | 全局 SHAP 正负号不得说是某一具体相形成风险；不能将 Ti/B2/Laves 的外部表征推成 A–D 的实测相 |
| 总结 | 选跨任务真正重复的物理描述符，区分相/机械/测试背景 | T1–T4 为不同性质的模型线索 → 4.4 候选适用域 | 不在总结处机械堆3–4篇综述 | 不直接写成“证明L1₂纳米共格析出”或“高相预测一定有利于强塑” |

## 2. 引文作用与具体放置（文献从论点出发，不在段尾堆作者）

1. **读图方法/定义**：第一段 SHAP attribution 是模型预测分解，可使用原始方法来源 Lundberg & Lee 2017（仓库既有 `Lundberg2017_SHAP`）；若方法已在 Methods 充分解释，则尽可能少重复；Chen et al.2023 仅用于具体算法估计差异时才必要。
2. **物理依据式（先陈述观点后引）**：讨论 `shear_modulus_std`、`atomic_radius_std`、`delta` 时，先引用真实理论支持“局域溶质尺寸/弹性失配影响位错阻力和固溶强化” `\cite{Varvenne2016_StrengtheningFCC}`，再单独指出“本研究的 SHAP 将这些量列为预测特征”。原理论不支持图中任何具体非单调极值。
3. **真实对照式（作者+材料+方法+发现）**：YS/UTS 段可以写“Giles等在难熔高熵合金**温度依赖压缩屈服强度**预测中，通过SHAP将测试温度识别为最重要的描述符”，如文句需要比较再用 `\cite{Giles2022_RHEA}`，而不是引来证明“本模型温度已校正/YS-UTS机制差异”。该来源已在前三章引用，**只有支撑新主张才复用**。
4. **局部/逐标签解释式（直接提炼结论）**：“对相分类而言，全局重要性难以反映不同相类别的贡献差异，逐类解释可补充这种信息”可由 Lee等2022 原始 MPEA 相分类工作支持；在 Figure7f 标签分析开始前/图像共性与差异段后引用 `\cite{Lee2022_PhaseClassInterpretability}` **建议键尚未加入 Bib**。
5. **外部实验验证式（作者+实际合金+表征结果）**：Tao 等2025 在多主元超合金中将 L1₂/其它相两套分类模型的 SHAP 窗口转为具体成分/经验指标规则，并制备12组候选通过相表征验证“FCC+L1₂”；这是“如何把模型描述符与实验验证衔接”的直接范例。可在 Fig7f /结尾一处引用，**绝对不能用其特定 VEC、Ti at.%阈值当本文普遍范围**。
6. **Ni–Al–Ti、B2/L1₂、Laves 具体材料证据**：2025 JMRT 激光熔覆 AlCoCrFeNiTi_x 的 Ti系列显示 B2 与 Laves 等相组织转变；与本项目化学/工艺直接相近，优先审查实验XRD/SEM细节和真实 JIF，再在逐标签 Ni/(Al+Ti)、Ni×Al 段引用。2025 Gao等 Ni-22Al-7Ti 共晶 B2-NiAl+L1₂-Ni3Al是更直接的相结构对照，但**是 NiAlTi 共晶、非 HEA、非涂层、压缩性能**，除非确实需要对比有序相化学，否则不必入正文。
7. **独立本研究结果**：所有 SHAP 实际排名、依赖曲线、贡献范围、T1–T4响应均应首先引用 Fig7及项目原始结果，**不需要外部文献证明自身图像**。多篇文献共同支持普通规律时允许观点式 `\cite{...}`，具体不同材料或独特实验结果则使用作者式句子，不能把两种写法机械固定。

## 3. 从高质量论文中学引用如何融入结果

- Giles et al., npj Computational Materials 8, 235 (2022) Fig.2：先展示自己的温度依赖屈服模型SHAP，再将测试温度、原子错配等观察与已有物理背景联系；对本研究最有借鉴价值的是“图上结果为主、文献只支撑解释”的组织方式。
- Lee et al., npj Computational Materials 8, 25 (2022), Discussion：区分 global importance 与 phase-specific local explanation，其引用支撑方法/研究背景，主发现由 Fig2–7 和独立相分类数据承担；其**多类别任务不同于我们的多标签相风险**。
- Tao et al., npj Computational Materials 11, 99 (2025), Results Figs3–4, Experimental Section/Figs5–8：用 SHAP 找成分/经验参数可行窗口，再核查数据库并实验制备候选。已查看论文，作者把自身数据规律、已有材料文献和实验验证分工明确；**不可在本文把 SHAP 直接转成未经实验证实的成分阈值**。
- Varvenne et al., Acta Materialia 118 (2016)理论支持固溶强化中失配与位错阻力的关系，但不涉及我方SHAP结果；同一原理不要在(a)、(b)、总结段各重引一次。

## 4. 需先解决的 source-of-truth 问题

- 旧 §4.3 共有约17个独立 citation keys、12个引文组，大量重复且有提前机械联系显微组织机理的风险；最小必要删重应在作者审批新4.3全文之后进行。
- 图7主图是 Fig7.png + figure wrapper，其分面素材是 `fig6_hv_reg_v3/` 和 `fig6_shap_panels_formal_final_v4/`；单独取 SVG 的大文件 GitHub connector 有时只能返回 empty content，**不能把未读到的 SVG 误报为“全部排名核对通过”**。
- 老审计的 HV regression rank 1: FCC_stabilizer_sum; rank 2 BCC_B2_stabilizer_sum; rank 3 shear_modulus_GPa_weighted_std; rank 4 VEC; rank 5 atomic_radius_weighted_mean; rank6 atomic_radius_weighted_std; rank7 atomic_size_mismatch_delta。其负/正方向来自相关性摘要，不等于每个 dependence window 的因果变化。
- 切忌把现行 4.3 对 `test temperature` 的分析写成已“校正不同测试环境”的因果模型；它是文献数据的模型输入特征，部署/候选筛选是否显式固定 test context 必须读 Methods。
- 没有当前原始 SHAP 特征矩阵之前，不能核对 Fig7(f) L1₂/B2/Laves 逐类 top feature 排名，也不可以把具体 Ni×Al、Ni/(Al+Ti) 的贡献说成已经实证相形成。
- Fig7 wrapper 标签顺序 (a) HV regression、(b) HV-high、(c) YS-high、(d) UTS-high、(e) EL-good、(f) phase-risk；注意旧 4.3 对 (c,d) 两个任务叙述先 UTS 后 YS，需要统一说明顺序，但不改变图片。
- 本研究实验主线 A–D，既有XRD观察FCC主峰不能视为证实L1₂/B2晶格衍射/析出。保持模型预测、文献机制和真实显微表征的三层区分。

## 5. 阶段边界
只提交 literature-pool、claim-to-evidence、引用位置建议和 Codex **read-only acquisition** 任务；本阶段不交付新的正式正文、不修改 fig7、model、refs.bib、PDF；作者另行确认论证链后，再生成整节中文润色稿，最终单独批准才提供Codex正式回填指令。
