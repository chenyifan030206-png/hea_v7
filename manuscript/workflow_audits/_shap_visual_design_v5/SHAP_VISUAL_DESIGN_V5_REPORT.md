# SHAP Visual Design v5 — Final Report

**Date:** 2026-05-21
**Based on:** v4 visual fidelity correction → v5 refinement

## Layout audit: YES — `SHAP_VISUAL_LAYOUT_AUDIT_V5.md`

## Abbreviation map: YES — `ABBREVIATION_MAP_V5.md`

## Figures generated

| Figure | DPI | Formats |
|---|---|---|
| `shap_HV_high_advanced_intrinsic_panel_v5` | 1200 png, 300 svg/pdf | 3 files |
| `shap_HV_high_intrinsic_dependence_grid_v5` | 1200 png, 300 svg/pdf | 3 files |

## v5 improvements

| Aspect | v4 | v5 |
|---|---|---|
| **Beeswarm type** | Constant jitter | **Density-aware bin-stacked** — thick at high-density, thin at tails |
| **Bar/point separation** | Mixed | Bar = #C5D3E0, alpha=0.55; scatter = blue-gold cmap; clear contrast |
| **Bar value annotation** | None | **Mean \|SHAP\| annotated at bar end** (4 digits) |
| **Feature labels** | "Atomic radius, mean" | **Abbreviated**: "r_at mean", "G std", "delta", "FCC prox." |
| **Center colorbar** | 35% height, cramped | **50% height**, thin, proper Low/High labels |
| **Per-panel colorbar** | None | **Each dependence panel has inset colorbar** |
| **Per-panel legend** | First panel only | Trend+Median legend in first panel; per-panel colormap |
| **Truncation** | 3+ labels truncated | **Resolved** — abbreviations fit |
| **wspace/hspace** | Tight | Relaxed — no label overlap |
| **PNG DPI** | 900 | **1200** |

## Model retraining: NO
## Protected files modified: NO
