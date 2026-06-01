# Method design and rationale

REP-CAND v1 是派生路线，只用于透明化地审计和补充当前 CAND route 的多目标协同证据，不替代 `feature_optimized_mainline_final_innovation_seal`。

## 为什么使用 frozen candidate pool
本任务不重训模型、不重跑 final screening，只读取已有 frozen candidate scores/ranking/shortlist 和 v2 refreeze per-dilution scores。

## 为什么不用 MOBO/qEHVI
当前任务不是新实验闭环优化，也没有可更新的实验观测、后验 surrogate 或 acquisition loop；因此使用 Pareto front、reference profiles 和 weight sensitivity consensus 更符合派生审计目标。

## 五条证据线
1. hardness / strengthening benefit: HV_pred_v2 + hv_high_probability_v2。
2. YS / UTS strength-threshold: ys_high_probability_v2 + uts_high_probability_v2。
3. EL / ductility-safety: elong_good_probability_v2 / ductility_safety_score_v2。
4. phase-risk / phase-compatibility: phase_risk_penalty_v2 转为 phase safety。
5. OOD / uncertainty / applicability-domain: OOD_warning_v2 和 uncertainty_warning_v2 作为边界证据。

OOD 不作为自动排除，除 extreme_ood 在角色分配中受限制；所有 REP candidates 仍为 validation-priority compositions，不是 optimum alloys。
