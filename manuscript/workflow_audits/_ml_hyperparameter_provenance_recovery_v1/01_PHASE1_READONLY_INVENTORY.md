# 01_PHASE1_READONLY_INVENTORY.md — Phase 1 Source Inventory

## Training scripts found

| File | Description |
|---|---|
| `scripts/feature_optimized_mainline_v2/run_fullsearch.py` | Full v2 replacement-candidate branch script. 1045 lines. Contains `model_space()` function with explicit estimator parameters. |
| `outputs/feature_optimized_mainline_final_innovation_seal/build_final_innovation_seal.py` | Final innovation seal build script (exists, not fully inspected) |

## Config files found (20)

| File | Relevant? |
|---|---|
| `configs/tuning_spaces.yaml` | Yes — search space definitions |
| `configs/model_zoo.yaml` | Yes — model family registry |
| `configs/candidate_space.yaml` | Yes |
| `configs/candidate_scoring.yaml` | Yes |
| Others (16) | Various (feature sets, splits, benchmarks, guardrails, etc.) |

## Model files found

| Directory | Files | Status |
|---|---|---|
| `models/feature_optimized_mainline_v2_refreeze_completion/` | 6 `.joblib` | **Active — loaded in Phase 2** |
| `models/featureopt_v1/` | README only | Empty |
| `models/feature_optimized_mainline_v2/` | README only | Empty |
| `models/feature_optimized_mainline_final_innovation_seal/` | README only | Empty |
| `outputs/deployment/models/` | 3 `.joblib` | Different model families (XGBoost) — deployment, not mainline |

## Logs and metadata found

| File | Content |
|---|---|
| `reports/feature_optimized_mainline_v2/04_tuning_results.csv` | 12 rows, controlled tuning sweep (n_estimators variation only) |
| `reports/feature_optimized_mainline_v2/05_selected_models.csv` | 6 selected model configurations with benchmark metrics |
| `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv` | Final model composition with sealed_metric values |
| `manuscript/workflow_audits/_ml_gap_closure_execution_v1/05_FINAL_MODEL_HYPERPARAMETER_AUDIT.csv` | All entries: hyperparameter_value=[missing] |
| `manuscript/workflow_audits/_ml_manuscript_data_package_v1/08_FINAL_MODEL_HYPERPARAMETER_AND_PERFORMANCE.csv` | All entries: hyperparameter_value=[missing] |
| `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/03_FINAL_MODEL_FEATURE_TUNING_TRACE.csv` | All entries: final_params_found=False |

## Dev tuning logs found

Many files under `reports/dev_tuning_*`, `reports/refined_tuning_*`, `reports/stabilized_refined_tuning_*`. Not inspected — DERIVED_AUDIT only.

## Phase 1 recovery status

Script-level parameters recovered at MEDIUM confidence (from `run_fullsearch.py` `model_space()` defaults). BUT existing audit files consistently show hyperparameters were `[missing]`. Script defaults may differ from actual frozen models.

→ **Phase 1 insufficient. Proceed to Phase 2.**
