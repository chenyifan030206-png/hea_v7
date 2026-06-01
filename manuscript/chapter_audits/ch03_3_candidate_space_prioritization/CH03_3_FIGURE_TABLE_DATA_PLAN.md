# Methods 3.3 Figure / Table / Data Plan

## Fig. 7

- Fig. 7 是 Results 4.4 图，不是 Methods 3.3 结果图。
- Methods 3.3 可在文字中说明 later candidate-space visualization 的 protocol role，但不能展示为 CAND discovery result。
- 已检查 v4 prototype：
  - `manuscript/figures/_prototype_redesign_v4/FIG7_V4_DESIGN_NOTE.md`
  - `fig7_cand_discovery_v4.svg`
  - `fig7_cand_discovery_v4.pdf`
  - `fig7_cand_discovery_v4.png`
- `V4_REPORT.md` 缺失。

## Table 2

- Table 2 若列出 final CAND nominal compositions，应属于 Results 4.4 / CAND summary。
- Methods 3.3 不应把 Table 2 当作方法结果表。
- 若需要方法层支持，可只使用 audit/planning table，即 `CH03_3_CAND_ROLE_TABLE_DRAFT.md`。
- Table 2 正式稿建议为 LaTeX booktabs，不建议 PNG 表。

## Methods 3.3 Possible Figure/Table

- 可选：简洁 protocol flow schematic，展示 candidate-space construction -> model-output signals -> collaborative prioritization -> role assignment。
- 不建议：包含 final CAND ranks、score-space distribution、CAND composition heat strip 的方法图。

## Full Candidate Scores / Ranking

- `05_candidate_scores.csv` 和 `05_candidate_ranking.csv` 的完整内容应进入 SI 或 Results 4.4 支撑。
- Methods 3.3 主文只需说明 scoring components and prioritization protocol，不报告详细 ranking。

## Data Artifacts Supporting Methods 3.3

- `05_candidate_scores.csv`: score components and warnings。
- `05_candidate_ranking.csv`: full ranking traceability。
- `05_candidate_shortlist.csv`: shortlisted validation-priority candidates。
- `02_final_model_composition.csv`: source task models。
- `03_performance_synthesis.csv`: model output source/assessment pointer only。
- global claim-boundary register: no-optimum and no-validation wording。
