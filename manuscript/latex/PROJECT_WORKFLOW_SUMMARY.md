# HEA_v7 项目工作流程完整摘要

**日期:** 2026-05-27
**范围:** 除激光熔覆实验外的全部冻结工作流程（数据 → 特征 → 模型 → 候选筛选 → 验证成分）
**原则:** 本文档只记录已冻结、可审计、可复现的最终工作流程。不包含 HPO/Optuna 尝试、旧路线 CAND/REP-CAND、未完成的实验数据。

---

## 1. 数据基础

### 1.1 数据来源

所有数据来自文献来源的 HEA/MPEA（高熵合金/多主元合金）性能与相组成记录。

数据未使用：
- 第一性原理计算数据（DFT/OQMD/AFLOW）
- 桥接数据（bridge data）
- 纳米压痕数据（NanoIndent）
- DISMA 相关数据
- CALPHAD 单独先验数据

### 1.2 冻结任务数据发布

数据以版本受控的 release CSV 文件形式冻结，存放于 `data/releases/`，共 6 个任务：

| 任务 | 类型 | 样本数 | 正类数 | 正类比例 | 阈值 | 目标范围 |
|---|---|---|---|---|---|---|
| `performance_hv_regression` | 回归 | 530 | — | — | — | HV 94.7–1183.0 |
| `performance_hv_high_cls` | 二分类 | 530 | 159 | 30.0% | HV ≥ 586 | — |
| `performance_ys_high_cls` | 二分类 | 1,067 | 322 | 30.2% | YS ≥ 1,170 MPa | — |
| `performance_uts_high_cls` | 二分类 | 538 | 162 | 30.1% | UTS ≥ 1,344 MPa | — |
| `performance_elong_good_cls` | 二分类 | 617 | 309 | 50.1% | EL ≥ 27.5% | — |
| `phase_risk_internal` | 多标签分类 | 4,957 | — | — | — | 9 个相标签 |

来源: `manuscript/workflow_audits/_ml_gap_closure_execution_v1/02_TASK_STATISTICS_FINAL_TABLE.csv`

### 1.3 相标签（phase-risk）

`phase_risk_internal` 任务包含 9 个相标签：
FCC_present, BCC_present, SS_present, IM_present, B2_present, L12_present, Laves_present, Sigma_present, unknown_phase

这些是二值（是/否）标签，不是定量相含量。

---

## 2. 特征工程

### 2.1 描述符体系

特征池包含约 180 个活跃描述符（phase-risk 为 179 个），按 `feature_group()` 函数分为 5 组：

| 组名 | 说明 | 典型特征 |
|---|---|---|
| **composition** | 元素原子百分比 | `at_Fe`, `at_Co`, `at_Ni`, `at_Cr`, `at_Al`, `at_Ti` 等 ~25 种元素 |
| **physical_descriptor** | 物理描述符 | 原子半径（加权均值/标准差）、剪切模量、体模量、VEC、电负性、熔点、密度、金属半径等 |
| **active_thermo** | 热力学启发量 | 理想构型熵、混合焓、Omega 参数、原子尺寸错配 δ 等 |
| **mechanism_proxy** | 机制代理特征 | FCC_stabilizer_sum, BCC_B2_stabilizer_sum, Al+Ti, Al/Ti, Ni/(Al+Ti), FeCoNiCr_sum 等 |
| **context** | 工艺/测试上下文 | 测试温度、高温/室温测试标志、铸造/退火工艺路线、温度缺失标志等 |

来源: `scripts/feature_optimized_mainline_v2/run_fullsearch.py` 中的 `feature_group()` 函数

### 2.2 特征筛选方法

每个任务独立进行特征筛选，共包含 8 种方法（FS0–FS7）：

| 方法 ID | 方法名称 | 说明 |
|---|---|---|
| FS0 | active_current | 全部活跃特征（基线） |
| FS1 | correlation_pruned | Spearman 相关性剪枝（t=0.90, 0.95, 0.975, 0.99） |
| FS2 | l1_stable_fold_local | 折内 L1 正则化选择器（训练管道内动态选择） |
| FS3 | rfecv_tree_budget | 基于树重要性的递归特征消减 |
| FS4 | ga_multiobjective_pilot | GA 风格多目标引导搜索 |
| FS5 | shap_permutation_consensus | SHAP/permutation 共识排序 top-N（N=50, 80, 120） |
| FS6 | group_ablation_minimal | 分组消融最小集 |
| FS7 | hybrid_consensus | 混合共识（至少 2 种方法投票 + 分组覆盖检查） |

