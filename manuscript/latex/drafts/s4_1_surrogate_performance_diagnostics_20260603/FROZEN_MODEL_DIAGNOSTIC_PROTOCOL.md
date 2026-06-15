# Frozen Model Diagnostic Protocol

**Date:** 2026-06-04
**Task:** S4.1 diagnostic evaluation and Fig.4 generation

## Protocol

1. All metrics extracted from `03_full_benchmark_results.csv` (pre-computed 2-seed 3-fold OOF CV).
2. Frozen model pipelines NOT loaded, NOT refit, NOT modified.
3. Per-sample OOF predictions NOT available — aggregate per-seed metrics used.
4. Sealed metrics from `02_final_model_composition.csv` retained as primary reference.
5. Diagnostic metrics are the mean across seeds from benchmark rows.

## Frozen model configurations (verified)

| Task | Model | Feature Subset | N Features |
|---|---|---|---|
| HV regression | ExtraTreesRegressor (n=140) | FS5_shap_permutation_consensus_top50 | 50 |
| HV-high | RandomForestClassifier (n=120, balanced) | FS5_shap_permutation_consensus_top120 | 120 |
| YS-high | RandomForestClassifier (n=120, balanced) | FS1_correlation_pruned_t0p95 | 135 |
| UTS-high | RandomForestClassifier (n=120, balanced) | FS1_correlation_pruned_t0p95 | 137 |
| EL-good | RandomForestClassifier (n=120, balanced) | FS4_ga_multiobjective_pilot | 62 |
| phase-risk | MultiOutputClassifier(RF n=100, balanced) | FS1_correlation_pruned_t0p975 | 148 |

## Sealed vs diagnostic metric handling

- Sealed metrics are the official manuscript-facing values.
- Diagnostic metrics are mean of per-seed benchmark values.
- If they differ, both are recorded with explanation.
- phase-risk has a known discrepancy: sealed macro PR-AUC=0.8585 vs per-seed ~0.707. The sealed value is from the `02_final_model_composition.csv` (v2_metric column uses a different aggregation). The benchmark per-seed values are CONSISTENT with the benchmark protocol and should be reported as diagnostic.

## Data sources

- `reports/feature_optimized_mainline_v2/03_full_benchmark_results.csv`
- `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv`
- `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv`
