# SHAP Visual Diff Report v3 → v4

## Q1. Reference dual x-axis structure

Reference uses `ax_bee.twiny()`: bottom x-axis = SHAP value (beeswarm dots), top x-axis = mean |SHAP| (background bars). Same y-axis for ranked features. This keeps bar scale and SHAP scale independent.

## Q2. v3 dual-axis implementation

**FAIL.** v3 used a single x-axis, drawing bars and scatter on the same scale. This forced SHAP values and mean |SHAP| bars to share one axis, making the bars dominate and the scatter compressed.

## Q3. Bar thickness

**FAIL.** v3 bars were too thick (height=0.55) and alpha too low (0.25), making them look like faint rectangles rather than crisp importance bars.

## Q4. Beeswarm point visibility

**FAIL.** v3 points were too small (s=2.8), alpha too low (0.50), and the colormap too washed-out. Low and high feature values were visually indistinguishable.

## Q5. Colorbar position

**FAIL.** v3 placed colorbar at the bottom of the figure, too small, horizontal orientation, far from the beeswarm data.

## Q6. Dependence panel title overlap

**MARGINAL.** v3 panel titles fit but were too close to the row above.

## Q7. Trend line smoothness

**FAIL.** v3 used `np.convolve` rolling mean which produces stair-step lines. Should use proper LOWESS or Savitzky-Golay filter.

## Q8. In-figure caption

**FAIL.** v3 placed a long 3-line italic caveat at the bottom of the figure. This belongs in the manuscript caption, not inside the figure.

## Q9. Feature labels still code-like

**MARGINAL.** v3 labels like "r_at, mean", "r_met, mean", "VEC" are better than v2 but still look like code variables. Should be "Atomic radius, mean", "Metallic radius, mean", "Valence electron concentration".

## Q10. v4 correction strategy

| Issue | v4 fix |
|---|---|
| Single x-axis | **True dual-axis:** `ax_bee` for SHAP, `ax_bar = ax_bee.twiny()` for mean |SHAP| |
| Thick bars | Bar height 0.48, alpha 0.38 |
| Faint dots | Point size 7, alpha 0.70, improved colormap |
| Colorbar position | Vertical colorbar between left panel and dependence grid |
| Trend line | LOWESS from scipy, or Gaussian-filtered smoother |
| In-figure caption | Removed entirely |
| Labels | Full v4 label map with manuscript-facing names |
