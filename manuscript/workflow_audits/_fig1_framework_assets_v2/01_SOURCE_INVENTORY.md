# 01_SOURCE_INVENTORY.md — Real Data Sources

| Asset | Source file | Columns used | Rows |
|---|---|---|---|
| Feature subsets | `02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv` | task, n_features | 6 |
| Pareto scatter | `08_PARETO_FRONT_ASSIGNMENT.csv` | Fe,Co,Ni,Cr,Al,Ti,O1,O4,pareto_front_rank | 75,885 (25k sampled) |
| VC matrix | VC table from handoff log | Fe,Co,Ni,Cr,Al,Ti at.% | 7 |
| Profile consensus | `09_REFERENCE_PROFILE_SCALARIZATION.csv` | candidate_id_or_row, profile_name, profile_score | 379,425 (35 VC-matched) |
| Dataset coverage | `02_TASK_STATISTICS_FINAL_TABLE.csv` | task, total_n, positive_n | 5 |
| Model workbench | `final_hyperparameter_provenance_table.csv` | task, estimator_class | 6 |

## Profile consensus profiles identified (5)

`balanced_strong_tough`, `high_strength`, `ductility_safe`, `phase_safe`, `exploration_boundary`
