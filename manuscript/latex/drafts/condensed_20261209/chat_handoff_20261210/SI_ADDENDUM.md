# 4.1–4.4 配套 SI 增补稿（保留原聊天文字）

状态：待集成。以下是已交付的中文增补文字、表格和数据安排，不代表已生成补充CSV或已编译。以现有独立 SI 的 S1–S3 为骨架，动态编号，禁止覆盖原SI。

## S1.3 Additional statistics of dataset distributions

为进一步比较不同预测任务在成分空间中的覆盖范围，对各任务数据中的名义成分进行统计，并结合元素含量及组合描述符的分布开展对照。Fig. 4(a) 采用分位范围归一化后的多维成分坐标展示各任务的分布特征，其中细线表示不同成分记录的分布轨迹，粗线和半透明色带分别表示各任务的中位数及四分位区间。

各力学性能任务的工作阈值及标签统计见 Table S1。Fig. 4(b) 所对应的完整性能分布统计量及 Fig. 4(c) 所对应的相标签共现矩阵作为补充数据提供，用于描述不同任务的成分覆盖、性能分布及相标签关联特征。

## S2.6 Feature optimization and out-of-fold performance

Table S. Feature optimization results for the six prediction tasks.

| Task | Initial features | Selected features | Initial metric | Optimized metric | Gain |
|---|---:|---:|---:|---:|---:|
| HV regression | 180 | 50 | 0.787 | 0.811 | 0.024 |
| HV-high | 180 | 120 | 0.931 | 0.943 | 0.012 |
| YS-high | 180 | 135 | 0.833 | 0.866 | 0.033 |
| UTS-high | 180 | 137 | 0.827 | 0.860 | 0.033 |
| EL-good | 180 | 62 | 0.834 | 0.852 | 0.018 |
| Phase-risk | 179 | 148 | 0.924 | 0.932 | 0.008 |

表格中使用与Fig. 5一致的三位小数显示。完整精度数据保存于补充CSV中。部分初始基线与最终OOF评价口径不同，保留真实记录，不能把差值都归因于严格的单因素消融。

Table S. Classification metrics of the selected mechanical-property surrogate models.

| Task | PR-AUC | ROC-AUC | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|---:|
| HV-high | 0.943 | 0.967 | 0.903 | 0.818 | 0.858 |
| YS-high | 0.866 | 0.935 | 0.811 | 0.773 | 0.792 |
| UTS-high | 0.860 | 0.923 | 0.834 | 0.778 | 0.805 |
| EL-good | 0.852 | 0.865 | 0.761 | 0.816 | 0.787 |

精确率、召回率和F1-score对应0.5判别阈值，采用当前正文及最终图表对应的评价记录。正式表号由SI自动编号确定。保留HV MAE/RMSE/R²/Spearman、EL Brier score、混淆矩阵和九类相标签结果。逐项回查冻结数据，不根据显示小数反推未舍入值。

## S2.7 SHAP calculation and descriptor attribution

基于优化后的六项代理模型及对应的任务专用特征表，采用 TreeExplainer 计算各输入描述符对模型预测响应的贡献。对于任务中的第 j 个描述符，其平均绝对 SHAP 值表示为

\begin{equation}
I_j=\frac{1}{N}\sum_{i=1}^{N}|\phi_{ij}|,
\end{equation}

其中，N 为参与归因计算的记录数量，$\phi_{ij}$ 为第 i 条记录中第 j 个描述符对模型输出的 SHAP 贡献。硬度回归的 SHAP 值采用与预测硬度一致的数值尺度，四项二分类任务采用各自正类预测响应对应的输出尺度。

相风险任务包含九个相标签，每个相标签采用相应的二分类估计器。为综合评价不同描述符在多标签相预测中的重要性，计算各标签平均绝对 SHAP 值的均值：

\begin{equation}
I_j^{\mathrm{phase}}=
\frac{1}{L}\sum_{\ell=1}^{L}I_{j,\ell},
\end{equation}

其中，$L=9$，$I_{j,\ell}$ 为第 j 个描述符在第 $\ell$ 个相标签预测中的平均绝对 SHAP 值。进一步分别计算各相标签的特征重要性，以分析不同相结构所对应的描述符贡献差异。

正文 Fig. 7 重点展示与合金成分设计相关的元素组成及物性描述符。各任务的完整特征排序，包括加工及测试条件相关特征，作为补充数据提供。每项任务选取四项代表性描述符绘制依赖图，共包含24项特征依赖关系。依赖图筛选要求有效记录数不少于80、不同特征取值数不少于20，类别特征的主导取值比例不超过0.30。

完整特征重要性、代表性依赖图的数据及九类相标签的独立归因结果分别保存在相应的 Supplementary Data 中。

Table S. Representative descriptors for the SHAP dependence analysis.

