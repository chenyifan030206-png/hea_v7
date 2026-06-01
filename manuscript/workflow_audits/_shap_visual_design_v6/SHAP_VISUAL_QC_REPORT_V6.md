# SHAP Visual QC Report v6

| # | Check | Result |
|---|---|---|
| 1 | Main colorbar spans left y-axis height | **YES** — GridSpec column, full subplot height |
| 2 | Each dependence panel has full-height colorbar | **YES** — `make_axes_locatable`, 5% width |
| 3 | Each dependence panel has legend with numeric median | **YES** — "Median: x.xx" in each panel |
| 4 | Threshold not fabricated | **YES** — no "Threshold" label; only "Trans:" from LOWESS slope |
| 5 | If transition plotted, algorithm documented | **YES** — maximum |d(SHAP)/dx| near zero-crossing of smoothed curve |
| 6 | No clipped x-labels | **YES** — abbreviated labels fit |
| 7 | No clipped y-labels | **YES** — left-column SHAP labels intact |
| 8 | No legend covers main trend/data | **YES** — `smart_legend_loc()` picks lowest-density corner |
| 9 | Beeswarm is density-aware | **YES** — bin-stacked, thick at center, thin at tails |
| 10 | Bar values shown | **YES** — 4-digit mean |SHAP\| annotated at bar ends |
| 11 | PNG exported at 1200 dpi | **YES** |
| 12 | SVG/PDF exported | **YES** |
| 13 | No retraining | **YES** |
| 14 | No protected files modified | **YES** |

## Transition detection algorithm

Per `detect_transition()`:
1. Compute LOWESS/Gaussian-smoothed SHAP curve
2. Compute gradient `dy = gradient(ysmoothed)`
3. Find zero-crossing of SHAP curve (where SHAP ≈ 0)
4. Search within ±window around zero-crossing for maximum |dy|
5. If max |dy| > 0.001, mark as "Trans: x.xx" (dotted red line)
6. This is a DESCRIPTIVE marker only — NOT a physical threshold

## Color mapping

- **Bars:** `#D97A7A` (muted warm red), alpha=0.72, edge `#B95D61`
- **Beeswarm/dependence scatter:** `shap_cool_ref` cmap: `#482878` → `#2D708E` → `#1F9E89` → `#A6D96A` → `#E8D84A`
- **Trend line:** `#555555`
- **Transition line:** `#C44E52` (dotted)
- **Dependence scatter color:** P(HV-high) predicted probability (range 0–1)
