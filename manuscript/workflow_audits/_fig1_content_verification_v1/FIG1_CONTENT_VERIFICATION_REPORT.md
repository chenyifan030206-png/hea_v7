# Figure 1 Content Verification Report

**Date:** 2026-05-19
**Scope:** Strict read-only content verification. No files modified.
**Sources read:** 22+ project files across audit, data, config, and manuscript directories.

---

## A. Data Foundation and Preprocessing

### A1. Actual data sources

| Source | Path | Type | Status |
|---|---|---|---|
| Performance releases | `data/releases/performance_hv_regression.csv` | HV values | CONFIRMED — 530 rows |
| | `data/releases/performance_hv_high_cls.csv` | HV-high labels | CONFIRMED — 530 rows |
| | `data/releases/performance_ys_high_cls.csv` | YS-high labels | CONFIRMED — 1,067 rows |
| | `data/releases/performance_uts_high_cls.csv` | UTS-high labels | CONFIRMED — 538 rows |
| | `data/releases/performance_elong_good_cls.csv` | EL-good labels | CONFIRMED — 617 rows |
| Phase release | `data/releases/phase_risk_internal.csv` | Phase labels | CONFIRMED — 4,957 rows |

**Source:** `manuscript/workflow_audits/_ml_gap_closure_execution_v1/02_TASK_STATISTICS_FINAL_TABLE.csv`

### A2. Data fields present in project

| Field category | Present? | Source |
|---|---|---|
| Composition (at.%) | YES | Feature manifests: `at_Fe`, `at_Co`, `at_Ni`, `at_Cr`, `at_Al`, `at_Ti` + ~174 more elemental columns |
| Properties (HV, YS, UTS, EL) | YES | `data/releases/performance_*.csv` |
| Processing | PARTIAL | Context descriptors such as "cast", "anneal", "route" present in feature pool |
| Phase labels | YES | `phase_risk_internal` release: FCC, BCC, SS, IM, B2, L12, Laves, Sigma, unknown_phase (9 labels) |
| Phase fractions | NO | Phase labels are binary/multilabel classification targets, not quantitative fractions |
| Microstructural features | NO | Not directly annotated in current releases |

### A3. Data cleaning/preprocessing — what exists

| Step | Confirmed? | Source |
|---|---|---|
| Composition parsing | YES | Feature manifests show `at_*` columns derived from composition |
| Property harmonization | YES | Task releases with consistent target columns |
| Cleaning/deduplication | YES | `data/releases/` CSV files are frozen releases |
| Task-wise label definition | YES | `02_TASK_STATISTICS_FINAL_TABLE.csv`: thresholds and positive ratios documented |
| Feature pipeline | YES | `scripts/feature_optimized_mainline_v2/run_fullsearch.py`: `SimpleImputer(strategy='median')`, group-level feature organization |

### A4. What Figure 1 can and cannot show about data

