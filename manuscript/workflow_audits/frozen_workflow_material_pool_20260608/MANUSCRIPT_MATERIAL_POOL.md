# Manuscript Material Pool for HEA_v7

**Date:** 2026-06-08  
**Rule:** All subsequent manuscript prose, captions, tables, and reviewer responses should use this pool as the primary source. If new results emerge, update this pool and `PROJECT_HANDOFF_LOG.md` before writing.

---

## 1. Frozen Project Facts

- **Alloy system:** Fe–Co–Ni–Cr–Al–Ti (six-element nominal composition space)
- **Candidate space:** 75,885 virtual compositions, 1 at.% step, element/ratio constraints
- **Validation route:** Laser-cladding on 316L substrate
- **Substrate:** 316L stainless steel (validation substrate, not the innovation object)
- **Narrative assumption:** Coherent nanoprecipitation-mediated strengthening (requires TEM evidence)
- **Fallback:** Composition transfer, phase constitution, role-dependent mechanical response

---

## 2. Data-Source Inventory

| Chain | Source | Status |
|---|---|---|
| Release data | `data/releases/performance_*.csv`, `phase_risk_internal.csv` | FROZEN |
| Descriptors | `data/features/*/X_all_active.parquet` | FROZEN |
| Feature selection | `scripts/feature_optimized_mainline_v2/run_fullsearch.py` | FROZEN |
| Benchmark results | `reports/feature_optimized_mainline_v2/03_full_benchmark_results.csv` | FROZEN |
| Tuning sensitivity | `reports/feature_optimized_mainline_v2/04_tuning_results.csv` | FROZEN |
| Final models | `models/feature_optimized_mainline_v2_refreeze_completion/*.joblib` | FROZEN |
| OOF predictions | `S4_1_*_OOF_PREDICTIONS.csv` | FROZEN |
| Candidate scores | `reports/feature_optimized_mainline_v2_refreeze_completion/` | FROZEN |
| VC compositions | `final_manuscript_framework_vc_mainline.md` | FROZEN |

---

## 3. Task-Role Canonical Facts

| Task | Samples | Type | Threshold | Pos/Neg | Features | Evidence |
|---|---|---|---|---|---|---|
| HV regression | 530 | regression | — | — | 50 (FS5 top-50) | T1 hardness-benefit |
| HV-high | 530 | binary | 586 HV | 159/371 | 120 (FS5 top-120) | T1 hardness-benefit |
| YS-high | 1067 | binary | 1170 MPa | 322/745 | 135 (FS1 τ=0.95) | T2 strength-threshold |
| UTS-high | 538 | binary | 1344 MPa | 162/376 | 137 (FS1 τ=0.95) | T2 strength-threshold |
| EL-good | 617 | binary | 27.5% | 309/308 | 62 (FS4 GA pilot) | T3 ductility-safety |
| phase-risk | 4957 | multilabel | — | — | 148 (FS1 τ=0.975) | T4 phase-compatibility |

---

## 4. Descriptor and Feature Subset Facts

### Descriptor groups
- Composition elements: Fe, Co, Ni, Cr, Al, Ti (at.%)
- Derived ratios: Al+Ti, Al/Ti, Ni/(Al+Ti) — diagnostic-only, not model inputs
- Physical: VEC, delta (size mismatch), electronegativity, modulus, radius descriptors
- Thermodynamic: Hmix, Smix, Omega

### Feature optimization methods
- O1: Task-level feature table construction
- O2: Spearman pruning τ=0.95
- O3: Spearman pruning τ=0.975
- O4: ExtraTrees importance-ranked
- O5: GA-style multi-objective pilot

### Final feature counts
HV regression=50, HV-high=120, YS-high=135, UTS-high=137, EL-good=62, phase-risk=148

---

## 5. Surrogate Performance Facts

### 5.1 Feature optimization before/after

| Task | FS0 metric | Optimized | Δ | Features |
|---|---|---|---|---|
| HV regression | R²=0.7872 | R²=0.7955 | +0.008 | 180→50 |
| HV-high | PR-AUC=0.9311 | PR-AUC=0.9381 | +0.007 | 180→120 |
| YS-high | PR-AUC=0.8327 | PR-AUC=0.8589 | +0.026 | 180→135 |
| UTS-high | PR-AUC=0.8267 | PR-AUC=0.8427 | +0.016 | 180→137 |
| EL-good | PR-AUC=0.8342 | PR-AUC=0.8447 | +0.011 | 180→62 |
| phase-risk | mPR=0.7044 | mPR=0.7074 | +0.003 | 179→148 |

Source: `03_full_benchmark_results.csv` seed1, FS0_active_current vs optimized subset.

### 5.2 Tuning sensitivity (NOT HPO)

