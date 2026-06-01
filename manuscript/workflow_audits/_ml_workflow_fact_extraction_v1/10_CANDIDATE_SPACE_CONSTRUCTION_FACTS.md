# Candidate Space Construction Facts

- `05_candidate_scores.csv`: found；rows=75885；columns=candidate_id, Fe, Co, Ni, Cr, Al, Ti, v2_score_d0, v2_score_worst, v2_score_drop, benefit_score_v2, ductility_safety_score_v2, phase_risk_penalty_v2, OOD_warning_v2, B2_Laves_Sigma_gate_status_v2, uncertainty_warning_v2, total_risk_gated_score_v2, warning_labels, v2_rank, novelty_vs_sealed, final_innovation_score, final_rank, experimental_role。
- `05_candidate_ranking.csv`: found；rows=75885；columns=candidate_id, Fe, Co, Ni, Cr, Al, Ti, v2_score_d0, v2_score_worst, v2_score_drop, benefit_score_v2, ductility_safety_score_v2, phase_risk_penalty_v2, OOD_warning_v2, B2_Laves_Sigma_gate_status_v2, uncertainty_warning_v2, total_risk_gated_score_v2, warning_labels, v2_rank, novelty_vs_sealed, final_innovation_score, final_rank, experimental_role。
- `05_candidate_shortlist.csv`: found；rows=5；columns=candidate_id, Fe, Co, Ni, Cr, Al, Ti, v2_score_d0, v2_score_worst, v2_score_drop, benefit_score_v2, ductility_safety_score_v2, phase_risk_penalty_v2, OOD_warning_v2, B2_Laves_Sigma_gate_status_v2, uncertainty_warning_v2, total_risk_gated_score_v2, warning_labels, v2_rank, novelty_vs_sealed, final_innovation_score, final_rank, experimental_role。
- virtual FeCoNiCrAlTi candidate space facts: score/ranking artifacts contain Fe, Co, Ni, Cr, Al, Ti columns。
- composition constraints source/range/step: not found in extracted current mainline artifacts。
- feasibility constraints: candidate artifacts include `B2_Laves_Sigma_gate_status_v2`, `OOD_warning_v2`, `uncertainty_warning_v2`, `warning_labels`, `experimental_role`。
- candidate-space source clarity: partial。
- optimality interpretation: not extracted / not supported；candidate artifacts include `not_optimum` in warning_labels。
