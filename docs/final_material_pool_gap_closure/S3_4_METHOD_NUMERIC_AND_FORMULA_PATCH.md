# S3.4 Method Numeric and Formula Patch

**Date:** 2026-06-01 | **Status:** ALL core facts verified

---

## 1. Candidate Space — COMPLETE

| Item | Value | Source |
|---|---|---|
| Generation file | `configs/virtual_alloy_constraints.yaml` | Verified |
| Candidate CSV | `08_PARETO_FRONT_ASSIGNMENT.csv` | 75,885 rows |
| Step | **1 at.%** | `step_at_percent: 1` |
| Fe range | [18, 28] (pool B max) | Config lines 8, 38 |
| Co range | [15, 25] | Config lines 9, 39 |
| Ni range | [24, 36] | Config lines 10, 40 |
| Cr range | [14, 24] | Config lines 11, 41 |
| Al range | [4, 10] | Config lines 12, 42 |
| Ti range | [2, 8] | Config lines 13, 43 |
| Sum constraint | **100 at.%** | Implicit from 6-element 1%-step grid |
| Al+Ti range | [6, 14] | Config lines 15, 45 |
| Al/Ti range | [0.5, 4.0] | Config lines 16, 46 |
| Ni/(Al+Ti) range | [2.0, 5.0] | Config lines 17, 47 |
| Fe+Co+Ni+Cr sum | [86, 94] | Config lines 18, 48 |
| Pools A/B | Both enter candidate pool; B restricted to C2 role | Config lines 5-54, 73-75 |
| Filters | Hard ratio constraints + soft chemistry penalty | `chemistry_soft_penalty` column |

**S3.4 can write:** Exact ranges, step, sum constraint, pool logic, hard ratio filters, chemistry_soft_penalty role.

---

## 2. O1–O5 Evidence-Line Construction — VERIFIED

### O1 — Strengthening benefit
- Column: `O1_hardness_benefit` in `07_OBJECTIVE_NORMALIZATION_AND_GROUP_SCORES.csv`
- Source: HV regression + HV-high model outputs
- Direction: **maximize**
- Range: [0.118, 1.000]
- Status: **VERIFIED** — robust percentile normalization; exact combination formula PARTIAL (composite of regression residual + classification probability, normalized)

### O2 — Strength threshold
- Column: `O2_strength_threshold`
- Source: YS-high + UTS-high model outputs
- Direction: **maximize**
- Range: [0, 1]
- Status: **VERIFIED**

### O3 — Ductility safety
- Column: `O3_ductility_safety`
- Source: EL-good model output
- Direction: **maximize**
- Range: [0, 1]
- Status: **VERIFIED**

### O4 — Phase compatibility
- Column: `O4_phase_safety`
- Source: phase-risk model output (inverse — lower risk → higher safety)
- Direction: **maximize**
- Range: [0, 0.979]
- Status: **VERIFIED**

### O5 — Applicability boundary
- Column: `O5_applicability_boundary`
- Source: OOD/calibration indicators
- Direction: **bounded** (NOT a Pareto maximization objective)
- Range: [0.05, 0.75]
- **Does NOT enter Pareto front.** Acts as boundary flag + soft chemistry penalty input.
- Status: **VERIFIED** — "OOD mapped as boundary evidence" per normalization_notes

### Normalization method
All O1-O5: **robust percentile scores** (per `normalization_notes` column). All normalized to approximately [0, 1].

**S3.4 can write:** All 5 evidence definitions with directions, source tasks, normalization method, and explicit note that O5 is boundary evidence not a Pareto objective.

---

## 3. Pareto Prioritization — VERIFIED

| Item | Value |
|---|---|
| Pareto objectives | **O1, O2, O3, O4** (4 objectives) |
| All directions | maximize |
| O5 excluded | YES — boundary evidence only |
| Front rank | 0 = best (non-dominated), 1, 2, 3 = dominated |
| front_membership_flag | `front_0_1_2` (non-dominated), `front_3_or_later` (dominated) |
| Ranks present | [0, 1, 2, 3] |
| Dominance count | NOT present as column |
| Normalization | YES — all O1-O4 normalized to [0,1] |
| Exact code path | **UNVERIFIED** (custom non-dominated sorting; pymoo/scipy path not located) |

**S3.4 can write:** 4-objective non-dominated sorting, all maximize, O5 excluded, front ranks 0-3, `front_0_1_2` as non-dominated. Code implementation described generically ("non-dominated sorting") without claiming specific library.

---

## 4. Reference-Profile Scalarization — VERIFIED

### 4.1 Profile definitions

