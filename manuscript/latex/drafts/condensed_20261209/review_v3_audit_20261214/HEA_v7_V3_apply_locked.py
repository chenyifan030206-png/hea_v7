#!/usr/bin/env python3
"""HEA_v7 V3 — fixed author-review text changes, no model/data/figure changes.
Run in the HEA_v7 Git worktree. Default: validate and emit diff only. --apply writes.
Every input must match V2 bytes. No reset, merge, commit or build is performed.
"""
import argparse, difflib, pathlib, re, subprocess, sys
BASE='3f11a80e8067c7c66e1c078dcd06b24d274ed734'
P='manuscript/latex/drafts/condensed_20261209/'
FILES=['main_elsevier.tex','sections/02_collaborative_screening_framework.tex','sections/03_materials_methods.tex','sections/04_results_discussion.tex','sections/05_conclusions.tex','supplementary_information.tex']

def once(s,old,new,tag):
    n=s.count(old)
    if n!=1: raise ValueError(f'{tag}: expected 1 exact match, got {n}')
    return s.replace(old,new,1)

def cut(s,start,end,tag):
    if s.count(start)!=1 or s.count(end)!=1: raise ValueError(f'{tag}: missing/ambiguous anchors')
    a=s.index(start); b=s.index(end,a)
    return s[a:b]

def span(s,start,end,new,tag): return once(s,cut(s,start,end,tag),new,tag)

def table_remove(s,label):
    pattern=r'\\begin\{table\}(?:\[[^\]]*\])?(?:(?!\\end\{table\}).)*?\\label\{'+re.escape(label)+r'\}(?:(?!\\end\{table\}).)*?\\end\{table\}\s*'
    s,n=re.subn(pattern,'',s,flags=re.S)
    if n!=1: raise ValueError(f'{label}: expected exactly one table, got {n}')
    return s

