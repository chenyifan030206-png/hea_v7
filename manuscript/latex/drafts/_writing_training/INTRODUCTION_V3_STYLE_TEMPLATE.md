# Introduction V3 Style Template

## 1. Full V3 Introduction LaTeX text

```latex
\section{Introduction}
\label{sec:introduction}

高强合金设计长期受限于强度、延性和相稳定之间的耦合折中。提高晶格阻碍、调控相变或引入析出相通常能够提升承载能力，但这些强化路径也可能削弱塑性耗散、放大局部应变集中，或引入新的相不稳定性。近年来关于高熵合金强韧化和化学不均匀性的研究进一步表明，真正有效的成分设计不能停留在单一性能峰值，而必须在强化机制、变形容限和相选择之间建立可验证的平衡关系\cite{MaLiu2024_ChemicalInhomogeneity}。相稳定性调控和多相协同已经被证明可以缓解部分强韧性矛盾，但这也意味着合金设计必须同时面对成分、组织和性能之间更强的耦合\cite{Li2016_TRIPHEA}。

高熵合金（high-entropy alloys, HEAs）和多主元合金（multi-principal-element alloys, MPEAs）为这种耦合设计提供了更大的成分自由度。多个主元在相近浓度范围内共同构成基体，使传统合金难以覆盖的成分--相结构--力学响应组合成为可能\cite{Yeh2004_HEA,Cantor2004_Equiatomic}。然而，自由度的增加并不自动转化为可用性能。随着主元数和合金化变量增加，短程有序、析出行为、相稳定性和加工敏感性会共同改变性能边界，使经验式单变量调控越来越难以可靠筛选候选成分\cite{George2019_NatRev}。

FeCoNiCrAlTi 体系正位于这一设计张力的中心。Fe、Co、Ni 和 Cr 可以构成典型的多主元基体，Al 和 Ti 则为有序相和析出强化提供了清晰的合金化抓手。针对 Al--Co--Cr--Fe--Ni--Ti 及 CoCrFeNi--AlTi 相邻体系的研究显示，Al/Ti 含量和比例能够调节 \(\gamma^\prime\)/L1$_2$ 相关析出窗口\cite{Joseph2022_AlTiWindow}，并可用于设计热稳定的析出强化 HEA 成分\cite{Joseph2021_ComputationalAlCoCrFeNiTi}。与此同时，Al/Ti 合金化也可能引入 B2 等竞争析出相，使强化潜力与相兼容性之间形成新的折中\cite{Xu2022_CoCrFeNiAlTiPrecipitation}。因此，FeCoNiCrAlTi 不应被视为简单的 Al/Ti 增强体系，而更适合作为检验多目标协同筛选策略的机会--风险耦合成分空间。

机器学习（machine learning, ML）为高维合金空间的快速压缩提供了重要工具，并已用于 HEA 性能预测、相设计和候选发现\cite{Wen2019_HEAML,Rao2022_MLHEADiscovery}。近期面向强韧合金的 ML 设计工作也表明，数据驱动模型只有与材料知识和实验闭环结合，才能从预测工具转化为可信的成分设计路径\cite{Sohail2025_FeNiCoAlTaML}。对于 FeCoNiCrAlTi 这类 Al/Ti 敏感体系，问题并不只是获得更高的预测精度；如果将模型输出直接压缩为单目标排序或黑箱总分，强化信号很容易掩盖延性安全、相兼容性和适用域边界。因而，更关键的是把不同模型任务产生的异质信息组织为可审查的筛选证据。

基于这一思路，本文构建了 multi-objective collaborative screening framework。该框架将特征优化后的 surrogate evidence 分解为强化收益、强度阈值、延性安全、相兼容性和适用域边界等互补证据线路，而不是把所有输出合并为一个不透明的性能分数。材料描述符和基准化建模为这些 surrogate outputs 提供可追踪的计算基础\cite{Ward2016_GeneralPurposeDescriptors,Dunn2020_Matbench}；在此基础上，Pareto-guided prioritization 与 reference-profile consensus 被用于处理不同证据线路之间的冲突。由此得到的不是计算意义上的最优合金，而是一组具有明确实验角色的验证成分（validation compositions, VCs）。

所筛选的 VCs 进一步通过激光熔覆路线进入实验验证。部分成分用于检验 Al/Ti 相关 L1$_2$/\(\gamma^\prime\)-targeted strengthening 可能性，另一部分则用于考察筛选逻辑在实际涂层制备中的迁移能力。激光熔覆为 HEA 涂层提供了快速凝固和基板稀释共同作用的制备环境，因此也要求候选成分在成分转移、相组成和力学响应层面接受实验约束\cite{Gong2023_LaserCladdingOverview,Kaspar2023_LaserCladdedAlCoCrFeNiTi}。通过将多目标 ML 筛选、角色化验证成分和涂层实验闭环连接起来，本文旨在评估 FeCoNiCrAlTi 成分空间中强韧化机会的可验证边界。
```

## 2. Citation-use lessons

- Citations must attach to specific claims rather than decorate a paragraph.
- Avoid a fixed “three references per paragraph” pattern. Use one reference when one precise source is enough; split clusters when claims differ.
- System-specific claims require system-specific or adjacent-system references.
- Method references should not overtake the Introduction narrative. In the Introduction, cite methods only to support why the framework is traceable, not to teach the method.
- Citation order should be checked in the rendered PDF, not only in the `.tex` source.

## 3. Language-style lessons

- Use Chinese-first scientific narration. Keep English terms only when they function as recognized method or field names.
- Reduce English term stacking in long clauses.
- Avoid planning or audit tone. Claim boundaries should shape the sentence, not appear as checklist language.
- Each paragraph must push the argument forward:
  - P1: field-level trade-off;
  - P2: HEA/MPEA freedom and complexity;
  - P3: FeCoNiCrAlTi as opportunity-risk testbed;
  - P4: ML usefulness and limitation;
  - P5: framework contribution;
  - P6: VC validation route.

## 4. Claim-boundary lessons

- VC is validation composition, not optimum alloy.
- L1$_2$/\(\gamma^\prime\) is a targeted mechanism path, not proven before TEM.
- Laser cladding is the validation route, not the opening motivation.
- ML outputs are screening evidence and must be connected to experimental closure.
- Nominal design targets must not be treated as actual coating composition in later sections.
