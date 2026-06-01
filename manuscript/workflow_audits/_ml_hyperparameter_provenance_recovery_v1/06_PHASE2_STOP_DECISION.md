# 06_PHASE2_STOP_DECISION.md — Phase 2 STOP

## Decision: STOP at Phase 2

**Reason:** Phase 2 recovered sufficient HIGH-confidence frozen-mainline hyperparameter provenance for all 6 manuscript-facing tasks.

## Recovery summary

| Task | Estimator | Confidence | Mainline status |
|---|---|---|---|
| performance_hv_regression | ExtraTreesRegressor | HIGH | FROZEN_MAINLINE |
| performance_hv_high_cls | RandomForestClassifier | HIGH | FROZEN_MAINLINE |
| performance_ys_high_cls | RandomForestClassifier | HIGH | FROZEN_MAINLINE |
| performance_uts_high_cls | RandomForestClassifier | HIGH | FROZEN_MAINLINE |
| performance_elong_good_cls | RandomForestClassifier | HIGH | FROZEN_MAINLINE |
| phase_risk_internal | MultiOutputClassifier(RandomForestClassifier) | HIGH | FROZEN_MAINLINE |

## Confidence justification

**HIGH** — parameters extracted directly from saved model Pipeline objects via `get_params(deep=True)`. No fitting performed. All 6 models loaded successfully. Parameters match the model selections documented in `02_final_model_composition.csv` (final_decision=use in final innovation seal).

## What this means

- All key hyperparameters (estimator family, n_estimators, class_weight, min_samples_leaf, etc.) are now documented at HIGH confidence.
- The prior audit gap (`hyperparameters=[missing]` across all gap-closure files) is now resolved.
- SI robustness documentation can now cite these recovered parameters with the source path `models/feature_optimized_mainline_v2_refreeze_completion/{task}__v2_refreeze_candidate.joblib`.

## Phase 3 and 4

- Phase 3: Final provenance table generated (`07_FINAL_PROVENANCE_TABLE.csv`)
- Phase 4: NOT NEEDED — nothing remains unrecovered
