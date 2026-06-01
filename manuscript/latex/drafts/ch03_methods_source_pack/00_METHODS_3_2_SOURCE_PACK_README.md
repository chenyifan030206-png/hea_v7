# 00_METHODS_3_2_SOURCE_PACK_README.md — Methods 3.2 Source Pack

**Date:** 2026-05-19
**Purpose:** Consolidate all source data, hyperparameter provenance, and claim boundaries needed to draft Methods Section 3.2 (Feature-optimized surrogate modelling).

## Data sources used

| Source | What |
|---|---|
| `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv` | HIGH-confidence hyperparameters for all 6 tasks |
| `reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv` | Final model composition with sealed_metric values |
| `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md` | Section 3.2 framework, logic chain, claim boundaries |
| `manuscript/workflow_audits/_ml_hyperparameter_provenance_recovery_v1/11_MANUSCRIPT_USE_BOUNDARY.md` | Allowed/forbidden manuscript uses of hyperparameter data |
| `manuscript/workflow_audits/_mainline_policy_update_v1/02_HPO_EXCLUSION_POLICY.md` | HPO exclusion from manuscript |
| `manuscript/workflow_audits/_ml_gap_closure_execution_v1/` | Feature optimization before/after, OOF error data |

## Files in this pack

| File | Content |
|---|---|
| `00_METHODS_3_2_SOURCE_PACK_README.md` | This file |
| `01_MODEL_TASKS_AND_ROLES.md` | Task-to-evidence-line mapping |
| `02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv` | Model families + recovered hyperparameters |
| `03_ALLOWED_METHODS_3_2_CLAIMS.md` | What Methods 3.2 can say |
| `04_FORBIDDEN_METHODS_3_2_CLAIMS.md` | What Methods 3.2 must not say |
| `05_SI_TABLE_PLAN.md` | SI hyperparameter table plan |
| `SOURCE_TRACE_MAP.csv` | Source trace |

## Section 3.2 drafting readiness: READY

All source data is available at HIGH confidence. Claim boundaries are defined. Hyperparameter provenance is documented. The section can be drafted following the framework plan, using the data in this pack.
