# Section 3.4 — revised Methods working draft (2026-10-28)

Status: DRAFT FOR AUTHOR REVIEW; not merged into active LaTeX. This version distinguishes frozen source implementation from subsequently confirmed chemistry restrictions. Do not promote until the 20,000+ candidate shrinkage is reconciled.

## 3.4 Candidate prioritization and validation-composition selection

本文在 Fe--Co--Ni--Cr--Al--Ti 六元成分空间中枚举名义合金配比，并利用前述六个机器学习模型计算各成分的硬度、强度、延性及相风险响应。候选优先级由四项目标的非支配排序及五种参考剖面共同确定，模型适用域信息另用于判别预测边界。所有成分在筛选阶段均按粉末名义配比处理，实际熔覆层中的元素含量由后续成分分析确定。

初始候选库采用 1 at.% 的离散步长，Fe、Co、Ni、Cr、Al 和 Ti 的枚举区间分别为 18--30、15--28、20--38、10--24、3--10 和 1--8 at.%。每组配比满足 $\sum_i c_i=100$ at.%；另外要求 $4\leq c_{\mathrm{Al}}+c_{\mathrm{Ti}}\leq14$ at.%、$0.5\leq c_{\mathrm{Al}}/c_{\mathrm{Ti}}\leq4.0$、$2.0\leq c_{\mathrm{Ni}}/(c_{\mathrm{Al}}+c_{\mathrm{Ti}})\leq7.0$，以及 $c_{\mathrm{Fe}}+c_{\mathrm{Co}}+c_{\mathrm{Ni}}+c_{\mathrm{Cr}}\geq82$ at.%。按上述条件得到 75,884 组离散配比，合并预设参照成分并按六元素配比去重后，形成包含 75,885 条记录的初始候选库。预设参照成分用于保持设计空间与既有基准之间的对应，参照成分不必满足全部枚举边界。

对于每组候选成分，首先计算与六个任务相对应的输入描述符，然后读取冻结模型给出的连续硬度预测 $\widehat{HV}$、高硬度概率 $p_{\rm HV}$、屈服强度与抗拉强度阈值概率 $p_{\rm YS}$ 和 $p_{\rm UTS}$、延性安全概率 $p_{\rm EL}$，以及多标签相预测经聚合形成的风险惩罚 $q_{\rm phase}$。上述输出使用零稀释条件下的名义成分预测记录，尚未引入基板稀释引起的实际成分偏移。针对不同量纲和分布的预测量，采用全候选集上的经验百分位秩进行转换，记 $R(x_i)=\operatorname{rank}_{\rm average}(x_i)/N$；对相风险惩罚则使用 $1-R(q_{{\rm phase},i})$，使较低相风险对应较高相兼容性得分。

五组候选评价指标的计算方式为
\[
\begin{aligned}
T_1&=\tfrac12[R(\widehat{HV})+R(p_{\rm HV})],\\
T_2&=\tfrac12[R(p_{\rm YS})+R(p_{\rm UTS})],\\
T_3&=R(p_{\rm EL}),\qquad
T_4=1-R(q_{\rm phase}).
\end{aligned}
\]
其中，$T_1$ 兼顾连续硬度响应与高硬度阈值概率；$T_2$ 综合两项强度阈值概率；$T_3$ 为模型给出的延性安全分类信号，并非实际拉伸延伸率；$T_4$ 表征相兼容性相关的筛选得分，不等同于相体积分数。模型适用域状态单独构成 $T_5$：in-domain、near-domain、out-of-domain 和 extreme-OOD 分别赋值为 1.00、0.75、0.35 和 0.05；无法识别的状态按计算实现赋值为 0.40。$T_5$ 不参与 Pareto 目标计算。

对 $T_1$--$T_4$ 采用全部最大化的 Pareto 非支配排序。若候选 $a$ 在四个目标上均不低于候选 $b$，且至少有一个目标严格高于 $b$，则 $a$ 支配 $b$。计算中依次识别前三层非支配前沿，分别记为 rank 0、rank 1 和 rank 2；未落入这三层的候选归并为后续优先级集合，不再逐层细分。由于较高的综合响应未必对应较充分的训练数据覆盖，Pareto 排序之后仍保留 $T_5$ 及相应的适用域分类供成分审查使用。

