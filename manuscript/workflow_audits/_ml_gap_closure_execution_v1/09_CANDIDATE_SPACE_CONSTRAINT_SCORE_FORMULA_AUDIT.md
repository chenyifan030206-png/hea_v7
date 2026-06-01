# Candidate-space constraint / score formula audit

## Candidate-space row count
- candidate_scores rows: 75885
- candidate_ranking rows: 75885

## Composition variables and computed ranges
- Fe: min=18.0, max=30.0, unique_n=13, inferred_step=0.9999999999999964 (`computed_from_artifact`)
- Co: min=15.0, max=28.000000000000004, unique_n=14, inferred_step=1.0 (`computed_from_artifact`)
- Ni: min=20.0, max=38.0, unique_n=19, inferred_step=0.9999999999999964 (`computed_from_artifact`)
- Cr: min=10.0, max=25.0, unique_n=16, inferred_step=0.9999999999999982 (`computed_from_artifact`)
- Al: min=0.0, max=10.0, unique_n=9, inferred_step=0.9999999999999991 (`computed_from_artifact`)
- Ti: min=0.0, max=8.0, unique_n=9, inferred_step=0.9999999999999991 (`computed_from_artifact`)

## Score / ranking columns
- v2_score_d0
- v2_score_worst
- v2_score_drop
- benefit_score_v2
- ductility_safety_score_v2
- phase_risk_penalty_v2
- OOD_warning_v2
- B2_Laves_Sigma_gate_status_v2
- uncertainty_warning_v2
- total_risk_gated_score_v2
- warning_labels
- v2_rank
- novelty_vs_sealed
- final_innovation_score
- final_rank

## Explicit formula / weights
- explicit formula found: no explicit formula text confirmed in scanned artifact during this run.
- weights found: not confirmed.

## Missing formula / constraints
- 原始候选空间设计规则和评分公式仍为 partial；本文件仅给出 artifact 中字段和从 artifact 计算的范围/步长。

## Safe wording
- 可写：基于已冻结 candidate_scores/ranking artifact 的 constrained FeCoNiCrAlTi candidate-space 描述和 validation-priority prioritization。
- 不可写：hidden score formula 已完全复现、global optimum、best alloy、ranking proves coating performance。
