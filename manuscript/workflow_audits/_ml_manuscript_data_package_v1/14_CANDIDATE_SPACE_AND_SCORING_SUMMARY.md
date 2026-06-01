# Candidate space and scoring 摘要

- candidate_scores rows: 75885
- candidate_scores columns: candidate_id, Fe, Co, Ni, Cr, Al, Ti, v2_score_d0, v2_score_worst, v2_score_drop, benefit_score_v2, ductility_safety_score_v2, phase_risk_penalty_v2, OOD_warning_v2, B2_Laves_Sigma_gate_status_v2, uncertainty_warning_v2, total_risk_gated_score_v2, warning_labels, v2_rank, novelty_vs_sealed, final_innovation_score, final_rank, experimental_role
- candidate_ranking rows: 75885
- candidate_ranking columns: candidate_id, Fe, Co, Ni, Cr, Al, Ti, v2_score_d0, v2_score_worst, v2_score_drop, benefit_score_v2, ductility_safety_score_v2, phase_risk_penalty_v2, OOD_warning_v2, B2_Laves_Sigma_gate_status_v2, uncertainty_warning_v2, total_risk_gated_score_v2, warning_labels, v2_rank, novelty_vs_sealed, final_innovation_score, final_rank, experimental_role
- candidate_shortlist rows: 5

## 组成列
- Fe, Co, Ni, Cr, Al, Ti

## score / warning 列
- v2_score_d0
- v2_score_worst
- v2_score_drop
- benefit_score_v2
- ductility_safety_score_v2
- phase_risk_penalty_v2
- OOD_warning_v2
- uncertainty_warning_v2
- total_risk_gated_score_v2
- warning_labels
- v2_rank
- final_innovation_score
- final_rank

## 缺失或不完整项
- 若 score 公式未在 artifact 中明示，则只能记录已有 score columns，不能重构公式。
- 候选只能称为 validation-priority compositions，不能称为 optimum/global/best alloy。
