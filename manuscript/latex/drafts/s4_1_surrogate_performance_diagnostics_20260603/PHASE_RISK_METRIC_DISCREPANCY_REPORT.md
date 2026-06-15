# Phase-Risk Metric Discrepancy Report

**Date:** 2026-06-04

## 1. Source of sealed macro PR-AUC = 0.8585

- **File:** `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv`
- **Column:** `sealed_metric`
- **Row:** `phase_risk_internal`
- **Value:** 0.8584682600970188

This is the "innovation seal" value from the final model selection. It represents the original macro PR-AUC computed during the initial model composition workflow, BEFORE the v2 benchmark protocol was applied.

## 2. Source of per-seed benchmark mean = 0.7074

- **File:** `reports/feature_optimized_mainline_v2/03_full_benchmark_results.csv`
- **Column:** `macro_PR_AUC`
- **Rows:** phase_risk_internal, FS1_correlation_pruned_t0p975, ovr_random_forest, seeds 20260509/20260510
- **Values:** 0.706600 (seed1), 0.708274 (seed2), mean = 0.707437
- **Also matches:** `02_final_model_composition.csv` column `v2_metric` = 0.7074373275811863

## 3. Are they different aggregations?

YES. The evidence strongly suggests different aggregations:

1. The `sealed_metric` (0.8585) was computed before or during the "innovation seal" workflow. It may use a different CV aggregation, different seed, or different feature subset.

2. The `v2_metric` (0.7074) in the same CSV exactly matches the per-seed benchmark mean. This CONFIRMS that the v2 benchmark protocol produces a lower macro PR-AUC than the original sealed computation.

3. The notes column in `02_final_model_composition.csv` states: "phase-risk metric degraded vs sealed; use conservative warning labels." This acknowledges the degradation and confirms the sealed value is from an earlier computation.

4. The selection score for phase-risk = 0.7074 is CONSISTENT with the per-seed benchmark macro PR-AUC, confirming that the benchmark protocol is the more recent and reproducible computation.

The discrepancy is NOT due to floating-point precision. It is a genuine protocol difference.

## 4. Which value to use in phase-risk figures?

**Decision: USE per-seed benchmark mean (0.7074) for macro PR-AUC in the figure.**

Rationale:
- The per-seed benchmark is the reproducible OOF computation under the same CV protocol.
- OOF predictions will be recomputed from this same protocol.
- The sealed value (0.8585) cannot be reproduced from the same frozen pipeline + same CV protocol.
- micro PR-AUC (0.925) and macro ROC-AUC (0.930) from the benchmark are internally consistent.

However, **do NOT put macro PR-AUC in the figure title or as the primary display metric.** Instead:
- Use **label-wise PR-AUC bars** as the main diagnostic.
- Show **micro PR-AUC (0.925)** as the summary metric (consistent source, internally valid).
- Note the sealed value (0.8585) in a figure footnote or SI note if needed.

## 5. Conclusion

The sealed macro PR-AUC of 0.8585 is a legacy value from the innovation-seal workflow. The reproducible OOF benchmark gives macro PR-AUC ≈ 0.707. The phase-risk figure should use label-wise PR-AUC and micro PR-AUC from the benchmark, not the sealed macro value.