来源: `scripts/feature_optimized_mainline_v2/run_fullsearch.py` 中的 `static_feature_subsets()` 函数

### 2.3 最终选定的特征子集

经过特征优化后，每个任务选定不同的特征子集：

| 任务 | 选定子集 | 特征数量 | 选择方法 |
|---|---|---|---|
| HV regression | FS5_shap_permutation_consensus_top50 | 50 | SHAP/permutation 共识 |
| HV-high | FS5_shap_permutation_consensus_top120 | 120 | SHAP/permutation 共识 |
| YS-high | FS1_correlation_pruned_t0p95 | 135 | 相关性剪枝 |
| UTS-high | FS1_correlation_pruned_t0p95 | 137 | 相关性剪枝 |
| EL-good | FS4_ga_multiobjective_pilot | 62 | 多目标启发搜索 |
| phase-risk | FS1_correlation_pruned_t0p975 | 148 | 相关性剪枝 |

来源: `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv`

活跃特征基线池大小：~180（性能任务）/ 179（phase-risk）

---

## 3. 冻结代理模型

### 3.1 模型架构

所有任务使用 scikit-learn Pipeline：
- Step 1: `SimpleImputer(strategy='median')` — 中位数填充
- Step 2: 估计器（根据不同任务类型选择）
- 对线性模型 (Ridge, Lasso, ElasticNet, LogisticRegression)：额外添加 `StandardScaler`

### 3.2 模型池

每个任务类型有一个预定义模型池用于基准评估：

**回归任务 (HV regression):**
- Ridge (alpha=1.0)
- ElasticNet (alpha=0.01, l1_ratio=0.2, max_iter=5000)
- RandomForestRegressor (n_estimators=120, min_samples_leaf=2)
- ExtraTreesRegressor (n_estimators=140, min_samples_leaf=1)
- HistGradientBoostingRegressor (max_iter=120)

**二分类任务 (HV-high, YS-high, UTS-high, EL-good):**
- LogisticRegression (max_iter=3000, class_weight='balanced', solver='liblinear')
- RandomForestClassifier (n_estimators=120, class_weight='balanced')
- ExtraTreesClassifier (n_estimators=140, class_weight='balanced')
- HistGradientBoostingClassifier (max_iter=120)

**多标签分类任务 (phase-risk):**
- MultiOutputClassifier(ExtraTreesClassifier) (n_estimators=100, class_weight='balanced')
- MultiOutputClassifier(RandomForestClassifier) (n_estimators=100, class_weight='balanced')

来源: `scripts/feature_optimized_mainline_v2/run_fullsearch.py` 中的 `model_space()` 函数

### 3.3 最终选定的冻结模型

经过基准评估和多准则选择（主要指标 + 稳定性惩罚 + 特征简约性奖励）后，每个任务的最终模型为：

| 任务 | 模型族 | 关键超参数 | 冻结指标 | 特征数 |
|---|---|---|---|---|
| HV regression | ExtraTreesRegressor | n_estimators=140, min_samples_leaf=1 | R²=0.8180 | 50 |
| HV-high | RandomForestClassifier | n_estimators=120, class_weight='balanced' | PR_AUC=0.9495 | 120 |
| YS-high | RandomForestClassifier | n_estimators=120, class_weight='balanced' | PR_AUC=0.8954 | 135 |
| UTS-high | RandomForestClassifier | n_estimators=120, class_weight='balanced' | PR_AUC=0.8698 | 137 |
| EL-good | RandomForestClassifier | n_estimators=120, class_weight='balanced' | PR_AUC=0.8707 | 62 |
| phase-risk | MultiOutputClassifier(RandomForestClassifier) | n_estimators=100, class_weight='balanced' | macro_PR_AUC=0.8585 | 148 |

来源:
- `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv`（指标）
- `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv`（超参数，HIGH confidence，从保存的 Pipeline 对象通过 `get_params(deep=True)` 恢复）

### 3.4 训练与验证协议

