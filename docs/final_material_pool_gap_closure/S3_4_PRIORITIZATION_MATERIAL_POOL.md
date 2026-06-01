# S3.4 Validation-Composition Prioritization — Material Pool

**Date:** 2026-05-29 | **Status:** GO for writing

---

## 1. Candidate Space — VERIFIED

| Item | Value | Source |
|---|---|---|
| Candidate count | **75,885** | `08_PARETO_FRONT_ASSIGNMENT.csv` (75,885 rows) |
| Elements | Fe, Co, Ni, Cr, Al, Ti | `virtual_alloy_constraints.yaml` |
| Step | 1 at.% | config `step_at_percent: 1` |
| Sum constraint | 100 at.% | Standard virtual alloy generation |
| Pool A (mechanism-centered) | Fe[20-28], Co[17-25], Ni[24-34], Cr[14-22], Al[4-8], Ti[2-6] | config lines 8-14 |
| Pool B (high-hardness boundary) | Fe[18-28], Co[15-25], Ni[24-36], Cr[18-24], Al[4-10], Ti[4-8] | config lines 37-43 |
| Hard ratios | Al+Ti [6-14], Al/Ti [0.5-4.0], Ni/(Al+Ti) [2.0-5.0], FeCoNiCr sum [86-94] | config lines 15-19, 45-48 |
| Pool B restrictions | C2 only; high-Ti-high-Cr boundary warning flags | config lines 50-54, 74-75 |
| Artifact path | `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv` | — |

## 2. Evidence Lines — VERIFIED

### 2.1 Strengthening benefit (O1)
- Source tasks: HV regression + HV-high
- Direction: **maximize**
- Normalized: yes — robust percentile scores (column `normalization_notes`)

### 2.2 Strength threshold (O2)
- Source tasks: YS-high + UTS-high
- Direction: **maximize**
- Normalized: yes — percentile scores

### 2.3 Ductility safety (O3)
- Source task: EL-good
- Direction: **maximize**

### 2.4 Phase compatibility (O4)
- Source task: phase-risk
- Direction: **maximize** (O4 = inverse of phase-risk; higher = more phase-compatible)
- Note: `O4_phase_safety` in `07_OBJECTIVE_NORMALIZATION_AND_GROUP_SCORES.csv`

### 2.5 Applicability-domain evidence (O5)
- Source: OOD/calibration indicators
- Direction: bounded (not a maximization objective)
- Role: boundary/penalty, not a Pareto objective in the maximizing sense
- Value: appears as `O5` in Pareto CSV; serves as awareness flag

## 3. Pareto Prioritization — VERIFIED

| Item | Value | Source |
|---|---|---|
| Objectives | O1, O2, O3, O4 (O5 is boundary) | `08_PARETO_FRONT_ASSIGNMENT.csv` columns O1-O5 |
| All directions | maximize | objective definitions |
| Pareto CSV | `08_PARETO_FRONT_ASSIGNMENT.csv` (75,885 rows) | — |
| Pareto front rank | `pareto_front_rank`: 0-2 = non-dominated, 3+ = dominated | column verified |
| Front membership flag | `front_membership_flag`: e.g., `front_0_1_2` | column verified |
| Normalization | Robust percentile scores | `normalization_notes` column |
| Chemistry penalty | `chemistry_soft_penalty` column (soft, not hard filtering) | column verified |
| Crowding/diversity | `crowding_or_diversity_score` column | column verified |

## 4. Reference-Profile Consensus — VERIFIED

| Item | Value | Source |
|---|---|---|
| Profile count | **5** | `09_REFERENCE_PROFILE_SCALARIZATION.csv` |
| Profile names | (1) balanced_strong_tough, (2) high_strength, (3) ductility_safe, (4) phase_safe, (5) exploration_boundary | column `profile_name` |
| Profile score | `profile_score` column — scalarization weight sum | `09_REFERENCE_PROFILE_SCALARIZATION.csv` |
| Consensus data | 379,425 rows (75,885 × 5) | CSV verified |
| Manuscript labels | Balanced, High-strength, Ductility-safe, Phase-conservative, Exploration | per prior audit |

## 5. Validation Composition Selection — VERIFIED

| VC | Fe | Co | Ni | Cr | Al | Ti | Role |
|---|---|---|---|---|---|---|---|
| VC-1 | 25 | 19 | 23 | 23 | 4 | 6 | Pareto-prioritized |
| VC-2 | 18 | 15 | 29 | 24 | 7 | 7 | L1₂-targeted |
| VC-3 | 22 | 15 | 35 | 18 | 5 | 5 | Precipitation-targeted |
| VC-4 | 22 | 21 | 32 | 16 | 4 | 5 | Phase-conservative |
| VC-5 | 24 | 20 | 23 | 23 | 4 | 6 | Local-perturbation |
| VC-6 | 20 | 16 | 34 | 24 | 4 | 2 | Ductility-preserving |
| VC-S1 | 19 | 16 | 28 | 23 | 6 | 8 | Composition-space reference |

Source: `PROJECT_HANDOFF_LOG.md` Section 6.

## 6. Fig. 4 Material Planning

| Panel | Data source | Status |
|---|---|---|
| (a) Candidate-space projection (O1 vs O4) | `08_PARETO_FRONT_ASSIGNMENT.csv` | Real data available |
| (b) Pareto front highlight | Same CSV, `pareto_front_rank` column | Real data available |
| (c) Profile consensus heatmap | `09_REFERENCE_PROFILE_SCALARIZATION.csv` | Real data available |
| (d) VC composition overview | Handoff log VC table | Real data available |

Recommendation: Main text = (a)+(b)+(c). SI = full VC composition matrix.

## 7. S3.4 Writing Boundary

**Allowed in S3.4 Methods:**
- Candidate space definition (elements, ranges, step, sum constraint, pool logic)
- Objective definitions (O1-O5, directions)
- Pareto non-dominated sorting method
- Reference profile definitions
- VC selection logic

**NOT allowed in S3.4:**
- Final VC compositions and roles (→ S4.4 Results)
- Model performance metrics (→ S4.1)
- Experimental validation claims (→ S4.5–S4.7)
- "Best alloy" / "global optimum" claims (→ never)

## 8. Missing / Unclear Items

| Item | Status |
|---|---|
| Exact Pareto implementation (pymoo/scipy/custom) | UNVERIFIED — code path not located |
| Objective normalization method (min-max vs percentile) | PARTIAL — notes say "robust percentile" |
| Whether O5 enters Pareto front or only acts as filter | PARTIAL — appears as score but role is "boundary evidence" |
| VC selection: automated rule vs. manual review | PARTIAL — selection pathway not fully audited |
