# Legacy dilution / C0 / AlSi10Mg risk audit

## 是否进入当前 final ranking
- `build_final_innovation_seal.py` 不直接读取 `candidate_space.yaml`，也不直接读取 C0/AlSi10Mg 字段。
- 但 `build_final_innovation_seal.py` 读取 `03_v2_candidate_ranking.csv`，该 ranking 来自 `build_refreeze_completion.py`。
- `build_refreeze_completion.py` 读取 `reports/candidate_dilution_grid.csv`。
- `reports/candidate_dilution_grid.csv` 的正式生成函数 `write_dilution_grid()` 使用 `candidate_space.yaml` 中的 dilution 配置，因此 AlSi10Mg dilution lineage 间接存在于 v2 ranking 的 `v2_score_worst` / `total_risk_gated_score_v2`。

## C0 legacy
- `candidate_space.yaml` 包含 C0 baseline rows。
- final ranking 的 top rows 为 CAND_*，不是 C0 rows。
- final script 使用 `reports/final_experimental_shortlist_v3.csv` 仅做 `novelty_vs_sealed` 标签，不把 C0 作为当前 final CAND role。

## 风险结论
- 对当前 316L validation-route 写作：不能把 `candidate_space.yaml` 的 AlSi10Mg dilution 配置写成当前 316L 实验路线。
- Methods 3.3 可写为：final CAND ranking 使用 v2 refreeze candidate-ranking artifact；该 artifact 包含 dilution-aware worst-score logic，但其 substrate lineage 来自旧 config，需保守表述或放入 SI/limitation。
