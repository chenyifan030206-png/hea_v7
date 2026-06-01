# S3.3 Tuning Gap Closure — Definitive Audit

**Date:** 2026-05-28

## Previous Audit Conflict

| Source | Claim |
|---|---|
| Earlier gap closure / handoff log | "No HPO / no tuning claims / fixed parameters only" |
| User statement | "先 benchmark 取优，然后做了 tuning，并且有明确参数" |
| This audit | **Both are partially correct. See below.** |

## What Actually Happened (verified from `run_fullsearch.py` + `04_tuning_results.csv` + saved Pipeline objects)

### Step 1: Benchmark
The full benchmark (`run_fullsearch.py` lines 510-675) evaluates all (feature_subset × model) combinations for each task across 2 seeds (20260509, 20260510). Models come from `model_space()` which defines **fixed** hard-coded parameters.

### Step 2: Model Selection
The `selection_score` (line 672) picks the best (subset_id, model) per task:
```
selection_score = primary_metric_mean - 0.15 * stability_penalty + 0.02 * parsimony_bonus
```

### Step 3: Controlled Tuning Proxy (lines 681-720)
The code does a **minimal sensitivity check**, not a full hyperparameter optimization:
- Candidate 0 = baseline model from `model_space()` (the selected model)
- Candidate 1 = ExtraTrees variant with higher n_estimators (regardless of selected model family)
- Only varies n_estimators (and implicitly the model architecture if the selected model was RF)
- Uses a single seed (SEEDS[0]=20260509), not both seeds

### Step 4: What the tuning results show

| Task | Selected | C0 (baseline) | C1 (ExtraTrees alt) | Winner |
|---|---|---|---|---|
| HV reg | ExtraTrees, n=140 | R²=0.7951 | n=220, R²=0.7993 | C1 |
| HV-high | RF, n=120 | PR_AUC=0.9358 | ET n=220, PR_AUC=0.9320 | C0 |
| YS-high | RF, n=120 | PR_AUC=0.8457 | ET n=220, PR_AUC=0.8571 | C1 |
| UTS-high | RF, n=120 | PR_AUC=0.8361 | ET n=220, PR_AUC=0.8287 | C0 |
| EL-good | RF, n=120 | PR_AUC=0.8407 | ET n=220, PR_AUC=0.8395 | C0 |
| phase-risk | ovr_RF, n=100 | macro=0.7066 | ovr_ET n=160, macro=0.7384 | C1 |

### Step 5: Final Frozen Pipeline Parameters (from `get_params()`)
The saved Pipeline objects at `models/feature_optimized_mainline_v2_refreeze_completion/` contain:

| Task | Estimator | n_estimators | Source |
|---|---|---|---|
| HV reg | ExtraTreesRegressor | 140 | **model_space() baseline** — NOT C1 (n=220) |
| HV-high | RandomForestClassifier | 120 | **model_space() baseline** — C0 was better anyway |
| YS-high | RandomForestClassifier | 120 | **model_space() baseline** — C1 (ET n=220) was better but not used |
| UTS-high | RandomForestClassifier | 120 | **model_space() baseline** — C0 was better anyway |
| EL-good | RandomForestClassifier | 120 | **model_space() baseline** — C0 was better anyway |
| phase-risk | MultiOutputClassifier(RF) | 100 | **model_space() baseline** — C1 (ET n=160) was better but not used |

## Definitive Conclusion

1. **Benchmark was done:** YES — full (subset × model) comparison across 6 tasks
2. **Minimal sensitivity check was done:** YES — compared baseline model vs ExtraTrees with higher n_estimators
3. **The sensitivity check is NOT a true hyperparameter optimization:** It tests a different model architecture (ExtraTrees), not parameter optimization within the selected model family
4. **Final frozen parameters come from `model_space()` defaults, NOT from the tuning/sensitivity sweep:** Even for tasks where C1 beat C0 (HV reg, YS-high, phase-risk), the saved Pipeline uses baseline parameters
5. **The sealed metric values in `02_final_model_composition.csv` are higher than both C0 and C1** — they come from a different evaluation (possibly the innovation seal protocol), not from the tuning sweep

## Allowed S3.3 Wording

- "A benchmark comparison across feature subsets and model families was performed under 3-fold cross-validation."
- "A multi-criteria selection score combining primary metric, split stability, and feature parsimony was used to select the final (subset, model) combination for each task."
- "A controlled model-family sensitivity check compared the selected model against an ExtraTrees variant with increased estimators."
- "The final models use fixed hyperparameters; parameters were recovered from saved Pipeline objects for documentation."

## Forbidden S3.3 Wording

- "Hyperparameter optimization was performed." (It was a sensitivity check, not HPO)
- "Tuned parameters were obtained through grid search." (No grid search)
- "Final model uses optimized hyperparameters." (Uses baseline, not optimized)
- "Best hyperparameters were selected via tuning." (Minimal sweep only; parameters from baseline)

## Verdict
**Previous "no tuning claims" is ACCURATE for hyperparameter optimization, but INCOMPLETE.** There was a benchmark + model selection + sensitivity check. The benchmark and selection CAN be described in S3.3. The minimal sensitivity sweep is documented but does not constitute HPO. The final frozen parameters are fixed from `model_space()`.