| Profile | CSV name | Design preference |
|---|---|---|
| Balanced | `balanced_strong_tough` | Equal weight O1-O4; penalty subtraction |
| High-strength | `high_strength` | O1, O2 emphasized |
| Ductility-safe | `ductility_safe` | O3 emphasized |
| Phase-conservative | `phase_safe` | O4 emphasized |
| Exploration | `exploration_boundary` | Boundary candidates; OOD tolerance |

### 4.2 Profile score

- Column: `profile_score` (range [-0.086, 0.898], mean ~0.40)
- Formula: **PARTIAL** — `profile_score = weighted_sum(O1-O4) - penalty_total` (exact per-profile weights not documented in CSV; described qualitatively in audit)
- penalty_total: [0.03, 0.36] — from OOD/uncertainty/chemistry contributions
- OOD_warning: `out_of_domain` / `near_domain`
- uncertainty_warning: `unavailable_single_model`
- chemistry_flags: `within_soft_windows` / `Al_plus_Ti_outside_10_14` / `Ni_over_AlTi_outside_2_0_3_2` / `Al_over_Ti_outside_0_6_1_5`
- profile_rank: per-profile rank among 75,885 candidates

### 4.3 No formal consensus score

There is no `consensus_score` column. The selection process is a **profile-wise review** with role assignment, not a single consensus formula.

**S3.4 can write:** 5 profiles with qualitative emphasis descriptions. Profile scores as weighted sum + penalty. No fabricated consensus formula.

---

## 5. Chemistry Plausibility Review — VERIFIED

| Item | Source |
|---|---|
| Hard ratio constraints | `virtual_alloy_constraints.yaml` lines 15-19, 45-55 |
| chemistry_soft_penalty column | `08_PARETO_FRONT_ASSIGNMENT.csv` |
| chemistry_flags column | `09_REFERENCE_PROFILE_SCALARIZATION.csv` |
| Flag values | `within_soft_windows`, `Al_plus_Ti_outside_10_14`, `Ni_over_AlTi_outside_2_0_3_2`, `Al_over_Ti_outside_0_6_1_5` |
| Filter type | **Soft** — penalties applied to profile_score, not hard exclusion |

**S3.4 can write:** Chemistry review as soft penalty on profile scores using element ratio windows.

---

## 6. VC Score Table

Source: `docs/final_material_pool_gap_closure/vc_score_table.csv` (extracted from frozen Pareto + profile CSVs)

| VC | O1 | O2 | O3 | O4 | O5 | Front | Primary profile (highest score) |
|---|---|---|---|---|---|---|---|
| VC-1 | 0.844 | 0.945 | 0.349 | 0.979 | 0.75 | 0 | phase_safe (0.835) |
| VC-2 | 1.000 | 0.999 | 0.215 | 0.224 | 0.35 | 1 | high_strength (0.691) |
| VC-3 | 0.748 | 0.539 | 0.646 | 0.619 | 0.35 | 0 | balanced (0.605) |
| VC-4 | 0.541 | 0.457 | 0.751 | 0.979 | 0.35 | 0 | phase_safe (0.672) |
| VC-5 | 0.712 | 0.956 | 0.396 | 0.979 | 0.75 | 0 | phase_safe (0.824) |
| VC-6 | 0.434 | 0.292 | 0.971 | 0.933 | 0.35 | 0 | ductility_safe (0.588) |
| VC-S1 | 1.000 | 0.999 | 0.290 | 0.485 | 0.35 | 1 | high_strength (0.772) |

Full 5-profile scores in `vc_score_table.csv`.

---

## 7. Bibliography

| Key | DOI | Status |
|---|---|---|
| Emmerich2018_MultiobjectiveOptimizationTutorial | 10.1007/s11047-018-9685-y | VERIFIED — can be added to references.bib |
| Merchant2023_ScalingDeepLearningMaterialsDiscovery | 10.1038/s41586-023-06735-9 | VERIFIED — can be added to references.bib |

Al/Ti design window reference: No third-party paper was added yet — existing project references (Joseph2021, Joseph2022, Xu2022) already cover adjacent Al-Co-Cr-Fe-Ni-Ti composition windows.

---

## 8. Writing Verdict

| Item | Status |
|---|---|
| S3.4 can be written at formula level | **YES** — O1-O5 definitions, Pareto objectives, profile descriptions all verified |
| Formulas that CAN be written | O1-O5 direction + source tasks + normalization; Pareto non-dominated sorting; profile qualitative emphasis; chemistry soft penalty |
| Formulas that must be DESCRIBED qualitatively | Exact per-profile weights; exact penalty-to-score mapping |
| Data that CANNOT be written | Final performance claims; "best alloy" language; experimental validation |
| Next Chinese draft | **GO** |
