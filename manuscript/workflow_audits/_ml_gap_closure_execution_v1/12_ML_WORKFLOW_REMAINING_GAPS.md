# ML workflow remaining gaps

| section | missing item | severity | blocks writing | suggested fix | owner |
|---|---|---|---|---|---|
| Methods 3.1 | label thresholds and positive ratio provenance need direct citation to QA table | medium | no | link classification_threshold_qa and task stats table | Codex/main planner |
| Methods 3.2 | final hyperparameters missing explicit artifact | medium | yes for detailed SI hyperparameter table | locate model cards or training configs; otherwise state unavailable | Codex |
| Methods 3.3 | candidate-space original constraints and score formula/weights partial | medium | yes for formula-level writing | use configs/candidate_scoring.yaml and candidate_space if approved in later extraction, or write column-level protocol only | main planner/Codex |
| Results 4.1 | task sample sizes now computed but release QA prose must avoid overclaim | low | no | use 02_TASK_STATISTICS_FINAL_TABLE.csv | main planner |
| Results 4.2 | high-error definition is derived q90 unless source defines another threshold | low | no | use derived label explicitly | main planner |
| Results 4.3 | SHAP alignment ready but interpretation must remain model-behavior | low | no | use PHYSICS_SANITY_AUDIT boundary | main planner |
| Results 4.4 | CAND-center not in shortlist artifact | medium | no | treat as center reference unless another artifact confirms | main planner |
| SI | hyperparameter table incomplete | medium | yes for complete SI | find explicit hyperparameter artifact or mark unavailable | Codex |