**Allowed:** "Literature-derived performance and phase-information records"; "curated releases for six ML tasks"; "9 phase labels for phase-compatibility assessment"
**Forbidden:** "Phase fraction prediction"; "microstructural feature database"; "complete MPEA database" (if such a named database doesn't exist in project)

### A5. "MPEA database" — VERDICT: NEEDS CLARIFICATION

The project uses literature-derived HEA/MPEA performance records, but there is no single named "MPEA database" file. If Figure 1 uses this label, recommend changing to: **"Literature-derived HEA/MPEA performance records"** or simply **"Performance and phase-information records"** as used in Section 2 prose.

---

## B. Task-Wise Dataset Assembly

### B1. Six manuscript-facing tasks — CONFIRMED

| Task | Type | N | Positive ratio | Threshold | Source |
|---|---|---|---|---|---|
| HV regression | Regression | 530 | — | — | `performance_hv_regression.csv` |
| HV-high | Binary cls | 530 | 0.300 | HV ≥ 586 | `performance_hv_high_cls.csv` |
| YS-high | Binary cls | 1,067 | 0.302 | YS ≥ 1170 | `performance_ys_high_cls.csv` |
| UTS-high | Binary cls | 538 | 0.301 | UTS ≥ 1344 | `performance_uts_high_cls.csv` |
| EL-good | Binary cls | 617 | 0.501 | EL ≥ 27.5 | `performance_elong_good_cls.csv` |
| Phase-risk | Multilabel | 4,957 | — | 9 phase labels | `phase_risk_internal.csv` |

### B2. Threshold definitions — CONFIRMED

All thresholds are documented in `02_TASK_STATISTICS_FINAL_TABLE.csv`. HV-high threshold (586 HV) sets ~30% positive ratio. YS-high and UTS-high thresholds set ~30% positive ratio. EL-good threshold (27.5%) sets ~50% positive ratio — note this is elongation of bulk alloys, NOT coating ductility. Per the task-role definition: "EL-good...is explicitly NOT a direct elongation prediction for laser-clad coatings."

### B3. Figure 1 data usage recommendation

Sample sizes (530–4,957) and threshold values should go in Methods/SI, not Figure 1. Figure 1 may show task names, evidence-line mapping, and relative data scale (via the dataset coverage bar chart).

---

## C. Feature Engineering

### C1. Actual descriptor groups

From `run_fullsearch.py` `feature_group()` function and `active_feature_manifest.json`:

| Group | Python identifier | ~Count | Examples |
|---|---|---|---|
| Composition | `composition` | ~25 | `at_Fe`, `at_Co`, `at_Ni`, `at_Cr`, `at_Al`, `at_Ti`, etc. |
| Physical descriptors | `physical_descriptor` | ~55 | Atomic radius, shear modulus, VEC, valence electrons, metallic radius |
| Active thermo | `active_thermo` | ~40 | Configurational entropy, mixing enthalpy, Omega parameter, binary enthalpies |
| Mechanism proxy | `mechanism_proxy` | ~30 | L12/B2/Laves/Sigma proxy features, FeCoNiCrAlTi-specific ratios, Al_over_Ti, Ni_over_AlTi |
| Context | `context` | ~15 | Processing, temperature, cast, anneal, route |

**Total active features:** ~180 per task (varies slightly; phase-risk has 179 due to 6 inactive features).

### C2. Feature hierarchy — PARTIALLY CONFIRMED

The `feature_group()` function creates a **flat 5-group classification**, not a strict hierarchical pyramid. If Figure 1 uses a "descriptor pyramid," it should accurately reflect these 5 groups, not a generic 3-layer pyramid.

**Recommended Figure 1 labeling (from bottom to top):**
1. **Composition** (elemental at.%)
2. **Physical descriptors** (atomic, electronic, structural)
3. **Thermodynamic heuristics** (enthalpy, entropy, omega)
4. **Mechanism proxies** (phase-specific, system-specific)
5. **Context** (processing, route)

### C3. Feature counts — ALL CONFIRMED

| Task | Features | Subset ID | Source |
|---|---|---|---|
| HV regression | 50 | FS5_shap_permutation_consensus_top50 | `02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv` |
| HV-high | 120 | FS5_shap_permutation_consensus_top120 | Same |
| YS-high | 135 | FS1_correlation_pruned_t0p95 | Same |
| UTS-high | 137 | FS1_correlation_pruned_t0p95 | Same |
| EL-good | 62 | FS4_ga_multiobjective_pilot | Same |
| Phase-risk | 148 | FS1_correlation_pruned_t0p975 | Same |

**Source:** `manuscript/latex/drafts/ch03_methods_source_pack/02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv`

---

## D. Feature Optimization

### D1. Actual feature selection methods

From `run_fullsearch.py` static_feature_subsets():
- **FS0:** All active features (baseline)
- **FS1:** Correlation pruning (t=0.90, 0.95, 0.975, 0.99)
- **FS3:** RFECV tree-budget
- **FS4:** GA multi-objective pilot
- **FS5:** SHAP/permutation consensus top-N (50, 80, 120)
- **FS6:** Group ablation minimal
- **FS7:** Hybrid consensus

**All confirmed** in `scripts/feature_optimized_mainline_v2/run_fullsearch.py` lines 420-431.

### D2. HPO/Optuna — EXCLUDED FROM FIGURE 1

HPO was performed as a derived audit (`_ml_hpo_gap_closure_v1`) under a different CV protocol. Per HPO exclusion policy (Section 1B of handoff log), HPO must NOT appear in Figure 1 or any manuscript-facing material. The frozen mainline models used fixed hyperparameters from the training script — no post-hoc optimization.

**Figure 1 safe wording:** "Feature-optimized surrogate models" or "Frozen surrogate-model workbench"
**Forbidden wording:** "Hyperparameter optimization", "HPO-tuned models", "Optuna workflow"

---

## E. Frozen Surrogate Pipeline

### E1. Model families — ALL CONFIRMED at HIGH confidence

| Task | Estimator | Key params | Provenance |
|---|---|---|---|
| HV regression | ExtraTreesRegressor | n=140, leaf=1 | `models/...hv_regression__v2_refreeze_candidate.joblib` |
| HV-high | RandomForestClassifier | n=120, balanced | `models/...hv_high_cls__v2_refreeze_candidate.joblib` |
| YS-high | RandomForestClassifier | n=120, balanced | `models/...ys_high_cls__v2_refreeze_candidate.joblib` |
| UTS-high | RandomForestClassifier | n=120, balanced | `models/...uts_high_cls__v2_refreeze_candidate.joblib` |
| EL-good | RandomForestClassifier | n=120, balanced | `models/...elong_good_cls__v2_refreeze_candidate.joblib` |
| Phase-risk | MultiOutputClassifier(RF) | n=100, balanced | `models/...phase_risk_internal__v2_refreeze_candidate.joblib` |

**Source:** `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv`
**Method:** `joblib.load()` + `get_params(deep=True)` — read-only, no fitting.

### E2. Figure 1 recommended text

"Frozen surrogate models (ExtraTreesRegressor, RandomForestClassifier, MultiOutputClassifier) with fixed hyperparameters; provenance documented from saved Pipeline objects."

### E3. Forbidden text

"Hyperparameter-optimized models", "HPO-tuned", "Optuna-optimized", "Best-performing hyperparameters"

---

## F. Candidate Generation / Pareto Prioritization

### F1. Candidate pool — CONFIRMED

**Source:** `configs/virtual_alloy_constraints.yaml`
**Method:** Virtual composition space over Fe-Co-Ni-Cr-Al-Ti, 1 at.% step, sum-to-100 constraint.
**Pools defined:** A (mechanism-centered, low-risk) and B (high-hardness boundary).
**Element bounds:** Fe [18-28], Co [15-25], Ni [24-36], Cr [14-24], Al [4-10], Ti [2-8] depending on pool.
**Hard ratio constraints:** Al+Ti [6-14], Al/Ti [0.5-4.0], Ni/AlTi [2.0-5.0], FeCoNiCr sum [86-94].

### F2. Candidate count — CONFIRMED

**75,885 candidates** in `08_PARETO_FRONT_ASSIGNMENT.csv`. Confirmed by handoff log Section 6: "derived multi-objective route over 75,885 candidates."

### F3. O1–O5 objective definitions

| Column | Full name | Meaning |
|---|---|---|
| O1 | `O1_hardness_benefit` | Strengthening benefit — combined HV regression + HV-high signal |
| O2 | `O2_strength_threshold` | Strength threshold — combined YS-high + UTS-high gate |
| O3 | `O3_ductility_safety` | Ductility safety — EL-good signal |
| O4 | `O4_phase_safety` | Phase compatibility — inverse of phase-risk signal |
| O5 | `O5_applicability_boundary` | Applicability domain — OOD/calibration indicator |

**Source:** `07_OBJECTIVE_NORMALIZATION_AND_GROUP_SCORES.csv` (descriptive column names)

### F4. Pareto front definition — CONFIRMED

`pareto_front_rank` column: 0 = front-0, 1–2 = front-1/2 (non-dominated layers), 3+ = dominated.
`front_membership_flag`: e.g., `front_0_1_2`, `front_3_or_later`.

### F5. VC matching — 7/7 CONFIRMED

All 7 VCs matched to unique rows in the 75,885-row Pareto CSV (each VC = exactly 1 row):

| VC | Pareto row | O1 | O4 |
|---|---|---|---|
| VC-1 | 4041 | 0.844 | 0.979 |
| VC-2 | 4 | 0.9997 | 0.223 |
| VC-3 | 23038 | 0.748 | 0.619 |
| VC-4 | 32618 | 0.541 | 0.979 |
| VC-5 | 3935 | 0.712 | 0.979 |
| VC-6 | 51100 | 0.434 | 0.933 |
| VC-S1 | 15 | 0.9999 | 0.485 |

### F6. Figure 1 Pareto axes — CURRENTLY CORRECT

The v2 Pareto scatter uses **O1 (Strengthening benefit) vs. O4 (Phase compatibility)**. This is correct per the objective definitions. Note: the old v1 caption draft used "Strengthening benefit vs. Phase compatibility." The "vs. Ductility" variant sometimes mentioned would be O1 vs. O3 — but O1 vs. O4 is the project's chosen projection.

**Recommendation:** Keep O1 vs. O4. Label axes as "Strengthening benefit" (x) and "Phase compatibility" (y). If a second projection is desired, O1 vs. O3 (ductility safety) is the alternative.

---

## G. Reference-Profile Consensus

### G1. Real data exists — CONFIRMED

**Source:** `09_REFERENCE_PROFILE_SCALARIZATION.csv` — 379,425 rows, 5 unique profiles.

### G2. Actual profile names

| CSV name | Recommended Figure 1 label |
|---|---|
| `balanced_strong_tough` | Balanced |
| `high_strength` | High-strength |
| `ductility_safe` | Ductility-safe |
| `phase_safe` | Phase-conservative |
| `exploration_boundary` | Exploration |

**Note:** The CSV uses `balanced_strong_tough` not `balanced`; `phase_safe` not `phase_conservative`. Figure 1 labels should match the concept, not necessarily the internal CSV names.

### G3. Profile score — CONFIRMED

`profile_score` column: scalarization score per candidate per profile. VC-1 through VC-S1 all have scores across all 5 profiles (35 total VC-profile scores).

### G4. VC roles — CONFIRMED from handoff log

| VC | Role |
|---|---|
| VC-1 | Pareto-prioritized validation composition |
| VC-2 | L1_2-targeted validation composition |
| VC-3 | Precipitation-targeted validation composition |
| VC-4 | Phase-conservative validation composition |
| VC-5 | Local-perturbation validation composition |
| VC-6 | Ductility-preserving validation composition |
| VC-S1 | Composition-space reference (SI) |

### G5. Figure 1 consensus visualization

The v2 profile consensus heatmap uses real data — all 35 VC×profile scores. **This is correct.** Do not replace with a fake radar chart. The heatmap is authentic.

---

## H. Validation Compositions

### H1. VC compositions — ALL CONFIRMED

| VC | Fe | Co | Ni | Cr | Al | Ti |
|---|---|---|---|---|---|---|
| VC-1 | 25 | 19 | 23 | 23 | 4 | 6 |
| VC-2 | 18 | 15 | 29 | 24 | 7 | 7 |
| VC-3 | 22 | 15 | 35 | 18 | 5 | 5 |
| VC-4 | 22 | 21 | 32 | 16 | 4 | 5 |
| VC-5 | 24 | 20 | 23 | 23 | 4 | 6 |
| VC-6 | 20 | 16 | 34 | 24 | 4 | 2 |
| VC-S1 | 19 | 16 | 28 | 23 | 6 | 8 |

### H2. Actual coating composition — NOT AVAILABLE

Per handoff log Section 7: "Nominal composition must not be equated with actual coating composition." No EDS/EPMA data found in project figure directories. Figure 1 must explicitly label as **"Nominal VC composition (at.%)"** — as done in v2.

### H3. Allowed VC wording in Figure 1
"Role-defined validation compositions" ✓
"Validation compositions (VC-1 through VC-6, VC-S1)" ✓
"Nominal at.% composition" ✓

### H4. Forbidden VC wording
"Best alloy", "global optimum", "top-1 winner", "AI-discovered alloy", "Optimal composition", "Ranked best-to-worst"

---

## I. Laser-Cladding Validation Route

### I1. Experimental process — PARTIALLY DEFINED

The framework plan (Section 3.4) describes:
- Coaxial laser cladding with powder feed
- 316L stainless steel substrate
- Single-track screening → multi-track/double-layer for characterization
- Characterization: EDS/EPMA, XRD, HV mapping, TEM

However, **no experimental data files were found** in the project figure directories. The experiment narrative is "written as if completed" (handoff log Section 7) but actual data is not yet available for Figure 1.

### I2. Figure 1 laser cladding — RECOMMENDATIONS

**Must include:**
- Central laser beam
- Coaxial powder nozzle
- Melt pool
- 316L substrate
- Coating track

**Should NOT show:**
- Tensile stress-strain curves (no tensile data confirmed)
- Specific phase peaks (no XRD data confirmed)
- TEM micrographs (no TEM data confirmed)
- Specific hardness values (no HV map data confirmed)

### I3. Composition transfer — what can be listed

Per handoff log and framework plan:
- Substrate dilution ✓
- Elemental loss/evaporation (common in LC, inferred)
- Rapid solidification ✓
- Thermal cycling ✓
- Inhomogeneous mixing (common in LC, inferred)

**Safe Figure 1 text:** "Composition transfer: nominal → actual (EDS/EPMA)"

### I4. Phase constitution — what can be listed

Planned characterization: XRD, SEM, EDS, TEM.
**Safe Figure 1 text:** "Phase constitution (XRD/TEM)" — do NOT list specific phases (BCC, FCC, B2, Laves, carbides, oxides) unless experimental data supports it.

### I5. Mechanical response — what is confirmed

Per handoff log: hardness (HV) is the primary planned measurement. No tensile/compression/wear data confirmed.
**Safe Figure 1 text:** "Mechanical response (hardness, crack resistance)"
**Do NOT show:** tensile curves, compression curves, wear rates

### I6. Nanoprecipitation — CLAIM BOUNDARY

**Allowed:** "L1_2-targeted validation", "Coherent nanoprecipitation path", "TEM-based verification target"
**Forbidden:** "L1_2 confirmed", "Gamma-prime proven", "Coherent nanoprecipitates observed" (unless TEM data exists)
**Highest-risk claim:** "experiments reveal coherent nanoprecipitation-mediated strengthening" — per handoff log Section 7, this requires TEM/SAED/HRTEM/STEM-EDS.

---

## J. Figure 1 Current Text Item-by-Item Verdict

| Figure 1 module/text | Status | Evidence | Action |
|---|---|---|---|
| "Multi-objective collaborative screening framework" | CONFIRMED | Section 2 prose; mainline policy | Keep |
| "Design constraint: single-property ranking..." | CONFIRMED | Section 2 prose P1 | Keep |
| "Performance and phase-information records" | CONFIRMED | 6 release CSVs exist | Keep; was "MPEA database" → revise to this |
| "6 task labels → 5 evidence lines" | CONFIRMED | `01_MODEL_TASKS_AND_ROLES.md` | Keep |
| "Descriptor hierarchy" (5 groups) | CONFIRMED | `run_fullsearch.py` feature_group() | Keep 5-group layout, not generic pyramid |
| "Feature subset sizes" (50/120/135/137/62/148) | CONFIRMED | `02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv` | Keep — real data |
| "Frozen surrogate-model workbench" | CONFIRMED | Provenance table, HIGH confidence | Keep; do NOT call it HPO |
| "ExtraTreesRegressor / RandomForestClassifier" | CONFIRMED | `get_params()` from saved Pipelines | Keep |
| "Pareto-guided prioritization" | CONFIRMED | 75,885 candidates, Pareto ranks | Keep |
| "Strengthening benefit vs. Phase compatibility" | CONFIRMED | O1 vs. O4 in Pareto CSV | Keep (correct axes) |
| "VC-1 through VC-S1" (7 VCs) | CONFIRMED | Handoff log VC table; all matched in Pareto | Keep |
| "Reference-profile consensus" | CONFIRMED | Real data: 5 profiles, 35 VC scores | Keep heatmap, not radar |
| "Balanced / High-strength / Ductility-safe / Phase-conservative / Exploration" | CONFIRMED | CSV: balanced_strong_tough, high_strength, ductility_safe, phase_safe, exploration_boundary | Keep (use cleaned labels) |
| "Nominal VC composition matrix" | CONFIRMED | Handoff log at.% values | Keep; do NOT claim actual coating |
| "Laser-cladding validation" (schematic) | NEEDS DATA | No experimental data found | Keep as schematic placeholder only |
| "Composition transfer (EDS/EPMA)" | NOT YET AVAILABLE | No EDS/EPMA data found | Mark as planned, not confirmed |
| "Phase constitution (XRD/TEM)" | NOT YET AVAILABLE | No XRD/TEM data found | Mark as planned, not confirmed |
| "Mechanical response" | NOT YET AVAILABLE | No hardness map data found | Mark as planned; use "Hardness, crack resistance" |
| "Coherent nanoprecipitation (TEM)" | NOT YET AVAILABLE | TEM data required | Use "L1_2-targeted (TEM planned)"; do NOT claim confirmed |
| "BCC/FCC/B2/Laves/Carbides/Oxides" | REMOVE | Phase labels are predictions, not experimental phase constitution | Remove from experimental panel; keep only in phase-risk task description |
| "Tensile curve" | REMOVE | No tensile data exists | Remove; replace with "Hardness response" |
| "SSSS → GP zones → metastable clusters → stable precipitates" | REMOVE | No such kinetic pathway data exists | Remove; this is a general metallurgy cartoon, not project-specific |
| "HPO" or "Optuna" | REMOVE | Explicitly excluded per policy | Do not appear anywhere in Figure 1 |
| "CAND" or "REP-CAND" | REMOVE | Old-route terms | Do not appear anywhere in Figure 1 |
| "best alloy" / "global optimum" | REMOVE | Forbidden terms | Do not appear anywhere in Figure 1 |

---

## K. Final Recommendations

### K1. Recommended text for each Figure 1 module

| Module | Recommended text |
|---|---|
| R0 — Design constraint | "Single-property ranking cannot simultaneously cover strengthening benefit, ductility safety, phase compatibility, and applicability domain" |
| R1 — Data foundation | "Literature-derived performance and phase-information records → 6 task labels → 5 evidence lines" |
| R2 — Feature engineering | "Hierarchical descriptors: composition, physical, thermodynamic, mechanism-proxy, context → Task-specific feature subsets" |
| R2 — Surrogate models | "Frozen surrogate models (ExtraTreesRegressor, RandomForestClassifier, MultiOutputClassifier); provenance from saved Pipeline objects" |
| R3 — Pareto | "Pareto-guided prioritization: 75,885 FeCoNiCrAlTi candidates; strengthening benefit vs. phase compatibility" |
| R3 — Consensus | "Reference-profile consensus: Balanced, High-strength, Ductility-safe, Phase-conservative, Exploration" |
| R3 — VC matrix | "Nominal VC composition (at.%)" |
| R4 — Laser cladding | "Laser-cladding validation: 316L substrate; nominal VC powders → coating track → composition transfer → phase constitution → mechanical response → coherent nanoprecipitation path" |

### K2. Must remove from Figure 1

- "MPEA database" → replace with "Literature-derived HEA/MPEA records"
- Any tensile stress-strain curve
- "SSSS → GP zones → metastable clusters → stable precipitates"
- Specific phase names (BCC, FCC, B2, Laves, carbides, oxides) in experimental readout
- "HPO", "Optuna", "tuning workflow"
- "CAND", "REP-CAND", "best alloy", "global optimum", "AI-discovered"

### K3. May keep but must weaken

- "Coherent nanoprecipitation" → "L1_2-targeted coherent nanoprecipitation path" (signals intent, not confirmation)
- Experimental readout icons → must be labeled "planned" or use schematic placeholder style
- Descriptor "pyramid" → use flat 5-group layout, not hierarchical pyramid

### K4. Must be backed by real data (already confirmed)

- Pareto scatter (O1 vs. O4) — uses real 75,885-row CSV ✓
- Profile consensus heatmap — uses real 379,425-row CSV ✓
- Feature subset bar chart — uses real feature counts ✓
- VC composition matrix — uses real VC table ✓
- Dataset coverage bar chart — uses real task statistics ✓

### K5. Protection confirmation

**No files were modified during this audit.** All 22+ files read in read-only mode. No LaTeX sections, references.bib, datasets, models, candidates, SHAP artifacts, figures, experimental files, rankings, frozen artifacts, or old ML outputs were modified. No training, HPO, or candidate screening was performed.