| Task | Dependence descriptor 1 | Descriptor 2 | Descriptor 3 | Descriptor 4 |
|---|---|---|---|---|
| HV regression | Atomic radius mean | Metallic radius mean | Metallic radius std. | Shear modulus std. |
| HV-high | Atomic radius mean | Metallic radius mean | Metallic radius std. | Shear modulus std. |
| UTS-high | Electronegativity std. | Atomic radius mean | Melting point std. | Shear modulus std. |
| YS-high | Atomic radius std. | Atomic radius mean | Melting point std. | Shear modulus std. |
| EL-good | Atomic radius std. | Electronegativity mean | Melting point std. | Metallic radius std. |
| Phase-risk | VEC mean | Shear modulus mean | Atomic radius mean | Electronegativity mean |

现有补充图路径：
manuscript/latex/figures/Sl/s4_3_phase_labelwise_shap/20260616/phase_risk_labelwise_shap_top10.png

建议图注（自动编号，预计 Fig. S2）：
Label-wise SHAP feature importance for the nine phase labels in the phase-risk surrogate model. The ten leading descriptors for each phase label are ranked according to their mean absolute SHAP values.

## S3.6 Composition-space representation

为展示六元候选成分在受限成分空间中的分布，首先将 Fe、Co、Ni、Cr、Al 和 Ti 的名义含量归一化为原子分数向量 $\mathbf{c}$，使各元素原子分数之和为1。考虑成分数据的定和约束，对归一化后的成分向量采用中心化对数比（centered log-ratio，CLR）变换：

\begin{equation}
z_{i,k}=\ln(c_{i,k}+\varepsilon)
-\frac{1}{6}\sum_{j=1}^{6}\ln(c_{i,j}+\varepsilon),
\end{equation}

其中，$c_{i,k}$ 为第 i 个候选中第 k 种元素的原子分数，$\varepsilon=10^{-9}$，用于处理四元参照成分中的零含量元素。

对 CLR 变换后的六维坐标进行标准化，随后采用主成分分析提取前两个主成分 C₁ 和 C₂，其方差解释率分别约为30.20%和21.80%，累计解释率为52.00%。进一步采用基于中位数及四分位距的反双曲正弦变换调整坐标的显示范围：

\begin{equation}
C_k^{*}=\operatorname{asinh}
\left[
\frac{C_k-\operatorname{median}(C_k)}
{1.8\,\operatorname{IQR}(C_k)}
\right],
\qquad k=1,2.
\end{equation}

在绘图阶段，采用固定随机种子42生成微小高斯显示扰动，其标准差为对应显示坐标范围的0.25%，以改善密集候选点的可视化效果。

上述坐标变换用于 Fig. 8 中候选成分的二维分布展示。四项目标平均响应、Pareto 层级及适用域支持分别叠加至同一坐标体系中，候选成分的原始预测响应和排序结果保持不变。

## 补充数据工作清单（尚未生成文件）

| 文件名 | 内容 |
|---|---|
| Data_S6_dataset_distributions.csv | 成分覆盖及性能分布统计 |
| Data_S7_phase_cooccurrence.csv | 九类标签完整共现矩阵 |
| Data_S8_feature_optimization.csv | Fig.5完整精度优化前后指标 |
| Data_S9_oof_performance.csv | Fig.6完整模型评价 |
| Data_S10_phase_labelwise_metrics.csv | 九类相标签指标 |
| Data_S11_shap_feature_importance.csv | 六任务全特征归因 |
| Data_S12_shap_dependence.csv | 24项依赖关系 |
| Data_S13_phase_labelwise_shap.csv | 九标签90条归因 |
| Data_S14_composition_coordinates.csv | Fig.8最终二维显示坐标 |

Data S1–S5 已在上一阶段提交。不得重建、覆盖或与新导出混淆。新增S6–S14须从原始冻结来源提取，缺失者标PENDING，不宣称已完成。SI编号随实际集成自动生成。S2.6等标题为本窗口提案，不是硬编码编号。

4.4候选表建议在原有名义成分及验证角色等字段基础上增加代表性综合排名（REP rank 只作内部算法来源名；稿件面向读者宜称 representative-candidate rank，不引入旧路线叙事），如宽度不足可在SI中保留已有表而非强行扩宽。数据如下：

| Alloy | Pareto rank | REP rank | Domain | T1 | T2 | T3 | T4 | T5 |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| A | 0 | 430 | OOD | 0.541 | 0.457 | 0.751 | 0.979 | 0.350 |
| B | 0 | 1 | ND | 0.844 | 0.945 | 0.349 | 0.979 | 0.750 |
| C | 0 | 7 | ND | 0.712 | 0.956 | 0.396 | 0.979 | 0.750 |
| D | 0 | 614 | OOD | 0.434 | 0.292 | 0.971 | 0.933 | 0.350 |

S1–4四目标算术平均、Pareto层级、代表性候选综合排序是不同概念。A/D保留不同角色，不能写成事后挑选。排名详细来源已在Data S5，不重复建立数据。
