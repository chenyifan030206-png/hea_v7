# Departures from author baseline

Only evidence-backed clarifications: D outside the narrower window (ductility-preserving role); exact source window-deviation clipping/normalization and OOD fallback; numbered perturbation/consensus equations and equation cross-references; full-width booktabs table formatting. Original counts, weights, coefficients, objective formulas, seed and scope retained.

```diff
--- approved_baseline
+++ integrated_final
@@ -3,14 +3,14 @@
 
 在多主元合金的机器学习辅助设计中，将材料物理判据和成分先验知识引入虚拟空间构建，可以有效缩小高维成分搜索范围，提高后续预测与候选筛选的计算效率~\cite{Li2022_DomainConstrainedHEA,Zeng2022_ConstrainedHEAInverseDesign}。针对 Fe--Co--Ni--Cr--Al--Ti 体系，本文以 Fe、Co、Ni 和 Cr 的主元素配比为基础，结合 Al、Ti 对有序相形成及竞争相稳定性的影响，设置各元素的含量范围，并通过 Al+Ti、Al/Ti 和 Ni/(Al+Ti) 三项组合约束控制合金化程度与元素比例。
 
-采用 1 at.\% 的离散步长枚举六元合金成分，Fe、Co、Ni、Cr、Al 和 Ti 的初始范围分别为 18--30、15--28、20--38、10--24、3--10 和 1--8 at.\%。所有成分均满足原子分数之和为 100 at.\%，同时限定 Al+Ti 为 4--14 at.\%、Al/Ti 为 0.5--4.0、Ni/(Al+Ti) 为 2.0--7.0，且 Fe+Co+Ni+Cr 总量不低于 82 at.\%。依据上述条件，共获得 75,884 组满足约束的六元合金成分，额外纳入等原子比 Fe25Co25Ni25Cr25 四元参照成分后，初始候选库包含 75,885 条唯一成分记录。针对实验设计，进一步考察 Fe 18--28 at.\%、Co 15--25 at.\%、Ni 23--36 at.\%、Cr 14--24 at.\%、Al 4--10 at.\% 和 Ti 2--8 at.\% 的较窄化学窗口，其中 Al+Ti 为 6--14 at.\%、Al/Ti 为 0.5--4.0、Ni/(Al+Ti) 为 2.0--5.0，对应的 Fe+Co+Ni+Cr 总量为 86--94 at.\%。按照这些边界统计，初始候选库中共有 30,271 组六元成分满足较窄窗口条件。
+采用 1 at.\% 的离散步长枚举六元合金成分，Fe、Co、Ni、Cr、Al 和 Ti 的初始范围分别为 18--30、15--28、20--38、10--24、3--10 和 1--8 at.\%。所有成分均满足原子分数之和为 100 at.\%，同时限定 Al+Ti 为 4--14 at.\%、Al/Ti 为 0.5--4.0、Ni/(Al+Ti) 为 2.0--7.0，且 Fe+Co+Ni+Cr 总量不低于 82 at.\%。依据上述条件，共获得 75,884 组满足约束的六元合金成分，额外纳入等原子比 Fe25Co25Ni25Cr25 四元参照成分后，初始候选库包含 75,885 条唯一成分记录。针对实验设计，进一步考察 Fe 18--28 at.\%、Co 15--25 at.\%、Ni 23--36 at.\%、Cr 14--24 at.\%、Al 4--10 at.\% 和 Ti 2--8 at.\% 的较窄化学窗口，其中 Al+Ti 为 6--14 at.\%、Al/Ti 为 0.5--4.0、Ni/(Al+Ti) 为 2.0--5.0，对应的 Fe+Co+Ni+Cr 总量为 86--94 at.\%。按照这些边界统计，初始候选库中共有 30,271 组六元成分满足较窄窗口条件。该窗口用于成分范围审查，四组验证成分从完整候选库中按验证角色选取。其中，D 组的 Ni/(Al+Ti) 为 \(34/6\approx5.67\)，位于较窄窗口之外，保留为延性保持验证成分。
 
 对初始候选库中的每组名义成分，按照前述特征构建方法计算六个机器学习任务所需的描述符，并提取冻结模型在零稀释条件下的预测响应，包括连续硬度预测值 $\widehat{HV}$、高硬度阈值概率 $p_{\mathrm{HV}}$、屈服强度与抗拉强度阈值概率 $p_{\mathrm{YS}}$ 和 $p_{\mathrm{UTS}}$、延性安全概率 $p_{\mathrm{EL}}$，以及由多标签相预测汇总的相风险惩罚 $q_{\mathrm{phase}}$。各项预测响应分别采用经验百分位秩进行归一化：
 \begin{equation}
 \label{eq:vc_percentile_rank}
 R(x_i)=\frac{\operatorname{rank}_{\mathrm{avg}}(x_i)}{N},
 \end{equation}
-其中，$x_i$ 为候选 $i$ 的某项预测响应，$N=75\,885$ 为候选库中的记录数，$\operatorname{rank}_{\mathrm{avg}}$ 表示对相同数值赋予平均秩的排序运算。根据各任务在候选评价中的作用，将归一化结果组合为四项目标指标：
+其中，$x_i$ 为候选 $i$ 的某项预测响应，$N=75\,885$ 为候选库中的记录数，$\operatorname{rank}_{\mathrm{avg}}$ 表示对相同数值赋予平均秩的排序运算。根据各任务在候选评价中的作用，将式~\eqref{eq:vc_percentile_rank} 的归一化结果组合为四项目标指标：
 \begin{equation}
 \label{eq:vc_objective_scores}
 \begin{aligned}
@@ -20,7 +20,7 @@
 T_{4,i} &= 1-R(q_{\mathrm{phase},i}).
 \end{aligned}
 \end{equation}
-其中，$T_1$ 综合连续硬度预测与高硬度阈值概率，$T_2$ 汇合屈服强度和抗拉强度的阈值响应，$T_3$ 采用 EL-good 分类概率表征延性安全倾向，$T_4$ 通过相风险惩罚的反向百分位秩计算相兼容性得分。四项目标均采用得分越高越有利的评价方向。模型适用域支持程度定义为第五项指标 $T_5$，根据 in-domain、near-domain、out-of-domain 和 extreme-OOD 四类状态，分别赋值为 1.00、0.75、0.35 和 0.05，其他未分类状态赋值为 0.40。
+式~\eqref{eq:vc_objective_scores} 中，$T_1$ 综合连续硬度预测与高硬度阈值概率，$T_2$ 汇合屈服强度和抗拉强度的阈值响应，$T_3$ 采用 EL-good 分类概率表征延性安全倾向，$T_4$ 通过相风险惩罚的反向百分位秩计算相兼容性得分。四项目标均采用得分越高越有利的评价方向。模型适用域支持程度定义为第五项指标 $T_5$，根据 in-domain、near-domain、out-of-domain 和 extreme-OOD 四类状态，分别赋值为 1.00、0.75、0.35 和 0.05，其他未分类状态赋值为 0.40。
 
 以 $T_1$--$T_4$ 为目标，对全部候选成分进行 Pareto 非支配排序。对于任意两个候选 $a$ 和 $b$，若 $T_k(a)\geq T_k(b)$ 对所有 $k=1,\ldots,4$ 均成立，且至少一项目标满足 $T_k(a)>T_k(b)$，则认为候选 $a$ 支配候选 $b$。按照这一判据，依次提取前三层非支配前沿，分别赋予 Pareto rank 0、1 和 2，其余候选统一标记为 rank 3。该排序方式根据硬度收益、强度阈值、延性安全与相兼容性的综合响应建立候选优先级，$T_5$ 则在后续评分中提供模型适用域信息。
 
@@ -30,7 +30,7 @@
 \centering
 \caption{Weight coefficients of the five screening indicators for different reference profiles.}
 \label{tab:vc_reference_profiles}
-\begin{tabular}{lccccc}
+\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}lccccc@{}}
 \toprule
 Reference profile & $T_1$ & $T_2$ & $T_3$ & $T_4$ & $T_5$ \\
 \midrule
@@ -40,7 +40,7 @@
 Phase-safe & 0.22 & 0.18 & 0.18 & 0.32 & 0.10 \\
 Boundary-exploration & 0.26 & 0.20 & 0.18 & 0.16 & 0.20 \\
 \bottomrule
-\end{tabular}
+\end{tabular*}
 \end{table*}
 
 对于候选 $i$，其在参考剖面 $p$ 下的综合评分定义为：
@@ -49,14 +49,33 @@
 S_{i,p}=\sum_{k=1}^{5}w_{p,k}T_{k,i}
 +0.03\min_k\left(\frac{T_{k,i}}{w_{p,k}}\right)-P_i,
 \end{equation}
-其中，$w_{p,k}$ 为参考剖面 $p$ 对指标 $T_k$ 的权重，$P_i$ 为综合惩罚项。评分由加权响应、最小相对得分修正和综合惩罚构成，分别反映参考剖面的目标侧重、各评价维度的共同表现以及化学成分和适用域条件对候选优先级的影响。
+式~\eqref{eq:vc_profile_score} 中，$w_{p,k}$ 为参考剖面 $p$ 对指标 $T_k$ 的权重，$P_i$ 为综合惩罚项。评分由加权响应、最小相对得分修正和综合惩罚构成，分别反映参考剖面的目标侧重、各评价维度的共同表现以及化学成分和适用域条件对候选优先级的影响。
 
-化学成分惩罚 $C_i$ 根据元素比例相对于参考窗口的偏离幅度计算。Al+Ti、Ni/(Al+Ti) 和 Al/Ti 的参考窗口分别设为 10--14 at.\%、2.0--3.2 和 0.6--1.5，对应的基础惩罚系数为 0.25、0.25 和 0.20；当 Fe+Co+Ni+Cr 低于 82 at.\% 时，另以 0.20 为系数计算不足量。各项偏离按照相应边界归一化后加权求和，并将结果截断至 $[0,1]$。综合惩罚进一步表示为：
+化学成分惩罚 $C_i$ 根据元素比例相对于参考窗口的偏离幅度计算。Al+Ti、Ni/(Al+Ti) 和 Al/Ti 的参考窗口分别设为 10--14 at.\%、2.0--3.2 和 0.6--1.5，对应的基础惩罚系数为 0.25、0.25 和 0.20；当 Fe+Co+Ni+Cr 低于 82 at.\% 时，将不足量除以 82，再乘以 0.20 计入惩罚。对于取值 $x$ 和参考窗口 $[l,h]$，归一化偏离量定义为
+\begin{equation}
+\label{eq:vc_window_deviation}
+\begin{aligned}
+d(x;l,h)=\min\Bigg\{1,
+&\frac{\max(l-x,0)}{\max(|l|,1)}\\
++&\frac{\max(x-h,0)}{\max(|h|,1)}\Bigg\}.
+\end{aligned}
+\end{equation}
+按照式~\eqref{eq:vc_window_deviation} 计算三项比例偏离后，将各项加权求和，并将化学惩罚截断至 $[0,1]$。综合惩罚进一步表示为：
 \begin{equation}
 \label{eq:vc_penalty}
 P_i=0.12C_i+p_{\mathrm{AD},i}
 +0.10I_{\mathrm{gate},i}+0.05m_i,
 \end{equation}
-其中，$p_{\mathrm{AD},i}$ 为适用域惩罚，对 in-domain、near-domain、out-of-domain 和 extreme-OOD 分别赋值 0、0.03、0.08 和 0.18；$I_{\mathrm{gate},i}$ 为竞争相风险预警指示量，出现预警时取 1；$m_i$ 为缺失评价指标的数量。根据综合评分对每个参考剖面内的候选进行降序排列，确定相应的 profile rank。75,885 条候选记录分别对应五组剖面评分，共形成 379,425 条 candidate--profile 记录。
+式~\eqref{eq:vc_penalty} 中，$p_{\mathrm{AD},i}$ 为适用域惩罚，对 in-domain、near-domain、out-of-domain 和 extreme-OOD 分别赋值 0、0.03、0.08 和 0.18，其他未分类状态赋值为 0.08；$I_{\mathrm{gate},i}$ 为竞争相风险预警指示量，出现预警时取 1；$m_i$ 为缺失评价指标的数量。根据综合评分对每个参考剖面内的候选进行降序排列，确定相应的 profile rank。75,885 条候选记录分别对应五组剖面评分，共形成 379,425 条 candidate--profile 记录。
 
-采用随机权重扰动评价参考剖面排序的稳定性。以表~\ref{tab:vc_reference_profiles} 中的初始权重为基准，对五个指标分别施加 0.8--1.2 倍的随机扰动，再将权重归一化至总和为 1。每次扰动后，按照新的加权响应与固定惩罚项重新计算候选排名。每组参考剖面重复 200 次，随机种子设为 20260514。统计各候选进入前 20、前 50 和前 100 名的频率，并计算排名中位数和四分位距。进一步采用 $f_{20}+0.5f_{50}+0.25f_{100}$ 作为权重扰动下的共识得分，其中 $f_n$ 表示候选进入前 $n$ 名的频率。最终结合 Pareto rank、参考剖面评分、共识得分及成分差异，确定 A--D 四组承担不同验证角色的名义合金成分。
+采用随机权重扰动评价参考剖面排序的稳定性。以表~\ref{tab:vc_reference_profiles} 中的初始权重为基准，对五个指标分别施加 0.8--1.2 倍的随机扰动，再将权重归一化至总和为 1。每次扰动后，按照新的加权响应与式~\eqref{eq:vc_penalty} 的固定惩罚项计算扰动评分：
+\begin{equation}
+\label{eq:vc_perturbed_score}
+S_{i,p}^{(b)}=\sum_{k=1}^{5}\widetilde{w}_{p,k}^{(b)}T_{k,i}-P_i,
+\end{equation}
+其中，$\widetilde{w}_{p,k}^{(b)}$ 为第 $b$ 次扰动后归一化的权重。按式~\eqref{eq:vc_perturbed_score} 对候选降序排序。每组参考剖面重复 200 次，随机种子设为 20260514。统计各候选进入前 20、前 50 和前 100 名的频率，并计算排名中位数和四分位距。进一步计算权重扰动下的共识得分：
+\begin{equation}
+\label{eq:vc_consensus_score}
+C_{i,p}^{\mathrm{cons}}=f_{20}+0.5f_{50}+0.25f_{100},
+\end{equation}
+其中，$f_n$ 表示候选进入前 $n$ 名的频率。最终结合式~\eqref{eq:vc_profile_score} 的参考剖面评分、式~\eqref{eq:vc_consensus_score} 的共识得分、Pareto rank 及成分差异，确定 A--D 四组承担不同验证角色的名义合金成分。

```
