# Build script formula trace

## final innovation seal script
- source: `outputs/feature_optimized_mainline_final_innovation_seal/build_final_innovation_seal.py`
- 读取：`reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_ranking.csv`
- 复制 v2 ranking：`cand = v2_rank.copy()`
- 新增：`novelty_vs_sealed = inherited/new_CAND_candidate`
- final formula：`final_innovation_score = total_risk_gated_score_v2 + 0.02 if novelty_vs_sealed == new_CAND_candidate else total_risk_gated_score_v2`
- 排名：按 `final_innovation_score` 降序排序；`final_rank = 1..N`。

## v2 refreeze script
- source: `outputs/feature_optimized_mainline_v2_refreeze_completion/build_refreeze_completion.py`
- 读取：`reports/candidate_dilution_grid.csv`
- 计算候选特征：`candidate_features_for_task()`
- 预测任务输出后生成 `benefit_score_v2`、`phase_risk_penalty_v2`、`ood_penalty_v2`、`total_risk_gated_score_v2`。
- v2 ranking 按 `total_risk_gated_score_v2` 降序排序。

## 与 YAML 的关系
- final seal script：未直接读取 scoring/space YAML。
- v2 refreeze script：未直接读取 scoring/space YAML；但读取由正式 candidate pipeline 生成的 `candidate_dilution_grid.csv`，该 grid 可追溯到 `candidate_space.yaml` 和 dilution 配置。
- 正式 module `src/hea_v7/candidate_scoring.py` 读取 `candidate_scoring.yaml`，但这不是 v2 refreeze hard-coded formula 的直接来源。
