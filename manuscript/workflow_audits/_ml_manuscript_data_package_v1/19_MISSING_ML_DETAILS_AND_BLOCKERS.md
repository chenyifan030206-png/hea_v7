# Missing ML details and blockers

| missing fact | why needed | affected manuscript section | severity | blocks Methods? | blocks Results 4.2? | blocks Results 4.3? | blocks Results 4.4? | suggested source to inspect next | owner |
|---|---|---|---|---|---|---|---|---|---|
| final model hyperparameters | 写作/充分性检查需要 | Methods 3.2 / Results 4.2 | medium | yes | yes | no | no | search *hyperparameter*/*params* or model cards | Codex extraction / main planner |
| task sample sizes / positive ratios by label | 写作/充分性检查需要 | Methods 3.1 / Results 4.1 | medium | yes | no | no | no | label summary / release statistics | Codex extraction |
| feature optimization complete before-after benchmark detail | 写作/充分性检查需要 | Methods 3.2 / Results 4.2 | medium | no | yes | no | no | 03_full_benchmark_results / selected feature manifests | Codex extraction |
| candidate-space construction constraints and score formula | 写作/充分性检查需要 | Methods 3.3 / Results 4.4 | medium | yes | no | no | yes | candidate construction scripts or reports | Codex extraction / main planner |
| OOF error quantile / high-error definition | 写作/充分性检查需要 | Results 4.2 / Fig. 5 | low | no | yes | no | no | OOF post-processing report | Codex extraction |