def transform(src):
    out=dict(src)
    # Keep the original manuscript wrapper; only revise abstract comparison and AUX path.
    s=src['main_elsevier.tex']
    s=once(s,'经任务专用特征优化，硬度回归的折外预测','与初始特征配置相比，采用任务专用特征子集后，硬度回归的折外预测','abstract')
    s=once(s,'build/review_v2_20261210/HEA_v7_condensed_SI_V2_20261210','build/review_v3_20261214/HEA_v7_condensed_SI_V3','main AUX')
    out['main_elsevier.tex']=s
    s=src['sections/02_collaborative_screening_framework.tex']
    out['sections/02_collaborative_screening_framework.tex']=once(s,'SHAP 分析辨认','SHAP 分析识别','framework')
    s=src['sections/03_materials_methods.tex']
    s=once(s,'，完整的数据来源、处理规则和标签信息见 Supplementary Information S1。','。相标签在模型比较阶段的处理方式见 Supplementary Information S2。','3.1 SI link')
    s=once(s,r'热力学描述符包括构型熵、理想构型熵及 $\Omega$ 等变量，用于描述固溶体形成倾向及热力学稳定性。',r'热力学描述符用于表征固溶体形成倾向及热力学稳定性，实际输入特征依据物性参数的可用性确定。','3.2 thermodynamics')
    s=once(s,'各类描述符的完整定义、元素物性参数及计算方法见 Supplementary Information S2。','主要描述符的定义及计算方法见 Supplementary Information S1。','3.2 descriptors SI link')
    s=once(s,'确定后的各任务特征子集用于后续代理模型训练及候选成分预测。完整特征列表、相关性分析及特征筛选配置见 Supplementary Information S2。','确定后的任务专用特征子集在后续模型比较、代理模型训练及候选成分预测中保持不变。具体特征筛选方法及参数见 Supplementary Information S1。','3.2 subset scope')
    s=once(s,'六项任务的 Spearman 相关性组图','六项任务代表性描述符的 Spearman 相关性组图','3.2 Spearman')
    # Main selection equation unchanged in substance; inline 1/N replaces duplicated numbered definition.
    s=once(s,r'+ 0.02\,B_{\mathrm{parsimony}}',r'+ \frac{0.02}{N_{\mathrm{feat}}}', '3.3 parsimony')
    s=span(s,'其中，\\(\\overline{M}_{\\mathrm{primary}}','候选模型的设置考虑了',r'''其中，$\overline{M}_{\mathrm{primary}}$ 和 $\sigma_{\mathrm{seeds}}$ 分别为主评价指标在两个固定随机种子下的均值与样本标准差，$N_{\mathrm{feat}}$ 为候选特征子集包含的特征数量。每个种子采用三折交叉验证汇总折外预测（out-of-fold，OOF），并计算对应任务的主评价指标。HV regression 采用决定系数 $R^2$，四项力学性能分类采用平均精度（average precision，AP）形式的 PR-AUC，phase-risk 则将全部样本的九类相标签汇总后计算 micro PR-AUC。PR-AUC 适用于评价正类比例不均衡的分类任务~\cite{Saito2015_PrecisionRecall}。常规评价指标及跨种子统计量的计算方法见 Supplementary Information S2。

''','3.3 metric formula migration')
    s=once(s,'对于 phase-risk，one-vs-rest random forest（ovr-RF）最终胜出。','phase-risk 最终选用 one-vs-rest random forest（ovr-RF）。','3.3 grammar')
    s=once(s,'考察模型选择结果对候选模型族变化的敏感性。','考察模型选择结果对候选模型族变化的敏感性，具体结果见 Supplementary Information S2。','3.3 sensitivity')
    s=once(s,'评价连续硬度响应的拟合效果','评价连续硬度响应的预测效果','3.3 OOF grammar')
    s=once(s,'常规评价公式及模型配置亦见 Supplementary Information S2。',r'''模型比较阶段先分别计算各随机种子的主评价指标，再以其均值及标准差进行模型选择；最终力学性能折外预测诊断及相风险总体微平均评价则先对同一样本不同随机种子的折外预测响应取平均，再计算评价指标。Fig.~\ref{fig:feature_optimization_gain} 比较初始特征配置与最终配置的评价结果，Fig.~\ref{fig:surrogate_oof_diagnostics} 展示最终模型的预测诊断。''','3.3 evaluation distinction')
    s=span(s,r'采用 1 at.\% 的离散步长枚举六元合金成分，','对初始候选库中的每组名义成分，',r'''采用 1 at.\% 的离散步长枚举满足元素含量及比例约束的六元合金成分，共获得 75,884 组六元成分；加入一组等原子比 Fe\(_{25}\)Co\(_{25}\)Ni\(_{25}\)Cr\(_{25}\) 四元参照成分后，候选库包含 75,885 条唯一成分记录。进一步设置较窄的化学窗口用于实验候选的成分范围审查，其中包含 30,271 组六元成分。具体成分约束见 Supplementary Information S3。四组验证成分从完整候选库中按验证角色选取，其中 D 的 Ni/(Al+Ti) 为 $34/6\approx5.67$，位于较窄窗口之外，保留为延性优先候选。

''','3.4 windows migration')
    s=once(s,'模型适用域支持程度定义为第五项指标 $T_5$，根据 in-domain、near-domain、out-of-domain 和 extreme-OOD 四类状态，分别赋值为 1.00、0.75、0.35 和 0.05，其他未分类状态赋值为 0.40。$T_5$ 采用冻结候选记录的上游适用域状态，未针对 316L 重新计算。',r'''模型适用域支持程度定义为第五项指标 $T_5$，其取值根据候选记录中各稀释情景聚合后的适用域类别确定，类别映射及评价方法见 Supplementary Information S3。''','3.4 AD definition')
    s=span(s,'化学成分惩罚 $C_i$ 根据元素比例','\\subsection{Laser cladding and characterization}',r'''综合惩罚表示为
\begin{equation}
\label{eq:vc_penalty}
P_i=0.12C_i+p_{\mathrm{AD},i}+0.10I_{\mathrm{gate},i}+0.05m_i,
\end{equation}
其中，$C_i$ 为化学成分惩罚，$p_{\mathrm{AD},i}$ 为适用域惩罚，$I_{\mathrm{gate},i}$ 为竞争相风险预警指示量（预警时取 1，否则取 0），$m_i$ 为缺失评价指标的数量。根据综合评分对各参考权重方案内的候选进行降序排列，75,885 条候选记录在五组参考权重方案下共形成 379,425 条 candidate--profile 记录。

进一步通过随机权重扰动考察候选排序的稳定性。每组参考权重方案进行 200 次扰动，统计候选进入前 20、50 和 100 名的频率，并计算排名中位数、四分位距及共识得分。结合非支配层级、各参考权重方案的排名、共识得分及成分差异，确定代表性候选的综合排序，再按不同验证角色选取 A--D 四组合金。化学惩罚、适用域映射、权重扰动及代表性候选综合排序的具体定义见 Supplementary Information S3。

''','3.4 penalty and perturbation migration')
    s=once(s,'四组合金在胞状及枝晶组织清晰的代表区域进一步开展局部面扫描，比较枝晶主体与枝晶间区域的元素分配特征。','在四组合金胞状及枝晶组织清晰的代表区域，结合局部元素面分布及沿扫描路径的 EDS 信号，比较枝晶主体与枝晶间区域的元素分配特征。各元素通道相对于其中位数的稳健偏差以热图展示，用于比较同一元素沿扫描路径的相对信号变化。区域定量成分以六种金属元素归一化后的原子百分含量表示。','3.5 EDS')
    s=once(s,'计算算术平均硬度及样本标准差。','计算算术平均硬度及样本标准差，并以样本标准差与平均硬度之比表征硬度变异系数。','3.5 hardness CV')
    s=once(s,'拉伸速度为 0.8 mm/min。根据工程应力–应变曲线','拉伸速度为 0.8 mm/min，每组合金进行一次正式拉伸测试。根据工程应力–应变曲线','3.5 tensile count')
    s=once(s,'结合拉伸响应分析各合金的变形及失效行为。',r'''结合拉伸响应分析各合金的变形及失效行为。屈服后工程应力增量定义为 $\Delta\sigma_{\mathrm{post}}=\mathrm{UTS}-R_{\mathrm{p0.2}}$，相对承载增幅为 $\Delta\sigma_{\mathrm{post}}/R_{\mathrm{p0.2}}\times100\%$。拉伸吸收功密度定义为 $W_v=\int_0^{\varepsilon_f}\sigma_{\mathrm{eng}}(\varepsilon)\,\mathrm{d}\varepsilon$，其中 $\sigma_{\mathrm{eng}}$ 为工程应力，$\varepsilon_f$ 为总延伸率对应的无量纲工程应变。将原始应变百分数转换为无量纲应变后采用梯形积分，积分终点按正式报告中的总延伸率确定，必要时在相邻采样点之间线性插值。峰值工程应变及各代表性应变位置的应力从原始曲线提取，屈服强度、抗拉强度及总延伸率采用正式实验报告结果。''','3.5 tensile definitions')
    s=s.replace('参考剖面','参考权重方案')
    out['sections/03_materials_methods.tex']=s
    s=src['sections/04_results_discussion.tex']
    s=once(s,'六项任务在减少输入特征后，主要评价指标均有所提高。','与初始特征配置的评价结果相比，最终六项任务采用了更少的描述符，并获得了更高的主要评价指标。','4.2 comparison')
    s=once(s,r'上述结果与 Fig.~\ref{fig:data_task_role}(c) 所示的相标签分布特征相对应，低频有序相及金属间相的识别能力总体低于常见固溶体相关标签。','逐标签评价显示，有序相及金属间相标签的识别能力总体低于常见固溶体相关标签。','4.2 remove unverified prevalence linkage')
    s=s.replace('在 0.5 判别阈值下的精确率','在判别阈值为 0.5 时，精确率')
    s=once(s,'，完整特征归因及逐相标签分析见 Supplementary Information。',r'''。特征重要性采用平均绝对 SHAP 值 $I_j=N^{-1}\sum_{i=1}^{N}|\phi_{ij}|$ 表示，其中 $N$ 为参与归因的记录数，$\phi_{ij}$ 为第 $i$ 条记录中第 $j$ 个描述符对模型输出的贡献。相风险任务的总体特征重要性为九个标签对应特征重要性的算术平均值。''','4.3 SHAP definition and no attachment promise')
    s=once(s,'具体评分方法及排序记录见 Supplementary Information S3。','具体评分及排序方法见 Supplementary Information S3。','4.4 ranking link')
    s=once(s,'其余 72,289 条归入后续优先级集合','其余 72,289 条统一归入第3层及以后候选集合','4.4 rank grouping')
    s=once(s,'四组合金的主要衍射特征与 T\\(_{4}\\) 所侧重的相兼容性方向相对应，但在相近的主要晶体结构背景下，仍存在显著的强度及延性差异。','四组合金的主要衍射特征与筛选过程中兼顾竞争相风险的设计方向相符，在相近的主要晶体结构背景下，各组合金仍表现出显著的强度及延性差异。','4.5 T4')
    s=once(s,'达到抗拉峰值后，D 仍经历约 7.49 个百分点的工程应变','达到抗拉峰值后，D 的工程应变进一步增加约 7.49 个百分点','4.5 D')
    s=once(s,r'B 的 Fe、Co 和 Ti 含量分别增加了 5、3 和 4 at.\%，Ni 和 Cr 含量分别降低了 11 和 1 at.\%', 'B 的 Fe、Co 和 Ti 原子百分含量分别增加了 5、3 和 4 个百分点，Ni 和 Cr 分别降低了 11 和 1 个百分点','4.5 B')
    s=once(s,'结合 A 较高于 D 的实际 Ti 合金化水平及枝晶内部细尺度亚结构','结合 A 相较于 D 较高的实际 Ti 合金化水平及枝晶内部细尺度亚结构','4.5 A grammar')
    s=once(s,'不同尺度组织的共同作用为理解 A 在较低压入变形阻力下仍获得较高宏观屈服强度提供了组织依据','不同尺度组织的共同作用为理解 A 的显微硬度低于 B 和 C、宏观屈服强度却更高提供了组织依据','4.5 A response')
    s=s.replace('参考剖面','参考权重方案')
    out['sections/04_results_discussion.tex']=s
    s=src['sections/05_conclusions.tex']
    s=once(s,'通过任务专用特征优化提高了各模型的预测性能。','采用任务专用特征子集，在减少输入描述符的同时获得了较好的模型预测性能。','conclusion 1')
    s=once(s,'近邻成分扰动能够对应于明显不同的凝固组织及力学响应','近邻成分的凝固组织及力学响应仍存在明显差异','conclusion 3')
    out['sections/05_conclusions.tex']=s
    # SI: retain existing source blocks verbatim except explicitly specified edits. No new data tables.
    old=src['supplementary_information.tex']
    pre=old[:old.index(r'\section{Dataset construction and task definitions}')]
    pre=once(pre,'build/review_v2_20261210/HEA_v7_condensed_review_V2_20261210','build/review_v3_20261214/HEA_v7_condensed_review_V3','SI AUX')
    s1=cut(old,r'\section{Descriptor construction and surrogate modelling}',r'\subsection{Evaluation metrics and model configuration}','SI descriptor block')
    s1=once(s1,r'\section{Descriptor construction and surrogate modelling}',r'\section{Descriptor construction and feature selection}','SI S1 title')
    s1=once(s1,'元素物性采用计算所用的固定参数表。Supplementary Data 1 给出完整元素物性参数。','元素物性采用固定参数表，Fe、Co、Ni、Cr、Al 和 Ti 的主要物性参数见 Table~\\ref{tab:si_element}。','SI elemental link')
    s1=span(s1,'原始共享描述符库包含186个字段。','相关性剪枝首先',r'''原始共享描述符库包含186个字段。完成特征可用性检查后，五项力学性能任务具有180个活跃字段，相风险任务具有179个活跃字段。通过正文 Fig.~\ref{main-fig:descriptor_feature} 中 O1--O5 的操作形成任务级特征子集，最终特征数量见正文 Table~\ref{main-tab:task_releases}。

''','SI duplicate feature table')
    s1=once(s1,r'原程序中对应的历史特征集名称为 FS5，但实际排序依据为 ExtraTrees 的 feature\_importances\_。','', 'SI internal FS5')
    s1=once(s1,'预先形成的特征组合在后续三折模型比较中保持不变；上述重要性排序及随机掩码搜索使用开发数据，不将其描述为每个交叉验证训练折内部的嵌套特征选择。','上述特征重要性排序及随机掩码搜索基于开发数据，所得特征组合在后续三折模型比较中保持不变。','SI feature scope')
    s1=once(s1,'比较六项任务所选描述符之间的 Spearman 相关性','比较六项任务代表性描述符之间的 Spearman 相关性','SI Spearman text')
    s1=once(s1,'maps of selected descriptor subsets','maps of representative descriptors','SI Spearman caption')
    s2=cut(old,r'\subsection{Evaluation metrics and model configuration}',r'\subsection{Feature optimization and out-of-fold performance}','SI evaluation block')
    s2=once(s2,r'\subsection{Evaluation metrics and model configuration}',r'''\section{Surrogate modelling and evaluation}
\label{sec:si_evaluation}
\subsection{Evaluation metrics}''','SI S2 title')
    s2=once(s2,'其中 $K=2$。综合选择分数及特征简洁性奖励的定义保留于正文3.3节。',r'''其中 $K=2$，综合选择分数见正文式~\eqref{main-eq:selection_score}。上述统计量用于模型选择。最终力学性能折外预测诊断及相风险总体微平均评价先计算同一样本两个种子的平均折外预测响应 $\bar{\hat y}_i=K^{-1}\sum_{k=1}^{K}\hat y_i^{(k)}$（分类任务为对应类别的预测响应），再计算相应评价指标。Fig.~\ref{main-fig:feature_optimization_gain} 所示的初始配置与最终配置评价结果采用各自对应的评价记录。''','SI aggregation')
    s2=span(s2,'最终入选代理模型的关键参数见',r'\subsection{Model-family sensitivity check}',r'''相信息采用九类非互斥标签。在 Fig.~\ref{main-fig:model_benchmark} 的相风险模型比较中，评价标签矩阵的缺失值填为 0；原始记录中的未知状态与明确负例分别保留。分类诊断中的精确率、召回率及混淆矩阵按 0.5 判别阈值计算。最终模型及关键参数见正文 Table~\ref{main-tab:task_releases}。

''','SI remove duplicate model table')
    s2=once(s2,'Table~\\ref{tab:si_sensitivity} 为原敏感性检查的评价记录，其中相风险任务采用当时的宏平均指标。','结果见 Table~\\ref{tab:si_sensitivity}，其中相风险任务采用宏平均 AP。','SI sensitivity grammar')
    s3=cut(old,r'\section{Multi-objective composition screening}',r'\section{Supplementary experimental results and analysis}','SI screening block')
    s3=once(s3,r'\section{Multi-objective composition screening}',r'\section{Supplementary composition screening methods}','SI S3 title')
    s3=span(s3,r'正文 $T_4$ 使用已冻结候选计算记录中的相风险惩罚', '适用域参考方法采用',r'''相风险惩罚的定义见正文式~\eqref{main-eq:vc_objective_scores} 及其后的说明。候选相风险惩罚大于 0.35 时设置预警，否则为非预警状态；相应指示量为正文综合惩罚中的 $I_{\mathrm{gate},i}$。

''','SI remove duplicate phase equation')
    s3=once(s3,r'正文 $T_5$ 直接采用冻结候选记录 OOD\_warning\_v2 的类别，类别与得分的对应关系见 Table~\ref{tab:si_ad}。上游记录为各稀释情景的聚合风险类别；该记录与当前名义成分的零稀释性能响应是不同的输入字段。',r'''正文 $T_5$ 采用候选记录中各稀释情景聚合后的适用域类别，其得分及适用域惩罚的对应关系见 Table~\ref{tab:si_ad}。''','SI AD wording')
    s3=span(s3,r'\subsection{Reference-profile weights and chemical penalties}','化学成分惩罚根据',r'''\subsection{Chemical penalties}
''','SI remove duplicate weight table')
    s3=once(s3,'原扰动程序使用固定的化学惩罚、适用域惩罚及相风险预警惩罚：','权重扰动评分采用固定的化学惩罚、适用域惩罚及相风险预警惩罚：','SI perturbation grammar')
    s3=once(s3,r'按扰动后的加权指标之和减去 $P_i^{\mathrm{sens}}$ 进行降序排序。与常规剖面评分相比，该扰动程序未加入最小相对得分修正项及缺失指标数量惩罚；计算时缺失指标填为0。',r'''扰动评分定义为
\begin{equation}
S_{i,p}^{(b)}=\sum_{k=1}^{5}\widetilde w_{p,k}^{(b)}T_{k,i}-P_i^{\mathrm{sens}}.
\end{equation}
按扰动评分降序排列候选。与常规参考权重方案评分不同，扰动评分采用上述固定惩罚项，缺失指标填为0。''','SI actual perturbation equation')
    s3=once(s3,r'排名中位数及四分位距 $Q_{0.75}-Q_{0.25}$ 用于表征排序分布，共识得分按照正文3.4节定义计算。',r'''其中 $r_i^{(b)}$ 为候选在第 $b$ 次扰动下的排名。排名中位数及四分位距 $Q_{0.75}-Q_{0.25}$ 用于表征排序分布，共识得分定义为
\begin{equation}
C_{i,p}^{\mathrm{cons}}=f_{20}+0.5f_{50}+0.25f_{100}.
\end{equation}''','SI consensus equation')
    s3=table_remove(s3,'tab:si_pareto')
    s3=once(s3,r'按该评分降序排列，得到 REP rank。Table~\ref{tab:si_rep} 按名义成分与上游候选记录匹配 A--D，Supplementary Data 5 保存其未舍入的指标及排序来源。最佳剖面由该候选在各剖面中的最小排名确定，最大共识得分则独立取各剖面共识得分的最大值。',r'''按该评分降序排列得到代表性候选综合排名。其中 $r_i^{\mathrm{Pareto}}$ 为非支配层级，最佳参考权重方案由最小排名确定，最大共识得分独立取各方案共识得分的最大值。''','SI REP definition')
    s3=table_remove(s3,'tab:si_rep')
    s3=once(s3,'B 的综合排序最高是指上述代表性候选评分所得的 REP rank 为1；各组均位于第一非支配前沿，且其最终实验角色根据作者确定的验证目的及成分差异设置。最佳参考剖面的名称与最终实验角色分别记录。','B 的代表性候选综合排名为第 1 名，C 为第 7 名；四组最终实验角色结合验证目的及成分差异确定。','SI ranking scope')
    s3=s3.replace('参考剖面','参考权重方案')
    out['supplementary_information.tex']=pre+s1+s2+s3+'\\end{document}\n'
    # Reject orphaned labels from moved main equations or removed SI blocks, broken structure, duplicate labels.
    merged='\n'.join(out.values())
    dead=['eq:primary_metric_mean','eq:seed_stability','eq:parsimony_bonus','eq:r2_score','eq:prauc_score','eq:precision_recall','eq:micro_prauc','eq:micro_precision','eq:micro_recall','eq:vc_window_deviation','eq:vc_perturbed_score','eq:vc_consensus_score','sec:si_data','tab:si_release','tab:si_phases','tab:si_subsets','tab:si_model','tab:si_fig5_features','tab:si_oof_mech','tab:si_shap_dependence','fig:si_phase_shap','tab:si_profiles','tab:si_pareto','tab:si_rep','sec:si_experiment','tab:si_mechanical_combined','tab:si_actual_eds','tab:si_bc_descriptors']
    for lab in dead:
        if re.search(r'\{(?:si-|main-)?'+re.escape(lab)+r'\}',merged): raise ValueError('removed label still referenced: '+lab)
    assert out['supplementary_information.tex'].count(r'\begin{figure}')==1
    assert out['supplementary_information.tex'].count(r'\section{')==3
    assert out['sections/03_materials_methods.tex'].count(r'\begin{equation}')==6
    for p in FILES:
        # No changes to main figure/table blocks or inputs (the two SI-specific wrappers are intentional).
        if p.startswith('sections/'):
            pat=r'\\begin\{(?:table\*?|figure\*?)\}.*?\\end\{(?:table\*?|figure\*?)\}|\\input\{[^}]+\}'
            if re.findall(pat,src[p],flags=re.S)!=re.findall(pat,out[p],flags=re.S): raise ValueError('figure/table block changed: '+p)
    return out

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--apply',action='store_true'); ap.add_argument('--diff',default='HEA_v7_V3_locked.diff'); a=ap.parse_args()
    root=pathlib.Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip())
    src={}; raw={}
    for f in FILES:
        b=subprocess.check_output(['git','-C',str(root),'show',BASE+':'+P+f]); disk=(root/(P+f)).read_bytes()
        if disk.replace(b'\r\n',b'\n')!=b.replace(b'\r\n',b'\n'): raise SystemExit('STOP: target differs from locked V2: '+P+f)
        raw[f]=disk; src[f]=b.decode('utf-8').replace('\r\n','\n')
    out=transform(src)
    diff=''.join(''.join(difflib.unified_diff(src[f].splitlines(keepends=True),out[f].splitlines(keepends=True),fromfile='a/'+P+f,tofile='b/'+P+f)) for f in FILES)
    pathlib.Path(a.diff).write_text(diff,encoding='utf-8')
    if a.apply:
        for f in FILES:
            data=out[f].encode('utf-8'); data=data.replace(b'\n',b'\r\n') if b'\r\n' in raw[f] else data
            (root/(P+f)).write_bytes(data)
    print(('APPLIED' if a.apply else 'DRY RUN')+': six scoped source files; diff '+a.diff)
    print('No model/data/figure files touched. Compile V3 and review unresolved Fig.4/Fig.6(d) provenance separately.')
if __name__=='__main__':
    try: main()
    except (ValueError,AssertionError) as e: sys.exit('STOP: '+str(e))
