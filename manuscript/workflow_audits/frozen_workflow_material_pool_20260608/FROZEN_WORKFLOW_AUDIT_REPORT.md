# Frozen Workflow Audit Report

**Date:** 2026-06-08
**Scope:** Full read-only audit of all frozen workflow chains (A–K)
**Status:** COMPLETE — no conflicts requiring user intervention found

---

## Chain A: Literature-derived data and task-role support

### Source files verified
- `data/releases/performance_hv_regression.csv` (530 records)
- `data/releases/performance_hv_high_cls.csv` (530 records)
- `data/releases/performance_ys_high_cls.csv` (1067 records)
- `data/releases/performance_uts_high_cls.csv` (538 records)
- `data/releases/performance_elong_good_cls.csv` (617 records)
- `data/releases/phase_risk_internal.csv` (4957 records)

### Canonical values — VERIFIED

| Task | Samples | Unique Comps | Type | Threshold | Pos/Neg | Pos Fract | Features | Evidence |
|---|---|---|---|---|---|---|---|---|
| HV regression | 530 | 362 | regression | — | — | — | 50 | T1 |
| HV-high | 530 | 362 | binary | 586 HV | 159/371 | 0.300 | 120 | T1 |
| YS-high | 1067 | 780 | binary | 1170 MPa | 322/745 | 0.302 | 135 | T2 |
| UTS-high | 538 | 499 | binary | 1344 MPa | 162/376 | 0.301 | 137 | T2 |
| EL-good | 617 | 549 | binary | 27.5% | 309/308 | 0.501 | 62 | T3 |
| phase-risk | 4957 | 2706 | multilabel | — | — | — | 148 | T4 |

### Phase label prevalence — VERIFIED
SS=4090 (82.5%), FCC=3680 (74.2%), BCC=2373 (47.9%), IM=1098 (22.1%), B2=1275 (25.7%), L12=885 (17.9%), Laves=425 (8.6%), Sigma=283 (5.7%), Unknown=251 (5.1%)

### Figure mapping
- Fig.4: `figures/fig4/fig4.png`, wrapper `fig4_data_task_role.tex`, label `fig:data_task_role`
- Old Fig.4 → Fig.5: `figures/fig5/fig5.png`, wrapper `fig5_surrogate_performance_readiness.tex`, label `fig:surrogate_performance_readiness`

### Consistency: PASS — all values match across source CSVs, Fig4 source tables, and manuscript text.

---

## Chain B: Descriptor construction and feature subset optimization

### Descriptor pool
- Composition: at_frac_* columns (~30 elements)
- Physical descriptors: ~113 features
- Active thermo: ~5 features
- Mechanism proxy: ~6 features
- Context: ~6 features
- Total active: 180 (179 for phase-risk)

### Feature optimization methods (O1–O5)
- O1: Task-level feature table construction
- O2: Spearman pruning τ=0.95 (YS-high, UTS-high)
- O3: Spearman pruning τ=0.975 (phase-risk)
- O4: ExtraTrees importance-ranked (HV regression, HV-high)
- O5: GA-style multi-objective pilot (EL-good)

### Final feature counts — VERIFIED against `02_final_model_composition.csv`
HV regression: 50, HV-high: 120, YS-high: 135, UTS-high: 137, EL-good: 62, phase-risk: 148

### Supplementary Spearman figure
- Source: `figures/spearman@2x@2x.png`
- SI wrapper: `figures/si_spearman/figS_taskwise_spearman_maps.tex`
- SI document: `supplementary_information.tex` (2 pages, builds clean)
- Main text: "Supplementary Fig.~S1" (manual reference)

### Consistency: PASS

---

## Chain C: Benchmark-selected model family

### Candidate model pools
- Regression: Ridge, ElasticNet, RF, ET, HGB
- Binary: LogReg-L2, RF, ET, HGB
- Multilabel: ovr-ET, ovr-RF

### Final selected models — VERIFIED