为区分同一前沿内的不同筛选侧重，进一步对每组候选计算五种参考剖面下的得分。五种剖面的权重按 $T_1$、$T_2$、$T_3$、$T_4$、$T_5$ 顺序分别设置为：balanced strong-tough $(0.28,0.24,0.22,0.18,0.08)$；high-strength $(0.38,0.26,0.12,0.16,0.08)$；ductility-safe $(0.22,0.18,0.32,0.18,0.10)$；phase-safe $(0.22,0.18,0.18,0.32,0.10)$；boundary-exploration $(0.26,0.20,0.18,0.16,0.20)$。在参考剖面 $p$ 下，第 $i$ 组候选的评分按照
\[
S_{i,p}=\sum_{k=1}^{5}w_{p,k}T_{i,k}
       +0.03\min_{k}\left(\frac{T_{i,k}}{w_{p,k}}\right)-P_i
\]
计算。其中，$P_i$ 汇集化学比例偏离、适用域、竞争相警告和缺失指标对应的惩罚项。化学偏离采用连续软惩罚：$Al+Ti$ 的参考窗口为 10--14 at.%、$Ni/(Al+Ti)$ 为 2.0--3.2、$Al/Ti$ 为 0.6--1.5，另对 $Fe+Co+Ni+Cr<82$ at.% 的组合增加惩罚；四项分别使用 0.25、0.25、0.20 和 0.20 的基础系数，并按照各自窗口边界标准化越界幅度。适用域惩罚对 in-domain、near-domain、out-of-domain 和 extreme-OOD 分别取 0、0.03、0.08 和 0.18；竞争相预警另加 0.10，每个缺失评价指标另加 0.05。最终惩罚为化学软惩罚的 0.12 倍与上述各项之和。五组参考剖面对每一候选均生成一条评分记录，故 75,885 组候选共对应 379,425 条 candidate--profile 记录；该数量是重复评价记录数，不代表独立候选数。

参考剖面排序之外，还对每个剖面的权重进行敏感性分析。各权重在原值的 0.8--1.2 倍范围内独立扰动并重新归一化，使用加权得分扣除固定的化学、适用域和竞争相惩罚，重复评分 200 次，随机种子固定为 20260514。该敏感性计算未使用基准剖面评分中的 $0.03\min(T/w)$ 修正项；通过进入前 20、前 50 和前 100 名的频率及排名分布评价候选对权重扰动的敏感性。所得优先级结合 Pareto front、化学比例和成分多样性用于组织具有不同验证角色的名义成分，而不将单个 profile score 直接作为唯一的选样条件。

实验成分设计进一步关注 Fe 18--28 at.%、Co 15--25 at.%、Ni **23--36 at.%**、Cr 14--24 at.%、Al 4--10 at.% 和 Ti 2--8 at.% 的较窄窗口，同时考察 $Al+Ti=6$--14 at.%、$Al/Ti=0.5$--4.0、$Ni/(Al+Ti)=2.0$--5.0 及 $Fe+Co+Ni+Cr=86$--94 at.% 的组合关系。在多目标响应、参考剖面和化学可行性共同审查后，后续重点考察的候选规模由七万余组收缩至两万余组。最终验证成分的选择还考虑候选之间的成分邻近性和互补实验角色，避免仅从单一高分区域集中取样。

前述七组验证成分保留为计算筛选的上游记录；其中四组进入现阶段的实验反馈流程，并依次记为 A--D：A（Fe22Co21Ni32Cr16Al4Ti5）对应相兼容与延性安全响应较高的验证位置；B（Fe25Co19Ni23Cr23Al4Ti6）与 C（Fe24Co20Ni23Cr23Al4Ti6）构成近邻配比对照；D（Fe20Co16Ni34Cr24Al4Ti2）用于考察更偏重延性安全的筛选方向。四组合金的名义成分均以 at.% 表示；后续结合 316L 基板上的激光熔覆实验记录、实际成分和力学表征检验不同预测证据在制造条件下的表现，并为后续分任务迁移校准提供实验锚点。

## Release notes / unresolved checks
- Source-supported: initial 75,885 candidate records; 75,884 in-grid + one out-of-grid preset baseline; 1 at.% original grid; O1--O5 empirical percentile rank and OOD categorical coding; first three Pareto fronts only; five exact profile weight vectors; profile formula and penalties; seed 20260514 with 200 perturbations; seven upstream VCs and four A--D mapping per latest handoff.
- Author-approved but not independently closed by available filter artifacts: “七万余→两万余” focused pool. Enumerating the stated tightened hard bounds alone yields **30,271** combinations, not 20,000+. Do not claim the 20,000+ pool was produced *solely* by those bounds, and do not relabel the 75,885-row frozen ranks as if they were recomputed for the tighter pool.
- The updated 23--36 at.% Ni design review range is the user's current instruction and has not been written into the frozen original generation config.
- Current handoff excludes coherent nanoprecipitation as an established or required mechanism and makes A--D the prior anchors for a later transfer/active-learning loop. The complete next-stage protocol is not part of this 3.4 draft.
- No active .tex, dataset, model, figure, rank or raw experimental artifact was modified.
