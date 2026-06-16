## S3.3 Table 2 lead-in

  manuscript\latex\sections\03_materials_methods.tex:136:图~\ref{fig:model_benchmark} 汇总了六个任务的 benchmark selection score
s，并据此确定 frozen surrogate models。HV regression 入选 ExtraTrees regressor；HV-high、YS-high、UTS-high 和 EL-good 入选 random-fore
st classifier；phase-risk 入选 one-vs-rest random forest multilabel classifier。phase-risk panel最终选用ovr-RF。入选模型均属于树集成模型族，该类
模型适用于处理非线性描述符响应和特征交互~\cite{Breiman2001_RandomForests,Geurts2006_ExtraTrees}。
  manuscript\latex\sections\03_materials_methods.tex:137:
  manuscript\latex\sections\03_materials_methods.tex:138:Benchmark selection 之后，本文进行受控模型族敏感性检查。该步骤以已选模型为基准，并引入更高 estima
tor 数量的 ExtraTrees 变体作为对照，用于观察模型选择对有限模型族扰动的响应。
  manuscript\latex\sections\03_materials_methods.tex:139:
> manuscript\latex\sections\03_materials_methods.tex:140:所有 frozen models 均先采用中位数填补缺失值，再进入对应的估计器。入选的树集成模型对特征尺度不敏感，因此建模流
程中未引入额外标准化步骤。HV regression 使用三折 K-fold cross-validation 生成 out-of-fold 预测，用于评价连续硬度响应的拟合能力。四个分类任务使用三折 stratified cross-v
alidation，以保持类别比例在不同划分中的相对稳定。phase-risk 采用 multi-output random-forest classifier，对多个非互斥相标签分别输出风险概率。对于阈值型分类任务，模型输出被保留为阈值
满足概率，并作为后续 evidence-line construction 的输入。表~\ref{tab:frozen_surrogate_models} 总结了六个任务的有效模型池、最终模型和关键参数。
  manuscript\latex\sections\03_materials_methods.tex:141:
  manuscript\latex\sections\03_materials_methods.tex:142:\begin{table*}[!t]
  manuscript\latex\sections\03_materials_methods.tex:143:\centering
  manuscript\latex\sections\03_materials_methods.tex:144:\caption{Selected task-wise surrogate models used for downstre
am evidence-line construction.}



## S4.3 T2 wording

  manuscript\latex\sections\04_results_discussion.tex:48:
  manuscript\latex\sections\04_results_discussion.tex:49:\input{figures/fig7/fig7}
  manuscript\latex\sections\04_results_discussion.tex:50:
  manuscript\latex\sections\04_results_discussion.tex:51:Fig.~\ref{fig:shap_descriptor_attribution}(b) 中，HV-high 进一步刻画 
high-hardness threshold response。Atomic radius mean、metallic radius mean/std.、VEC mean、composition-weighted VEC、shear m
odulus std. 和 \(\delta\) 对该 threshold response 的贡献最突出，表明高硬度正类主要由尺寸错配、电子结构和弹性错配共同识别。与 HV regression 的连续排序相比，HV-high 的 de
pendence plots 在 intermediate radius、moderate modulus spread 和 moderate size mismatch 区间形成更清晰的正 SHAP window。该趋势说明，高硬度标签
倾向于出现在具有足够局域错配、同时仍保持相兼容性的 descriptor state 中。较低错配难以提供强 lattice friction；过高错配通常伴随更强的相分离、ordered/intermetallic competitio
n 或文献数据稀疏性，使高硬度判别同时受到强化潜力和 phase compatibility 的约束~\cite{Zhang2008_SolidSolutionRules,Guo2011_VEC,He2025_BCCFCC_RHEA}。由
此，\(T_1\) hardness-benefit evidence 具有两个互补层次：HV regression 保留连续 hardness trend，HV-high 捕捉 high-hardness retrieval bound
ary，使后续筛选能够同时利用硬度排序和高硬度阈值信息。
  manuscript\latex\sections\04_results_discussion.tex:52:
> manuscript\latex\sections\04_results_discussion.tex:53:Fig.~\ref{fig:shap_descriptor_attribution}(c,d) 给出了 \(T_2\) st
rength-threshold responses 的 descriptor attribution。UTS-high 和 YS-high 都对 test temperature、high-temperature test 和 room
-temperature test 等 processing/testing descriptors 敏感，说明 literature-derived strength labels 需要首先经过测试背景校正。强度数据跨越不同测试温度和加
工状态时，context descriptors 帮助模型区分 room-temperature strengthening 和 high-temperature softening 的基线差异；composition、phase-ten
dency、electronic-structure、size-mismatch 和 elastic-mismatch descriptors 则进一步决定候选在相应背景下是否接近高强标签。换言之，\(T_2\) 捕捉的是 context
-conditioned strength-threshold response，而不是纯成分强度预测。
  manuscript\latex\sections\04_results_discussion.tex:54:
  manuscript\latex\sections\04_results_discussion.tex:55:除 testing context 外，两条 strength task lines 共同依赖 BCC/B2 stabili
zer sum、FCC stabilizer sum、VEC mean、atomic/metallic radius variation、\(\delta\) 和 shear modulus std.。这些 descriptors 分别对
应相倾向、电子结构、尺寸错配和弹性错配，为高强阈值响应提供材料学基础。YS-high 与 UTS-high 的 feature families 相近，但 dependence patterns 并不完全相同：YS-high 更强调屈服起
始阶段的局域错配和相稳定性边界，UTS-high 则更接近持续变形阶段的强化容量和组织承载能力。由此，\(T_2\) 使用 paired strength-threshold evidence，而不是把 YS-high 和 UTS-hig
h 压缩为单一 strength score。
  manuscript\latex\sections\04_results_discussion.tex:56:
  manuscript\latex\sections\04_results_discussion.tex:57:Fig.~\ref{fig:shap_descriptor_attribution}(e) 表明，EL-good 的 duc
tility-safety response 具有更分散的 descriptor origin。Test temperature、shear modulus std.、atomic/metallic radius mean、bulk mo
dulus std.、melting point descriptors 和 atomic radius std. 位于 high-ranking descriptors 中。与 hardness 和 strength tasks 中较清
晰的强化窗口相比，EL-good 的 dependence plots 呈现更强的区间交替：atomic radius std. 在低错配区间对 EL-good 有正贡献，进入中等错配后贡献下降，高端区域仅在少量 ductility-sa
fe records 中出现局部恢复；melting point std. 和 metallic radius std. 从低到中等区间表现出明显减弱趋势。
  manuscript\latex\sections\04_results_discussion.tex:58:



## Source CSV search
C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\workflow_audits\s4_3_fig7_source_package_20260610\S4_3_PHASE_RISK_LABELWISE_SHAP_TOP10.csv

## Existing demo files
C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\figures_demo\s4_3_phase_labelwise_shap\20260616\phase_risk_labelwise_shap_top10.pdf
C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\figures_demo\s4_3_phase_labelwise_shap\20260616\phase_risk_labelwise_shap_top10.png
C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\figures_demo\s4_3_phase_labelwise_shap\20260616\phase_risk_labelwise_shap_top10.svg

