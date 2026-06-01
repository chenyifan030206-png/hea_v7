# SHAP Visual Design v4 — Report

**Date:** 2026-05-21
**Based on:** v3 prototype, visual fidelity correction

## Visual diff report: YES — `SHAP_VISUAL_DIFF_REPORT_V4.md`

## Figures generated

| Figure | Type | Formats | Size |
|---|---|---|---|
| `shap_HV_high_advanced_intrinsic_panel_v4` | Dual-axis fusion + dependence grid | svg, pdf, 900dpi png | 10.2 × 6.0 in |
| `shap_HV_high_intrinsic_dependence_grid_v4` | 2×3 dependence grid | svg, pdf, 900dpi png | 8.0 × 5.0 in |

## v4 improvements over v3

| Aspect | v3 | v4 |
|---|---|---|
| **Dual-axis** | Single axis — bars dominated | `twiny()` — bars on top axis, scatter on bottom |
| **Colormap** | Washed-out blue-gold | Deep blue `#2C6D9E` → ivory `#F0EEE8` → gold `#C88A2D` |
| **Point visibility** | s=2.8, alpha=0.50, too faint | s=7, alpha=0.72, clearly visible |
| **Bar style** | height=0.55, alpha=0.25 | height=0.48, alpha=0.38 |
| **Colorbar** | Horizontal at bottom | Vertical between fusion panel and dependence grid |
| **Trend line** | Stair-step (np.convolve) | Gaussian-filtered smooth (scipy.ndimage) |
| **In-figure caption** | 3-line italic at bottom | **REMOVED** |
| **Labels** | "r_at, mean" style | "Atomic radius, mean" style |
| **Jitter** | ±0.35, too wide | ±0.17, compact |
| **Legend** | Missing | Trend + median legend in first dependence panel |

## Dual-axis structure: YES — `ax_bee` + `ax_bar = ax_bee.twiny()`

Bottom axis: SHAP value (beeswarm dots). Top axis: mean |SHAP| (background bars). Same y-axis for ranked features.

## Colorbar position: VERTICAL between fusion panel and dependence grid

## In-figure caption: REMOVED

## Colormap clarity: IMPROVED — deep blue to ivory to gold with wider perceptual range

## Manuscript-facing labels: YES — v4 label map with readable scientific names

## Model retraining: NO

## Protected files modified: NO