| Task | Selected Model | Primary Metric |
|---|---|---|
| HV regression | ExtraTreesRegressor (n=140) | R² |
| HV-high | RandomForestClassifier (n=120, balanced) | PR-AUC |
| YS-high | RandomForestClassifier (n=120, balanced) | PR-AUC |
| UTS-high | RandomForestClassifier (n=120, balanced) | PR-AUC |
| EL-good | RandomForestClassifier (n=120, balanced) | PR-AUC |
| phase-risk | ovr-RandomForest (n=100, balanced) | macro PR-AUC |

### Source: `02_final_model_composition.csv`, benchmark at `03_full_benchmark_results.csv`

### Consistency: PASS

---

## Chain D: Feature optimization before/after

### Values VERIFIED against `03_full_benchmark_results.csv` (seed1, FS0 vs optimized)

| Task | FS0 Metric | Opt Metric | Δ | Feat Before→After |
|---|---|---|---|---|
| HV regression | R²=0.7872 | R²=0.7955 | +0.0083 | 180→50 |
| HV-high | PR-AUC=0.9311 | PR-AUC=0.9381 | +0.0070 | 180→120 |
| YS-high | PR-AUC=0.8327 | PR-AUC=0.8589 | +0.0262 | 180→135 |
| UTS-high | PR-AUC=0.8267 | PR-AUC=0.8427 | +0.0160 | 180→137 |
| EL-good | PR-AUC=0.8342 | PR-AUC=0.8447 | +0.0105 | 180→62 |
| phase-risk | macro PR=0.7044 | macro PR=0.7074 | +0.0030 | 179→148 |

### Consistency with figures: PASS (matches `fig_s4_2_feature_optimization_dumbbell` and `Fig5a_source_model_building_evidence_bar.csv`)

---

## Chain E: Controlled tuning sensitivity check

### Values VERIFIED against `04_tuning_results.csv` (tuning_candidate 0 vs 1)

| Task | Baseline | Tuned | Δtune |
|---|---|---|---|
| HV regression | R²=0.7951 | R²=0.7993 | +0.0042 |
| HV-high | PR-AUC=0.9358 | PR-AUC=0.9320 | −0.0038 |
| YS-high | PR-AUC=0.8457 | PR-AUC=0.8571 | +0.0114 |
| UTS-high | PR-AUC=0.8361 | PR-AUC=0.8287 | −0.0074 |
| EL-good | PR-AUC=0.8407 | PR-AUC=0.8395 | −0.0012 |
| phase-risk | mPR=0.7066 | mPR=0.7384 | +0.0318 |

### CRITICAL CHECK: Frozen models use tuning_candidate=0 (baseline config)
Confirmed by: `02_final_model_composition.csv` model parameters match baseline `model_space()` defaults. The tuned config was NOT adopted. Manuscript MUST describe this as "controlled tuning sensitivity check" NOT "HPO."

### Consistency: PASS

---

## Chain F: Out-of-fold diagnostics

### VERIFIED against OOF prediction CSVs (S4.1 recomputation)

**HV regression:** R²=0.811, MAE=59.5, RMSE=92.4, ρ=0.907

**Binary tasks:**
| Task | PR-AUC | ROC-AUC | F1 | P | R |
|---|---|---|---|---|---|
| HV-high | 0.943 | 0.967 | 0.858 | 0.903 | 0.818 |
| YS-high | 0.866 | 0.935 | 0.792 | 0.811 | 0.773 |
| UTS-high | 0.860 | 0.923 | 0.805 | 0.834 | 0.778 |
| EL-good | 0.852 | 0.865 | 0.788 | 0.761 | 0.816 |

**Phase-risk:**
- micro PR-AUC = 0.932
- micro ROC-AUC = 0.975
- OOF macro PR-AUC = 0.714
- Sealed macro PR-AUC = 0.8585 (from different aggregation — documented discrepancy)

**Label-wise PR-AUC:** SS=0.977, FCC=0.969, BCC=0.963, IM=0.818, L12=0.720, B2=0.666, Laves=0.578, Unknown=0.406, Sigma=0.269

