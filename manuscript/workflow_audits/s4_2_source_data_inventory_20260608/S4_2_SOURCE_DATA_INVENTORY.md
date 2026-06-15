# S4.2 Source-Data Inventory

**Date:** 2026-06-08
**Section:** Feature-optimized surrogate performance and benchmark validation

## Data sources

| Source | Path | Status |
|---|---|---|
| Feature opt before/after (FS0 vs optimized) | `03_full_benchmark_results.csv` (seed1) | COMPLETE |
| Tuning results | `04_tuning_results.csv` | COMPLETE |
| Final selected models | `05_selected_models.csv` | COMPLETE |
| Sealed metrics | `02_final_model_composition.csv` | COMPLETE |
| OOF diagnostics (per-task) | `S4_1_HV_REGRESSION_OOF_PREDICTIONS.csv` etc. | COMPLETE |
| Phase-risk label-wise | `S4_1_PHASE_RISK_LABELWISE_METRICS.csv` | COMPLETE |

---

## P2: Feature optimization before/after

### Table: Full descriptor set (FS0, ~180 features) vs optimized subset

| Task | Model | FS0 features | FS0 metric | Opt features | Opt metric | Delta |
|---|---|---|---|---|---|---|
| HV regression | ET | 180 | R²=0.7872 | 50 | R²=0.7955* | +0.0083 |
| HV-high | RF | 180 | PR-AUC=0.9311 | 120 | PR-AUC=0.9381* | +0.0070 |
| YS-high | RF | 180 | PR-AUC=0.8327 | 135 | PR-AUC=0.8589* | +0.0262 |
| UTS-high | RF | 180 | PR-AUC=0.8267 | 137 | PR-AUC=0.8427* | +0.0160 |
| EL-good | RF | 180 | PR-AUC=0.8342 | 62 | PR-AUC=0.8447* | +0.0105 |
| phase-risk | ovr-RF | 179 | macro PR-AUC=0.7044 | 148 | macro PR-AUC=0.7074* | +0.0030 |

\* Optimized metric = per-seed mean from selected_models.csv (v2_metric equivalent).

### Plot recommendation
Slope chart / dumbbell plot: each task has two points (FS0 → optimized), colored by task. Show feature count reduction on secondary axis or annotation.

### Data completeness: COMPLETE

---

## P3: Benchmark comparison (1–2 sentence compression)

Not expanded into a standalone paragraph. One sentence stating:
"Feature optimization was conducted within the benchmark-selected model family for each task, after which the selected model-feature configurations entered controlled tuning and OOF diagnostic evaluation."

---

## P4: Tuning before/after (NOT HPO)

### Table: Baseline vs tuning candidate, same model family + optimized feature subset

| Task | Model | Features | Baseline metric | Tuned metric | Delta |
|---|---|---|---|---|---|
| HV regression | ET (n=140) | 50 | R²=0.7951 | R²=0.7993 | +0.0042 |
| HV-high | RF (n=120, bal.) | 120 | PR-AUC=0.9358 | PR-AUC=0.9320 | -0.0038 |
| YS-high | RF (n=120, bal.) | 135 | PR-AUC=0.8457 | PR-AUC=0.8571 | +0.0114 |
| UTS-high | RF (n=120, bal.) | 137 | PR-AUC=0.8361 | PR-AUC=0.8287 | -0.0074 |
| EL-good | RF (n=120, bal.) | 62 | PR-AUC=0.8407 | PR-AUC=0.8395 | -0.0012 |
| phase-risk | ovr-RF (n=100, bal.) | 148 | macro PR-AUC=0.7066 | macro PR-AUC=0.7384 | +0.0318 |

Source: `04_tuning_results.csv`, tuning_candidate 0 (baseline) vs 1 (tuned), seed1 values.

### Key observations
- HV regression and YS-high show small positive gains from tuning.
- HV-high, UTS-high, EL-good show flat or slightly negative delta → tuning did NOT improve these tasks meaningfully.
- phase-risk shows largest gain (+0.032 macro PR-AUC) from tuning.
- This is a sensitivity check, not HPO. The frozen models use the baseline (tuning_candidate=0) configuration.

### Data completeness: COMPLETE

---

## Fig. 5: Task-wise OOF diagnostics (P5–P8)

### Fig. 5a: HV regression
- Parity plot: Experimental HV vs Predicted HV (OOF)
- Marginal distributions: top histogram + KDE, right histogram + KDE
- Residual plot: Experimental HV vs Residual
- Metrics: R²=0.811, MAE=59.5, RMSE=92.4, ρ=0.907
- Source: `S4_1_HV_REGRESSION_OOF_PREDICTIONS.csv` (per-sample OOF, seed-averaged)

### Fig. 5b: YS-high + UTS-high classification diagnostics
- Combined or side-by-side panel
- Metrics per task: PR-AUC, ROC-AUC, F1, P, R
- YS-high: PR-AUC=0.866, ROC-AUC=0.935, F1=0.792
- UTS-high: PR-AUC=0.860, ROC-AUC=0.923, F1=0.805
- Source: `S4_1_BINARY_OOF_PREDICTIONS.csv`

### Fig. 5c: EL-good classification diagnostics
- PR-AUC=0.852, ROC-AUC=0.865, F1=0.788, Brier=0.149
- Note: 26% negative→positive misclassification at threshold=0.5
- Source: `S4_1_BINARY_OOF_PREDICTIONS.csv`

### Fig. 5d: phase-risk multilabel diagnostics
- Label-wise PR-AUC bar chart (SS=0.977, FCC=0.969, BCC=0.963, IM=0.818, L12=0.720, B2=0.666, Laves=0.578, unknown=0.406, Sigma=0.269)
- Label prevalence lollipop
- Micro-average: PR-AUC=0.932, ROC-AUC=0.975
- Source: `S4_1_PHASE_RISK_OOF_PREDICTIONS.csv`, `S4_1_PHASE_RISK_LABELWISE_METRICS.csv`

### Data completeness for Fig. 5: COMPLETE (all OOF predictions available)

---

## Missing / Incomplete

All source data for P2, P4, and Fig. 5 exists. No retraining needed.

## Body-writing readiness

- P1: READY (requires only prose, no new data)
- P2: READY (feature opt before/after table above)
- P3: READY (1–2 sentence compression, no new data)
- P4: READY (tuning table above)
- P5–P8: READY (OOF diagnostics per task, all data available)
