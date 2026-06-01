# 04_PHASE2_SAFE_MODEL_EXTRACTION_LOG.md — Phase 2 Extraction

## Method

1. Loaded 6 `.joblib` files from `models/feature_optimized_mainline_v2_refreeze_completion/` using `joblib.load()`
2. Each file contains a `dict` with keys: `task`, `kind`, `subset_id`, `model`, `features`, `pipeline`, `ood`, `labels`
3. Extracted `pipeline` (scikit-learn `Pipeline` object) from each dict
4. Called `pipeline.get_params(deep=True)` to extract all hyperparameters
5. Recorded only — no `.fit()`, no `.predict()`, no modifications

## Actions NOT performed

- No `.fit()`
- No `.predict()`
- No model saving
- No writing to model directories
- No training
- No HPO
- No candidate screening

## Models loaded

| # | File | Task | Pipeline | Model family |
|---|---|---|---|---|
| 1 | `performance_elong_good_cls__v2_refreeze_candidate.joblib` | performance_elong_good_cls | Pipeline | RandomForestClassifier |
| 2 | `performance_hv_high_cls__v2_refreeze_candidate.joblib` | performance_hv_high_cls | Pipeline | RandomForestClassifier |
| 3 | `performance_hv_regression__v2_refreeze_candidate.joblib` | performance_hv_regression | Pipeline | ExtraTreesRegressor |
| 4 | `performance_uts_high_cls__v2_refreeze_candidate.joblib` | performance_uts_high_cls | Pipeline | RandomForestClassifier |
| 5 | `performance_ys_high_cls__v2_refreeze_candidate.joblib` | performance_ys_high_cls | Pipeline | RandomForestClassifier |
| 6 | `phase_risk_internal__v2_refreeze_candidate.joblib` | phase_risk_internal | Pipeline | MultiOutputClassifier(RandomForestClassifier) |

## Safety

All models loaded successfully without errors. The `joblib.load` function uses standard pickle deserialization — these are local project files, not untrusted external sources.

## Output

- `reports/derived_ml_hyperparameter_provenance_recovery_v1/phase2_get_params_extraction.csv`
- `reports/derived_ml_hyperparameter_provenance_recovery_v1/{task}__params.json` (6 files)
