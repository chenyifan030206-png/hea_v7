# Candidate scoring formula lineage closure audit

## 任务目的
核对 `configs/candidate_scoring.yaml`、`configs/candidate_space.yaml`、v2 refreeze build script 与 final innovation seal candidate artifacts 之间的真实 lineage。

## 读取范围
- `configs/candidate_scoring.yaml`
- `configs/candidate_space.yaml`
- `outputs/feature_optimized_mainline_final_innovation_seal/build_final_innovation_seal.py`
- `outputs/feature_optimized_mainline_v2_refreeze_completion/build_refreeze_completion.py`
- `src/hea_v7/candidate_space.py`
- `src/hea_v7/candidate_scoring.py`
- `src/hea_v7/dilution.py`
- `reports/feature_optimized_mainline_final_innovation_seal/99_final_innovation_seal_report.md`
- `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_scores.csv`
- `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_ranking.csv`
- `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv`
- `reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv`
- `reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_ranking.csv`
- `reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_shortlist.csv`
- `reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scoring_protocol.md`
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/09_CANDIDATE_SPACE_CONSTRAINT_SCORE_FORMULA_AUDIT.md`
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/10_CANDIDATE_SHORTLIST_SCORE_ROLE_FINAL_TABLE.csv`

## 结论预览
- `configs/candidate_scoring.yaml` 是否被 final seal build script 直接读取：no。
- `configs/candidate_space.yaml` 是否被 final seal build script 直接读取：no。
- final seal build script 直接读取 `reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_ranking.csv`，再增加 novelty bonus 生成 `final_innovation_score`。
- v2 refreeze scoring script 使用硬编码 v2 公式；原始正式 scoring module `src/hea_v7/candidate_scoring.py` 读取 `candidate_scoring.yaml`，但不是 final seal build script 的直接公式来源。

## 边界
本审计未重跑 candidate screening，未修改候选 artifact，未生成图，未改 manuscript sections。
