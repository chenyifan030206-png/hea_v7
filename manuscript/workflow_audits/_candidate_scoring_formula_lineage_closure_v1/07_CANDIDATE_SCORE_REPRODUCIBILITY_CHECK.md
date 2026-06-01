# Candidate score reproducibility check

## final innovation score
- rows: 75885
- max_abs_diff: 9.996344030316351e-17
- formula_match: True
- final_score_monotonic_decreasing: True
- final_rank_sequence_match: True

## v2 per-dilution score
- per_dilution_rows_checked: 531195
- total_score_max_abs_diff: 1.8214596497756474e-16
- per_dilution_total_formula_match: True
- gate_mismatch_count: 0
- ranking_rows: 75885
- v2_score_monotonic_decreasing: True
- v2_rank_sequence_match: True

## 判断
- `final_innovation_score` 可由 final artifact columns 精确复现。
- `v2` per-dilution `total_risk_gated_score_v2` 可由 v2 scores columns 精确复现。
- candidate-level ranking row 中的 `benefit_score_v2` / `phase_risk_penalty_v2` 来自 d=0 source row，而 `total_risk_gated_score_v2` 来自 worst dilution row；因此不能仅用 ranking row 的 source columns 重建 candidate-level total score。
