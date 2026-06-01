# 10_PROTECTION_CHECK.md — Protected Artifact Confirmation

## Protected artifacts — NOT modified

| Category | Status |
|---|---|
| LaTeX sections | NOT TOUCHED |
| `references.bib` | NOT TOUCHED |
| `.bbl` | NOT TOUCHED |
| datasets | NOT TOUCHED |
| model files | **READ ONLY** — loaded via joblib.load(), no .fit(), no .dump() |
| candidate artifacts | NOT TOUCHED |
| SHAP artifacts | NOT TOUCHED |
| figures | NOT TOUCHED |
| experimental files | NOT TOUCHED |
| rankings | NOT TOUCHED |
| frozen artifacts | NOT TOUCHED |
| old ML outputs | NOT TOUCHED |
| previous screening outputs | NOT TOUCHED |

## Actions confirmed NOT performed

| Action | Status |
|---|---|
| Training run | NOT PERFORMED |
| HPO rerun | NOT PERFORMED |
| Optuna rerun | NOT PERFORMED |
| Candidate screening rerun | NOT PERFORMED |
| Ranking overwrite | NOT PERFORMED |
| `.fit()` | NOT PERFORMED |
| `.predict()` | NOT PERFORMED |
| Model saving (`.dump()`, `.save()`) | NOT PERFORMED |
| Writing to protected artifact directories | NOT PERFORMED |

## Actions performed (all allowed)

| Action | Details |
|---|---|
| `joblib.load()` | 6 model files loaded (read-only deserialization) |
| `.get_params(deep=True)` | Parameter extraction from Pipeline objects |
| CSV/JSON output | Written only to `manuscript/workflow_audits/_ml_hyperparameter_provenance_recovery_v1/` and `reports/derived_ml_hyperparameter_provenance_recovery_v1/` |
| Script | `phase2_extract_params.py` written to audit directory |
