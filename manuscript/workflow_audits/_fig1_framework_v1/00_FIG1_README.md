# 00_FIG1_README.md — Figure 1 Framework Draft v1

**Date:** 2026-05-19
**Task:** Create real-data-driven Figure 1 framework draft for the multi-objective collaborative screening workflow.

## Assets generated (22 files)

| Asset | Type | Real data? |
|---|---|---|
| `R2_feature_counts` (svg/pdf/png) | Bar chart | YES — from Methods 3.2 source pack |
| `R2_model_workbench` (svg/pdf/png) | Schematic + real data | YES — hyperparameters from provenance recovery |
| `R3_pareto_scatter` (svg/pdf/png) | Scatter | YES — 30k sampled from 75,885 Pareto candidates |
| `R3_profile_consensus` (svg/pdf/png) | Heatmap | SCHEMATIC — no real consensus matrix |
| `R3_vc_composition_matrix` (svg/pdf/png) | Heatmap | YES — VC compositions from project framework |
| `R4_laser_cladding_schematic` (svg/pdf/png) | Schematic | Schematic only |
| `Fig1_framework_draft_v1` (svg/pdf/png) | Composite 18×10.5 inches | Mixed — real data + schematics |
| `Fig1_caption_draft.md` | Caption text | N/A |

## Real data sources used

1. **Pareto data:** `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv` — 75,885 candidates, 5 objectives (O1-O5), Pareto front ranks, front membership flags
2. **Model hyperparameters:** `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv` — 6 tasks, HIGH confidence
3. **Feature counts:** `manuscript/latex/drafts/ch03_methods_source_pack/02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv`
4. **VC compositions:** `manuscript/PROJECT_HANDOFF_LOG.md` Section 6 — VC-1 through VC-S1 nominal at.%

## Composite figure paths

- `manuscript/figures/fig1_framework_v1/Fig1_framework_draft_v1.svg`
- `manuscript/figures/fig1_framework_v1/Fig1_framework_draft_v1.pdf`
- `manuscript/figures/fig1_framework_v1/Fig1_framework_draft_v1.png` (900 dpi)

## Forbidden term scan: CLEAN

Zero occurrences of CAND, REP-CAND, old route, global optimum, best alloy, optimum alloy, AI-discovered, HPO, Optuna in all visible labels.