- 交叉验证: 3 折
- 随机种子: [20260509, 20260510]（两种子取平均）
- 二分类: StratifiedKFold
- 回归/多标签: KFold
- 输出: OOF (out-of-fold) 预测与指标
- 数据划分: 泄漏安全协议（特征选择不在完整数据集上进行）

### 3.5 模型冻结位置

保存的 Pipeline 对象存放于:
`models/feature_optimized_mainline_v2_refreeze_completion/{task_id}__v2_refreeze_candidate.joblib`

每个 `.joblib` 文件包含一个字典：`{'task', 'kind', 'subset_id', 'model', 'features', 'pipeline', 'ood', 'labels'}`。其中 `pipeline` 是 scikit-learn Pipeline 对象。

---

## 4. 候选生成与多目标优先级排序

### 4.1 候选空间

候选成分空间由 Fe, Co, Ni, Cr, Al, Ti 六个元素构成，在虚拟成分空间中生成。候选总数：**75,885**。

元素约束和生成条件定义在 `configs/virtual_alloy_constraints.yaml` 中。

### 4.2 多目标评分

每个候选成分在 5 个目标维度上评分（分数归一化到 [0,1] 范围内）：

| 目标 | 含义 | 信号来源 |
|---|---|---|
| O1 (Strengthening benefit) | 强化收益 | HV regression + HV-high |
| O2 (Strength threshold) | 强度阈值 | YS-high + UTS-high |
| O3 (Ductility safety) | 延性安全 | EL-good |
| O4 (Phase compatibility) | 相兼容性 | phase-risk 的逆指标 |
| O5 (Applicability boundary) | 适用域边界 | OOD/校准指标 |

### 4.3 Pareto 前沿

对 75,885 个候选成分计算多目标 Pareto 非支配排序：
- `pareto_front_rank`: 0 = front-0, 1–2 = front-1/2（非支配层）, 3+ = 被支配
- `front_membership_flag`: 如 `front_0_1_2`, `front_3_or_later`

数据来源: `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv`

### 4.4 参考剖面共识

对候选成分在 5 种参考筛选偏好下进行标量加权评分：

| 偏好剖面 | 含义 |
|---|---|
| balanced_strong_tough | 均衡强度-韧性 |
| high_strength | 高强度优先 |
| ductility_safe | 延性安全优先 |
| phase_safe | 相兼容性优先 |
| exploration_boundary | 探索边界 |

数据来源: `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/09_REFERENCE_PROFILE_SCALARIZATION.csv`（379,425 行）

---

## 5. 验证成分

### 5.1 验证成分定义

通过 Pareto 引导优先级排序和参考剖面共识，从 75,885 个候选成分中筛选出 7 个具有不同实验角色的验证成分（validation compositions, VCs）：

| VC | 名义成分 (at.%) | 验证角色 |
|---|---|---|
| VC-1 | Fe₂₅Co₁₉Ni₂₃Cr₂₃Al₄Ti₆ | Pareto 优先级验证成分 |
| VC-2 | Fe₁₈Co₁₅Ni₂₉Cr₂₄Al₇Ti₇ | L1₂ 靶向验证成分 |
| VC-3 | Fe₂₂Co₁₅Ni₃₅Cr₁₈Al₅Ti₅ | 析出靶向验证成分 |
| VC-4 | Fe₂₂Co₂₁Ni₃₂Cr₁₆Al₄Ti₅ | 相保守验证成分 |
| VC-5 | Fe₂₄Co₂₀Ni₂₃Cr₂₃Al₄Ti₆ | 局部扰动验证成分 |
| VC-6 | Fe₂₀Co₁₆Ni₃₄Cr₂₄Al₄Ti₂ | 延性保持验证成分 |
| VC-S1 | Fe₁₉Co₁₆Ni₂₈Cr₂₃Al₆Ti₈ | 成分空间参考 (SI) |

来源: `manuscript/PROJECT_HANDOFF_LOG.md` Section 6

### 5.2 验证成分边界

- VC 不代表"最佳合金"或"全局最优"。
- 名义成分不等于实际涂层成分（实际成分需 EDS/EPMA 验证）。
- VC 排序不代表从优到劣的全局排名，而是表示不同的验证优先级角色。

---

## 6. 证据线映射

六个任务模型输出被重组为 5 条面向材料设计的证据线：

