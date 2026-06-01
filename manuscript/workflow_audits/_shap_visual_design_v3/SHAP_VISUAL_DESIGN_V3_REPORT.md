# SHAP Visual Design v3 — Final Report

**Date:** 2026-05-21
**Environment:** hea_v7 conda (see `environment_log.txt`)

## Documents read
1. `SHAP_INTERPRETATION_PROTOCOL_RECOMMENDATION.md`
2. `SHAP_RANDOMNESS_SOURCE_AUDIT.md`
3. `SHAP_SEED_STABILITY_AUDIT.md`
4. `SHAP_CONTEXT_RISK_AUDIT.md`
5. `SHAP_INTRINSIC_DESCRIPTOR_SUMMARY.csv`
6. `SHAP_FEATURE_GROUP_MAP.csv`
7. `MANUSCRIPT_FEATURE_LABEL_MAP.csv`
8. `SHAP_VISUAL_DESIGN_RESEARCH.md`
9. `SHAP_INTRINSIC_PLOTTING_V2_REPORT.md`
10. Task specification (served as advanced guide; external file not found)

## External web access: NO
All work based on local project files and frozen models.

## Model retraining: NO
## Model modification: NO
## Feature deletion from model: NO
## Plot filtering only: YES

## Figures generated

| Figure | Type | Formats |
|---|---|---|
| `shap_HV_high_advanced_intrinsic_panel_v3` | Fusion panel (bar + beeswarm + dependence grid) | svg, pdf, 900dpi png |
| `shap_HV_high_intrinsic_dependence_grid_v3` | 2×3 dependence grid | svg, pdf, 900dpi png |

## Data sources
- Frozen model: `models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib`
- Feature data: `data/features/performance_hv_high_cls/X_all_active.parquet`
- SHAP: TreeExplainer exact, seed=42, 1500 explanation samples
- Labels: `MANUSCRIPT_FEATURE_LABEL_MAP_V3.csv`
- Intrinsic filter: 114 intrinsic features (120 total, 6 context excluded)

## Why this is better than v2 bar charts

| Aspect | v2 bar chart | v3 advanced panel |
|---|---|---|
| SHAP direction (+/-) | Not shown | **Beeswarm scatter shows per-sample direction** |
| SHAP distribution | Not shown | **Shows consistency/spread across samples** |
| Feature value context | Not shown | **Color gradient: blue→gold** |
| Functional form (dependence) | Not shown | **6 mini-panels with trend lines** |
| Global + local fusion | Not shown | **Bars (global) + scatter (local) on shared axis** |
| Figure area efficiency | Low | High — three information layers in one figure |

## Evidence lines not yet covered

| Line | Status | What's needed |
|---|---|---|
| Strength threshold | SHAP data ready, intrinsic-only | Needs user decision on main-text vs SI |
| Ductility safety | SHAP data ready, intrinsic-only | Needs user decision on main-text vs SI |
| Phase compatibility | No SHAP computed | Needs multi-output aggregation design |
| Applicability domain | Not SHAP-based | Needs separate AD visualization |

## Protection confirmation

| Check | Status |
|---|---|
| Model retraining | NO |
| HPO/Optuna | NO |
| Candidate screening | NO |
| Datasets modified | NO |
| Frozen artifacts modified | NO |
| references.bib modified | NO |
| LaTeX sections modified | NO |