| Task | Baseline | Tuned | Δtune |
|---|---|---|---|
| HV regression | R²=0.7951 | R²=0.7993 | +0.0042 |
| HV-high | PR-AUC=0.9358 | PR-AUC=0.9320 | −0.0038 |
| YS-high | PR-AUC=0.8457 | PR-AUC=0.8571 | +0.0114 |
| UTS-high | PR-AUC=0.8361 | PR-AUC=0.8287 | −0.0074 |
| EL-good | PR-AUC=0.8407 | PR-AUC=0.8395 | −0.0012 |
| phase-risk | mPR=0.7066 | mPR=0.7384 | +0.0318 |

Source: `04_tuning_results.csv`. Frozen models use baseline (tuning_candidate=0).

### 5.3 OOF diagnostics (per-sample, seed-averaged)

**HV regression:** R²=0.811, MAE=59.5 HV, RMSE=92.4 HV, Spearman ρ=0.907

**Binary classifiers:**
| Task | PR-AUC | ROC-AUC | F1 | Precision | Recall |
|---|---|---|---|---|---|
| HV-high | 0.943 | 0.967 | 0.858 | 0.903 | 0.818 |
| YS-high | 0.866 | 0.935 | 0.792 | 0.811 | 0.773 |
| UTS-high | 0.860 | 0.923 | 0.805 | 0.834 | 0.778 |
| EL-good | 0.852 | 0.865 | 0.788 | 0.761 | 0.816 |

**Phase-risk:** micro PR-AUC=0.932, micro ROC-AUC=0.975, OOF macro PR-AUC=0.714  
Label-wise PR-AUC: SS=0.977, FCC=0.969, BCC=0.963, IM=0.818, L12=0.720, B2=0.666, Laves=0.578, Unknown=0.406, Sigma=0.269

### 5.4 phase-risk macro/micro clarification
- Sealed macro PR-AUC=0.8585 (pre-refreeze, different aggregation) → DO NOT USE in manuscript
- OOF per-seed macro PR-AUC≈0.714 (reproducible benchmark) → USE for diagnostic
- micro PR-AUC=0.932 (internally consistent) → USE as summary metric

---

## 6. Candidate Screening Facts

- **Virtual library:** 75,885 Fe–Co–Ni–Cr–Al–Ti candidates, 1 at.% step
- **Element ranges:** Fe 18–28, Co 15–25, Ni 24–36, Cr 14–24, Al 4–10, Ti 2–8 (at.%)
- **Ratio constraints:** Al+Ti 6–14, Al/Ti 0.5–4.0, Ni/(Al+Ti) 2.0–5.0, Fe+Co+Ni+Cr 86–94
- **Pareto:** 4 objectives (T1–T4), ranks 0–3
- **Profiles:** 5 reference profiles, 379,425 candidate-profile records
- **VCs:** 7 role-defined validation compositions (VC-1 through VC-S1)

---

## 7. T1–T5 Evidence-Line Definitions

| Line | Name | Source | Pareto | Definition |
|---|---|---|---|---|
| T1 | hardness-benefit | HV regression + HV-high | Yes | Continuous hardness + high-hardness threshold |
| T2 | strength-threshold | YS-high + UTS-high | Yes | High yield + tensile strength signals |
| T3 | ductility-safety | EL-good | Yes | Computational ductility safety signal |
| T4 | phase-compatibility | phase-risk | Yes | Multilabel phase risk, NOT phase fraction |
| T5 | boundary evidence | Applicability domain | No | OOD/calibration/uncertainty boundary |

---

## 8. Claim Boundary Bank

### Allowed
- "Feature optimization preserved or improved all primary metrics"
- "Controlled tuning sensitivity check showed marginal changes"
- "OOF diagnostics provide task-level generalization reference"
- "Phase-risk provides multilabel phase-compatibility screening signal"
- "EL-good is a computational ductility-safety signal"

### Calibrated (use with explicit caveat)
- "High-hardness tail shows systematic under-estimation in HV regression residuals"
- "EL-good calibration (Brier=0.149) indicates residual probability uncertainty"
- "Phase-risk macro PR-AUC ≈ 0.71 (OOF per-seed); micro PR-AUC = 0.932"
- "Low-prevalence phase labels (Laves, Sigma, Unknown) show limited discrimination"

### Forbidden
- "HPO improved model performance"
- "Tuned model was selected as final frozen configuration"
- "EL-good predicts coating elongation"
- "Phase-risk predicts phase fraction"
- "VC compositions are optimal alloys"
- "Global optimum"
- "AI-discovered best alloy"

---

## 9. Pending / Open Issues

1. Exact percentile bounds for robust normalization in T1–T5: NOT documented
2. Experimental validation data (EDS, XRD, TEM, mechanical): NOT present
3. S3.5/S4.5–S4.7: placeholder only
4. Candidate-space implementation script: NOT fully traced
5. phase-risk sealed macro PR-AUC discrepancy: documented but unresolved
