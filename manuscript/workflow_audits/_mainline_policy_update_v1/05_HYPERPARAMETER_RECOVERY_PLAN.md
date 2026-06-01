# 05_HYPERPARAMETER_RECOVERY_PLAN.md — Safe Stepwise Plan

**Status: PLAN ONLY. Do not execute without explicit user approval.**

## Objective

Recover original model hyperparameters from frozen artifacts for SI documentation, without changing any results or triggering retraining.

## Phase 1 — Read-only inventory (AUDIT ONLY)

### Step 1.1: Training scripts
Search for and inspect (read-only):
- `scripts/feature_optimized_mainline_v2/run_fullsearch.py`
- `outputs/feature_optimized_mainline_final_innovation_seal/build_final_innovation_seal.py`
- Other Python scripts under `scripts/`

Extract: default estimator parameters, command-line argument defaults, model family selections.

### Step 1.2: Config files
Search for and inspect (read-only):
- `configs/tuning_spaces.yaml`
- `configs/candidate_space.yaml`
- `configs/candidate_scoring.yaml`
- Any YAML/JSON config under `configs/`

Extract: search spaces, parameter grids, model configurations.

### Step 1.3: Saved model files
Search for `.pkl`, `.joblib`, `.pth`, `.json` model artifacts under:
- `reports/feature_optimized_mainline_final_innovation_seal/`
- `reports/feature_optimized_mainline_v2/`
- `outputs/`

Extract metadata only: file names, sizes, timestamps. Do not load objects yet.

### Step 1.4: Logs and metadata
Search for and inspect:
- `reports/feature_optimized_mainline_v2/04_tuning_results.csv` (12 rows, exists)
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/05_FINAL_MODEL_HYPERPARAMETER_AUDIT.csv`
- `manuscript/workflow_audits/_ml_manuscript_data_package_v1/08_FINAL_MODEL_HYPERPARAMETER_AND_PERFORMANCE.csv`
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/03_FINAL_MODEL_FEATURE_TUNING_TRACE.csv`
- Any MLflow/Optuna logs

Extract: any hyperparameter values already recorded, tuning metric evidence.

### Step 1.5: Dev tuning logs
Inspect read-only:
- `reports/dev_tuning_best_configs.csv`
- `reports/refined_tuning_best_configs.csv`
- `reports/stabilized_refined_tuning_best_configs.csv`
- Other dev_tuning/refined_tuning files under `reports/`

These may contain parameter snapshots from development tuning rounds.

## Phase 2 — Safe extraction (WITH USER APPROVAL)

### Step 2.1: Load saved model objects
- Load `.pkl` / `.joblib` files using `joblib.load()` or `pickle.load()` with safe unpickling
- Call `.get_params()` on scikit-learn compatible estimators
- For XGBoost/LightGBM/CatBoost, extract config/params attributes
- **Do not call `.fit()`**
- **Do not call `.predict()` unless explicitly approved for sanity check**
- Save extracted parameters as CSV to audit folder only

### Step 2.2: Cross-reference extraction
- Compare extracted params against tuning_results.csv
- Compare against HPO best params (for reference only, not for claiming improvement)
- Flag discrepancies

## Phase 3 — Provenance table (AUDIT OUTPUT)

Create a table with columns:
```
task | model_artifact | estimator_class | recovered_params | source_file | recovery_method | confidence | mainline_status
```

Confidence levels:
- **HIGH:** params extracted from saved model object via get_params()
- **MEDIUM:** params found in tuning log/config/script
- **LOW:** params inferred from defaults or partial records
- **UNAVAILABLE:** params not recoverable from any source

Mainline status:
- **FROZEN_MAINLINE:** params from the frozen mainline artifact
- **DERIVED_AUDIT:** params from derived audit (HPO, dev tuning)
- **UNKNOWN:** provenance unclear

## Phase 4 — If not recoverable

If parameters cannot be recovered from any source:
1. Mark as UNAVAILABLE in provenance table
2. Do not infer or fabricate
3. Do not automatically rerun training
4. Propose an isolated audit-only rerun plan for user approval:
   - Use the same frozen feature sets, data splits, and model families
   - Output to `manuscript/workflow_audits/_ml_hyperparameter_provenance_recovery_v1/`
   - Label all outputs: `derived_recovery_only_not_mainline`

## Forbidden throughout all phases

- No training run without explicit user approval
- No HPO rerun
- No writing to protected output folders
- No saving new models into mainline artifact directories
- No candidate-screening rerun
- No ranking overwrite
- No use of recovered/derived parameters to change manuscript results
