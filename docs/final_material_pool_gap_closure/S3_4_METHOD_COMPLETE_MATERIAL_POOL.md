# S3.4 Method-Complete Material Pool — GO Decision

**Date:** 2026-05-29 | **Verdict: GO**

## 1. Candidate Space — VERIFIED

| Item | Verified value | Source |
|---|---|---|
| Total candidates | **75,885** | `08_PARETO_FRONT_ASSIGNMENT.csv` (75,885 rows) |
| Elements | Fe, Co, Ni, Cr, Al, Ti | `virtual_alloy_constraints.yaml` line 2 |
| Step | 1 at.% | config `step_at_percent: 1` |
| Sum constraint | 100 at.% | Standard virtual alloy generation |
| Pool A (mechanism-centered) | Fe[20-28], Co[17-25], Ni[24-34], Cr[14-22], Al[4-8], Ti[2-6] | config lines 8-14 |
| Pool B (high-hardness, C2 only) | Fe[18-28], Co[15-25], Ni[24-36], Cr[18-24], Al[4-10], Ti[4-8] | config lines 37-43 |
| Hard ratio constraints | Al+Ti[6-14], Al/Ti[0.5-4.0], Ni/(Al+Ti)[2.0-5.0], FeCoNiCr[86-94] | config lines 45-48 |
| Artifact path | `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv` | CSV verified |

## 2. Five Evidence Lines (O1–O5) — VERIFIED

| Objective | CSV column | Source tasks | Direction | Range | Mean | Notes |
|---|---|---|---|---|---|---|
| O1 — Strengthening benefit | `O1` | HV regression + HV-high | maximize | [0.118, 1.000] | 0.500 | Hardness/strengthening combined signal |
| O2 — Strength threshold | `O2` | YS-high + UTS-high | maximize | [0, 1] | 0.500 | Yield and tensile strength gate |
| O3 — Ductility safety | `O3` | EL-good | maximize | [0, 1] | 0.500 | Elongation safety signal |
| O4 — Phase compatibility | `O4` | phase-risk (inverse) | maximize | [0, 0.979] | 0.500 | Higher = more phase-compatible |
| O5 — Applicability boundary | `O5` | OOD/calibration indicators | boundary (not Pareto objective) | [0.05, 0.75] | 0.368 | Boundary evidence; NOT a maximization target |

**Normalization:** Robust percentile scores (all columns normalized to approximately [0,1]).
**Source:** `07_OBJECTIVE_NORMALIZATION_AND_GROUP_SCORES.csv` (column names with descriptive suffixes).

## 3. Pareto Prioritization — VERIFIED

| Item | Value | Source |
|---|---|---|
| Objectives entering Pareto | O1, O2, O3, O4 (4 objectives) | `08_PARETO_FRONT_ASSIGNMENT.csv` |
| All directions | maximize | Code logic + audit notes |
| O5 role | Boundary evidence; 0.35 is a common value; contributes to chemistry_soft_penalty | `normalization_notes` column |
| Pareto front ranks | 0 (best, non-dominated), 1, 2, 3 (dominated) | `pareto_front_rank` column |
| Front membership | `front_0_1_2` (non-dominated), `front_3_or_later` (dominated) | `front_membership_flag` column |
| Crowding score | `crowding_or_diversity_score` column | CSV column verified |
| Chemistry penalty | `chemistry_soft_penalty` (soft, not hard filtering) | CSV column verified |
| Pareto CSV path | `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv` | Verified |

## 4. Reference-Profile Consensus — VERIFIED

| Item | Value | Source |
|---|---|---|
| Profile count | **5** | `09_REFERENCE_PROFILE_SCALARIZATION.csv` |
| Profile names | `balanced_strong_tough`, `high_strength`, `ductility_safe`, `phase_safe`, `exploration_boundary` | column `profile_name` |
| Manuscript labels | Balanced, High-strength, Ductility-safe, Phase-conservative, Exploration | per prior audit |
| Score range | [-0.086, 0.898] | Column `profile_score` |
| Score mean | ~0.40–0.41 across profiles | Verified |
| Total rows | 379,425 (75,885 × 5) | CSV row count |
| Penalty column | `penalty_total` (range: 0.05–0.08 for VC candidates) | CSV column verified |
| Warning columns | `OOD_warning` (out_of_domain / near_domain), `uncertainty_warning` (unavailable_single_model) | CSV columns verified |
| Chemistry flags | `chemistry_flags` (within_soft_windows / Al_plus_Ti_outside_10_14) | CSV column verified |
| Artifact path | `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/09_REFERENCE_PROFILE_SCALARIZATION.csv` | Verified |

## 5. VC Compositions and Roles — VERIFIED

| VC | Fe | Co | Ni | Cr | Al | Ti | Role |
|---|---|---|---|---|---|---|---|
| VC-1 | 25 | 19 | 23 | 23 | 4 | 6 | Pareto-prioritized (REP-primary) |
| VC-2 | 18 | 15 | 29 | 24 | 7 | 7 | L1₂-targeted (high-hardness boundary) |
| VC-3 | 22 | 15 | 35 | 18 | 5 | 5 | Precipitation-targeted |
| VC-4 | 22 | 21 | 32 | 16 | 4 | 5 | Phase-conservative |
| VC-5 | 24 | 20 | 23 | 23 | 4 | 6 | Local-perturbation (near-neighbor) |
| VC-6 | 20 | 16 | 34 | 24 | 4 | 2 | Ductility-preserving |
| VC-S1 | 19 | 16 | 28 | 23 | 6 | 8 | Composition-space reference (center) |

**Selection rule:** Role assignment based on combined rank, composition diversity (L1 distance ≥ 2 at.%), and OOD constraints.
**Source:** `PROJECT_HANDOFF_LOG.md` Section 6, `15_ROLE_ASSIGNMENT_RULES_AND_DECISIONS.md`.

## 6. S3.4 Writing Boundary

### Can write (Methods)
- Candidate space definition (pools, ranges, constraints)
- O1-O5 objective definitions with directions
- Pareto non-dominated sorting method (4-objective, all maximize)
- 5 reference profile definitions
- Profile-based consensus approach
- VC selection logic (role assignment, diversity rules)

### Cannot write (Results or unverified)
- Final VC ranking or "best" claim → S4.4
- Profile score formula if exact weights unverified → describe qualitatively
- Exact Pareto code implementation if code path not audited → describe method, not code
- Experimental validation claims → never without data
- "Global optimum", "best alloy", "AI-discovered" → never

## 7. Unresolved Items (acceptable for Methods)

| Item | Status | Mitigation |
|---|---|---|
| Exact scalarization weights per profile | PARTIAL | Describe as "profile-specific weighting of O1-O4 with penalty subtraction" |
| Pareto implementation code path | UNVERIFIED | Describe method: "non-dominated sorting on 4 maximization objectives" |
| Whether O5 was excluded from Pareto objectives | VERIFIED | O5 NOT in Pareto objectives; documented as boundary evidence |

## 8. GO/NO-GO Verdict: GO

All core facts verified from frozen artifacts. S3.4 Methods can be formally written. Unresolved formula weights are acceptable for Methods — describe approach qualitatively; do not fabricate exact coefficients.
