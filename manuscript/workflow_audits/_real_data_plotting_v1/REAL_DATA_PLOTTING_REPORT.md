# HEA_v7 Real-Data Plotting Stage 1 — Report

**Date:** 2026-05-19
**Status:** Draft plots for user review

## Plots generated (11 plots × 2 formats = 22 files)

| Plot | Inset version | Standalone version | Real data? | Suggested placement |
|---|---|---|---|---|
| Feature subset size | ✓ | ✓ | YES | Figure 1 inset C + SI |
| Pareto projection (O1 vs O4) | ✓ | ✓ | YES (75,885 candidates) | Figure 1 inset D |
| Profile consensus heatmap | ✓ | ✓ | YES (35 VC×profile scores) | Figure 1 inset D |
| SHAP HV-high (top 12) | — | ✓ | YES (530 samples) | SI |
| SHAP YS-high (top 12) | — | ✓ | YES (1,067 samples) | SI |
| SHAP UTS-high (top 12) | — | ✓ | YES (538 samples) | SI |
| SHAP EL-good (top 12) | — | ✓ | YES (617 samples) | SI |
| SHAP comparative overview | — | ✓ | YES (cross-task) | Main text 4.3 |

## Data sources

| Plot | Primary data | Rows | Key columns |
|---|---|---|---|
| Feature subsets | `02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv` | 6 | task, n_features |
| Pareto projection | `08_PARETO_FRONT_ASSIGNMENT.csv` | 75,885 | O1, O4, pareto_front_rank |
| Profile consensus | `09_REFERENCE_PROFILE_SCALARIZATION.csv` | 379,425 | profile_name, profile_score |
| SHAP per-task | `models/.../*__v2_refreeze_candidate.joblib` + `X_all_active.parquet` | 530–1,067 | SHAP values |

## VC matching (all plots)

7/7 VCs matched in Pareto data; 7/7 VCs matched in profile consensus (35 VC×profile scores across 5 profiles).

## Suggested placement

### Main text
- **Figure 1:** feature subset size (inset), Pareto projection (inset), profile consensus heatmap (inset)
- **Section 4.3:** SHAP comparative overview heatmap

### Supplementary Information
- Standalone versions of all Figure 1 insets
- Per-task SHAP mean |SHAP| bar charts (HV-high, YS-high, UTS-high, EL-good)
- Feature subset size standalone

## Items NOT plotted (with reasons)

| Item | Reason |
|---|---|
| Virtual/candidate space simplex/ternary | Not requested by user; Pareto projection covers the candidate space |
| SHAP beeswarm per task | Too dense for main-text; bar charts more readable |
| HV regression SHAP | Regression SHAP less interpretable without careful feature engineering; deferred |
| Phase-risk SHAP | 9-output multilabel — needs careful design; deferred |
| Experimental panels | No real experimental data available |

## Items needing user decision

1. **SHAP comparative heatmap in main text vs SI:** The cross-task heatmap is information-dense and may fit Section 4.3 (Descriptor interpretation). User should confirm placement.

2. **Profile names in heatmap:** Currently using "Balanced", "High-strength", "Ductility-safe", "Phase-conserv.", "Exploration". User may want different labels.

3. **Pareto axis labels:** Using "Strengthening benefit" and "Phase compatibility" (O1 vs O4). Confirmed correct per content verification audit.

4. **Font sizes:** 5.5–8 pt designed for ~183 mm two-column width. User should verify readability at target journal size.

## Protection confirmation

- No models retrained
- No HPO/Optuna run
- No candidate screening
- No rankings modified
- No datasets, releases, or frozen artifacts modified
- All model loading was read-only (`joblib.load` + `get_params` / `shap.TreeExplainer`)
- All scripts saved only to audit directory
- All plot outputs saved only to `manuscript/figures/real_data_plots_v1/`
