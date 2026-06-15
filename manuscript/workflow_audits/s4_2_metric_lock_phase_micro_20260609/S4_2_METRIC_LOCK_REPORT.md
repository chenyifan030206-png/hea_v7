# S4.2 Metric Lock Report + Phase-Risk Macro/Micro Audit

**Date:** 2026-06-09

## 1. Sealed vs Benchmark Discrepancy

| Metric | Source | Value | Status |
|---|---|---|---|
| HV-reg R² (sealed) | 02_final_model_composition.csv sealed_metric | 0.8180 | DO_NOT_USE — different aggregation |
| HV-reg R² (v2 per-seed mean) | 02_final_model_composition.csv v2_metric = 05_selected_models.csv R2_mean | 0.7955 | LOCKED |
| HV-high PR-AUC (sealed) | 02_final_model_composition.csv sealed_metric | 0.9495 | DO_NOT_USE |
| HV-high PR-AUC (v2 per-seed mean) | 05_selected_models.csv PR_AUC_mean | 0.9381 | LOCKED |
| YS-high PR-AUC (sealed) | 02_final_model_composition.csv sealed_metric | 0.8954 | DO_NOT_USE |
| YS-high PR-AUC (v2) | 05_selected_models.csv PR_AUC_mean | 0.8589 | LOCKED |
| UTS-high PR-AUC (sealed) | 02_final_model_composition.csv sealed_metric | 0.8698 | DO_NOT_USE |
| UTS-high PR-AUC (v2) | 05_selected_models.csv PR_AUC_mean | 0.8427 | LOCKED |
| EL-good PR-AUC (sealed) | 02_final_model_composition.csv sealed_metric | 0.8707 | DO_NOT_USE |
| EL-good PR-AUC (v2) | 05_selected_models.csv PR_AUC_mean | 0.8447 | LOCKED |
| **phase-risk macro PR-AUC (sealed)** | 02_final_model_composition.csv sealed_metric | **0.8585** | **DO_NOT_USE** |
| **phase-risk macro PR-AUC (v2)** | 05_selected_models.csv macro_PR_AUC_mean | **0.7074** | **LOCKED for feature-opt/tuning** |

**Recommendation:** Use v2 per-seed mean values as the official manuscript-facing metric layer. Sealed metrics are legacy pre-refreeze values.

## 2. Phase-risk macro/micro boundary

### Feature optimization before/after
- Primary metric: **macro PR-AUC** (benchmark selection metric)
- FS0 macro PR-AUC = 0.7044 (seed1, single-seed)
- Optimized macro PR-AUC = 0.7066 (seed1, single-seed)
- Per-seed mean: FS0=0.7044, optimized=0.7074

### Tuning sensitivity
- Baseline macro PR-AUC = 0.7066 (single seed)
- Tuned macro PR-AUC = 0.7384 (single seed)
- Per-seed delta: +0.0318

### OOF diagnostics
- **micro PR-AUC = 0.9316** (seed-averaged from per-sample OOF predictions)
- micro ROC-AUC = 0.9752
- Label-wise PR-AUC available

### Same-source micro PR-AUC audit
- **FS0→optimized micro PR-AUC: NOT COMPUTABLE**
  - Per-sample OOF predictions only exist for the optimized model (148 features)
  - FS0 benchmark only has seed-level aggregate metrics, not per-sample predictions
  - Cannot compute micro PR-AUC for FS0 without re-running benchmark → would violate protection boundary
- **Baseline→tuning micro PR-AUC: NOT COMPUTABLE**
  - Same reason — per-sample predictions not available for tuning_candidate=1
- **Final OOF micro PR-AUC: COMPUTABLE** — 0.9316 from S4_1_PHASE_RISK_OOF_PREDICTIONS.csv

**Decision:** Fig.5a must use **macro PR-AUC** for phase-risk feature-optimization gain (consistent with benchmark primary metric). Micro PR-AUC=0.932 is reserved for OOF diagnostic reporting only.

## 3. Metric layer decision

| Layer | Official metric set | Phase-risk metric |
|---|---|---|
| Feature optimization | v2 per-seed mean (05_selected_models.csv) | macro PR-AUC |
| Tuning sensitivity | Single-seed from 04_tuning_results.csv | macro PR-AUC |
| OOF diagnostics | Seed-averaged per-sample predictions | micro PR-AUC + label-wise |
| Fig.5a gain bar | v2 per-seed mean | macro PR-AUC |
