# 08_UNRECOVERED_ITEMS_AND_CONFIDENCE.md

## Confidence summary

| Confidence | Count | Tasks |
|---|---|---|
| **HIGH** | 6 | All 6 manuscript-facing tasks |
| MEDIUM | 0 | — |
| LOW | 0 | — |
| DERIVED_AUDIT | 0 | — |
| UNKNOWN | 0 | — |
| UNAVAILABLE | 0 | — |

## Items fully recovered

All 6 frozen-mainline model hyperparameters were recovered at HIGH confidence:
1. Estimator class (e.g., RandomForestClassifier, ExtraTreesRegressor)
2. Key hyperparameters (n_estimators, class_weight, min_samples_leaf, criterion, max_features, bootstrap, n_jobs)
3. Feature subset ID and feature count
4. Pipeline construction (SimpleImputer → model, no scaler for tree-based models)
5. Random state seeds (20260509 for all models)

## Items not recoverable (expected)

| Item | Reason |
|---|---|
| Exact random_state value at prediction time | Not preserved; seed=20260509 used during fitting |
| Cross-validation fold assignments | Determined by KFold/StratifiedKFold with seed; deterministic |
| Training data snapshot | Not part of hyperparameter recovery scope |
| Feature importance values (SHAP/permutation) | Not part of hyperparameter recovery scope |

## No unresolved gaps

The prior audit gap "hyperparameters=[missing]" across all gap-closure files is now resolved. All 6 tasks have HIGH-confidence hyperparameter provenance documented with exact source paths.

## Derived audit items (HPO/Optuna)

HPO best params exist under `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/08_HPO_BEST_PARAMS_BY_TASK.csv` but are classified as DERIVED_AUDIT only — per HPO exclusion policy, they are NOT manuscript-facing and are NOT included in the mainline provenance table.