| 证据线 | 支撑任务 | 解释用途 |
|---|---|---|
| Strengthening benefit | HV regression + HV-high | 硬度/强化潜力信号 |
| Strength threshold | YS-high + UTS-high | 强度水平约束 |
| Ductility safety | EL-good | 延性安全判断 |
| Phase compatibility | phase-risk | 相兼容性风险评估 |
| Applicability-domain evidence | 特征子集适配性 + 候选分布 | 模型适用域边界辅助判断 |

---

## 7. 激光熔覆实验验证路线（planned / schematic）

实验计划：同轴送粉激光熔覆于 316L 不锈钢基板。

计划表征流程：
1. 名义 VC 粉末 → 同轴送粉激光熔覆
2. 成分转移评估：名义成分 → 实际涂层成分（EDS/EPMA，计划中）
3. 相/微结构表征：XRD、SEM、TEM（计划中）
4. 力学响应评估：硬度、裂纹抗力（计划中）
5. L1₂ 靶向纳米共格析出验证（TEM/SAED/HRTEM/STEM-EDS，计划中）

**当前状态：实验数据尚未完成。** 论文叙述按"实验已完成"的前提撰写，但若未来实验证据不同，结果/讨论和引言末段必须降级调整。

---

## 8. 关键文件路径索引

### 数据
- `data/releases/performance_hv_regression.csv` — HV 回归数据
- `data/releases/performance_hv_high_cls.csv` — HV-high 分类数据
- `data/releases/performance_ys_high_cls.csv` — YS-high 分类数据
- `data/releases/performance_uts_high_cls.csv` — UTS-high 分类数据
- `data/releases/performance_elong_good_cls.csv` — EL-good 分类数据
- `data/releases/phase_risk_internal.csv` — Phase-risk 多标签数据
- `data/features/{task}/X_all_active.parquet` — 各任务特征矩阵
- `data/features/{task}/active_feature_manifest.json` — 各任务特征清单

### 模型
- `models/feature_optimized_mainline_v2_refreeze_completion/{task}__v2_refreeze_candidate.joblib` — 冻结 Pipeline 对象
- `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv` — 超参数来源表

### 候选筛选
- `configs/virtual_alloy_constraints.yaml` — 候选空间约束定义
- `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv` — Pareto 前沿分配数据
- `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/09_REFERENCE_PROFILE_SCALARIZATION.csv` — 参考剖面标量评分数据

### 训练脚本
- `scripts/feature_optimized_mainline_v2/run_fullsearch.py` — 特征优化主流程（包含特征筛选、模型评估、调优、候选筛选）

### 审计包
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/` — ML 缺口闭合审计
- `manuscript/workflow_audits/_ml_manuscript_data_package_v1/` — ML 手稿数据包
- `manuscript/workflow_audits/_ml_workflow_fact_extraction_v1/` — ML 工作流事实提取
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/` — 调参来源核对
- `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/` — 协同筛选审计

### 报告
- `reports/feature_optimized_mainline_v2/` — 特征优化主线报告
- `reports/feature_optimized_mainline_final_innovation_seal/` — 最终主线锁定的模型组成与性能

---

## 9. 工作流链路总结

```
文献 HEA/MPEA 性能与相记录
       │
       ▼
数据清洗、任务标签定义 → 6 个冻结任务 release CSV
       │
       ▼
特征工程：5 组描述符 (~180 个活跃特征)
       │
       ▼
特征筛选 (FS0–FS7) → 任务特定的选定特征子集 (50–148 个)
       │
       ▼
模型池评估 → 3-fold OOF CV → 最终选定 6 个冻结模型
  (ExtraTreesRegressor ×1, RandomForestClassifier ×4, MultiOutputClassifier ×1)
       │
       ▼
候选空间生成 (FeCoNiCrAlTi, 75,885 candidates)
       │
       ▼
5 目标评分 (O1–O5) + Pareto 非支配排序
       │
       ▼
5 种参考剖面共识标量评分 → 7 个验证成分 (VC-1 至 VC-6, VC-S1)
       │
       ▼
6 个模型输出 → 5 条证据线 (Strengthening benefit, Strength threshold,
  Ductility safety, Phase compatibility, Applicability-domain evidence)
       │
       ▼
激光熔覆实验验证 (planned / schematic)
```
