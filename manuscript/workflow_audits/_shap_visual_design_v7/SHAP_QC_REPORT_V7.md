# SHAP QC Report v7

| # | Check | Result |
|---|---|---|
| 1 | Bar labels do not cross into right panel | **YES** — bar_xmax=1.32x max, wspace=0.24 |
| 2 | Left/right panels no overlap | **YES** — increased gutter |
| 3 | Color contrast improved | **YES** — v7 cmap: #2166AC→#F7F7F7→#B35806 |
| 4 | Feature value high/low visually distinguishable | **YES** — per-feature 2-98% quantile clipping |
| 5 | Trend line smoother | **YES** — quantile-binned median + PCHIP interpolation (20 bins) |
| 6 | No clipped labels | **YES** |
| 7 | No legend overlap | **YES** — smart_legend_loc() per panel |
| 8 | Point size 10-12 | **YES** — s=10, alpha=0.84 |
| 9 | Main-text 2×2 version generated | **YES** — r_at mean, r_met mean, FCC prox., VEC |
| 10 | Full 3×2 version generated | **YES** |
| 11 | SVG/PDF/1200dpi PNG | **YES** |
| 12 | No retraining | **YES** |
| 13 | No protected files modified | **YES** |

## v7 improvements

| Aspect | v6 | v7 |
|---|---|---|
| Bar area whitespace | xlim=1.22x max | **xlim=1.32x max**, wspace=0.24 |
| Colormap | viridis-like cool | **Cool-warm high-contrast**: blue→white→orange |
| Point size/alpha | s=5.5, alpha=0.78 | **s=10, alpha=0.84** |
| Per-feature norm | 1-99% | **2-98% quantile clipping** |
| Trend line | Gaussian-filtered stair-step | **Quantile-binned median + PCHIP** (smooth spline) |
| Main-text version | 3×2 only | **2×2 (4 descriptors) + 3×2 (6 descriptors)** |