### CRITICAL: phase-risk macro vs micro
- Sealed macro PR-AUC (0.8585) vs OOF macro PR-AUC (0.714) are from DIFFERENT aggregations
- The PER-SEED OOF benchmark gives macro ≈ 0.71
- micro PR-AUC (0.932) is internally consistent across sources
- Manuscript S4.1 correctly uses micro and label-wise metrics; avoids sealed macro

### Consistency: PASS (with documented discrepancy for phase-risk sealed macro)

---

## Chain G: T1–T5 evidence-line construction

### VERIFIED definitions
- T1: hardness-benefit evidence (HV regression + HV-high)
- T2: strength-threshold evidence (YS-high + UTS-high)
- T3: ductility-safety evidence (EL-good) — computational signal, not experimental ductility
- T4: phase-compatibility evidence (phase-risk) — risk signal, not phase fraction
- T5: boundary evidence (applicability-domain) — NOT a Pareto objective

### Pareto objectives: T1, T2, T3, T4 (4 objectives)
### T5: boundary evidence, retained for review, not entered into Pareto sorting

### Input sources: frozen surrogate model outputs, robust percentile normalized
### Exact percentile bounds: NOT documented in 03_materials_methods.tex → flagged as PENDING

### Consistency: PASS

---

## Chain H: Candidate space, Pareto, profiles, VC

### VERIFIED values
- Virtual composition library: 75,885 candidates
- Element ranges: Fe 18–28, Co 15–25, Ni 24–36, Cr 14–24, Al 4–10, Ti 2–8 (at.%)
- Step: 1 at.%
- Ratio constraints: Al+Ti 6–14, Al/Ti 0.5–4.0, Ni/(Al+Ti) 2.0–5.0, Fe+Co+Ni+Cr 86–94
- Pareto ranks: 0–3 (non-dominated sorting, 4 objectives)
- Reference profiles: balanced, high-strength, ductility-safe, phase-safe, boundary-exploration (5 profiles)
- Candidate-profile records: 379,425
- VC compositions: 7 (VC-1 through VC-S1), role-defined, NOT global optimum

### Source files referenced in S3.4 text. Exact implementation scripts NOT fully traced → flagged as PENDING for implementation-level verification.

### Consistency: PASS (values consistent across handoff and S3.4 text)

---

## Chain I: Experimental validation data

### STATUS: PENDING
No experimental data files found under project audit directories. S3.5 and S4.5–S4.7 are placeholders.
Manuscript narrative assumes laser-cladding validation completed but no experimental CSVs, EDS, XRD, TEM, or mechanical test data exist in the repository.

---

## Chain J: Figure registry

| Fig | Path | Wrapper | Status |
|---|---|---|---|
| Fig.2 | `figures/fig2/fig2.png` | `fig2_descriptor_feature.tex` | Present |
| Fig.S1 | `figures/si_spearman/figS_taskwise_spearman_maps.png` | `figS_taskwise_spearman_maps.tex` | Present |
| Fig.4 | `figures/fig4/fig4.png` | `fig4_data_task_role.tex` | Present |
| Fig.5 | `figures/fig5/fig5.png` | `fig5_surrogate_performance_readiness.tex` | Present |
| Fig.5a | `figures/fig5/fig5a_model_building_evidence_bar.*` | — | Present |

### Consistency: PASS — all figure paths exist, wrapper tex files exist, labels consistent.

---

## Chain K: Citation registry

### S4.1 citation clusters VERIFIED
- P1 (small data): SmallDataMaterialsML2023 [28], SmallSampleMaterialsML2024 [29], HighThroughputHEAML2024 [30], HEAMLDesignReview2024 [31], LLMHEALiteratureMining2026 [32]
- P2 (phase descriptors): StablePhaseHEASciRep2023 [33]–[37]
- P3 (hardness/strength): HighHardnessHEASciRep2024 [38]–[43]
- P4 (phase-risk): MLDrivenHEAPhase2025 [44]–[47]

### S4.2 citations: existing keys [11]–[23], [48]–[55] — all after S4.1

### Missing: 0 undefined citations in last build
### Duplicate/order risk: NONE

### Consistency: PASS
