# 01_SOURCE_INVENTORY.md — Data Sources for Figure 1

## Real data sources

### Pareto prioritization (75,885 candidates)
**Path:** `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv`
**Columns used:** Fe, Co, Ni, Cr, Al, Ti, O1 (strengthening benefit), O2 (strength threshold), O3 (ductility safety), O4 (phase compatibility), O5 (applicability boundary), pareto_front_rank, front_membership_flag
**VC matches:** All 7 VCs located in Pareto data

### Model hyperparameters (6 tasks)
**Path:** `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv`
**Fields used:** task, estimator_class, recovered_params, feature_count, confidence, mainline_status

### Feature counts
**Path:** `manuscript/latex/drafts/ch03_methods_source_pack/02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv`
**Fields used:** task, n_features

### VC compositions
**Path:** `manuscript/PROJECT_HANDOFF_LOG.md` Section 6
**Values:** VC-1 through VC-S1 nominal at.% compositions

## Schematic-only assets (no real data available)

| Asset | Reason |
|---|---|
| R0 — Design constraint strip | Conceptual, no quantitative data |
| R1 — Dataset preprocessing pipeline | No real coverage matrix found; schematic only |
| R3B — Profile consensus heatmap | No real reference-profile consensus matrix found in project |
| R4A — Laser cladding schematic | Conceptual schematic; experimental data not yet available |
| R4B — Experimental readouts | Schematic placeholders; no EDS/TEM/XRD data approved for figure use |

## Not used (intentionally excluded)

| Source | Reason |
|---|---|
| HPO best params | HPO excluded per policy (Section 1B) |
| Dev tuning logs | DERIVED_AUDIT only |
| Old CAND shortlist | Old-route excluded |
| Deployment models | Different model families, not manuscript-facing |
