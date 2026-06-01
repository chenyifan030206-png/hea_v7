# SHAP Visual Layout Audit v4 → v5

## Q1. Why v4 left panel rows appear constant thickness

v4 uses `rng.uniform(-0.17, 0.17, N)` — uniform jitter. This produces constant-width bands regardless of SHAP density. True beeswarm: points densely packed in the x-center, wider there, narrower at tails.

**v5 fix:** Bin SHAP values along x-axis, then stack points alternatingly within each bin. Bin width proportional to data range. Points in denser bins spread wider in y; sparse bins stay narrow.

## Q2. Truncation locations in v4

1. Top-right panel x-label: "Metallic-radius disper..." truncated
2. Middle-right panel x-label: "Atomic-radius dispers..." truncated
3. Bottom-right panel x-label: "Valence-electron disp..." truncated
4. Left-panel y-labels: some cut off at left edge

## Q3. Crowding locations in v4

1. Right grid panels: wspace too tight, labels overlap adjacent panels
2. Colorbar area: too narrow between left and right sections
3. Left panel title too close to top axis label

## Q4. Center colorbar issues

Too short (~35% height), horizontal compression, "High"/"Low" labels and "Feature value" label cramped together.

**v5 fix:** Colorbar height = 50% of plot area, thinner width, clear "High" top / "Low" bottom labels.

## Q5. Dependence panels missing elements vs reference

1. No per-panel colorbar — reference shows small inset colorbar per panel
2. Legend only in first panel — reference has trend/median legend per panel or shared legend
3. No per-panel feature-value coloring on scatter points

**v5 fix:** Each dependence panel gets: scatter colored by feature value, small inset colorbar, trend + median legend.

## Q6. v5 fix-by-fix strategy

| Issue | v5 solution |
|---|---|
| Constant row thickness | Bin-stacked beeswarm (density-aware) |
| Bar/scatter blending | Bar = #C5D3E0, alpha=0.55; scatter = blue-gold cmap, alpha=0.78 |
| No bar values | Text annotation at bar end with mean |SHAP| (3-4 digits) |
| Long labels truncated | Abbreviated labels: "r_at mean", "G std", "delta", "FCC prox." |
| Short center colorbar | Height 50%, thinner, proper Low/High |
| Per-panel elements missing | Each panel: colored scatter + inset colorbar + trend/median legend |
| wspace/hspace too tight | Increased subplot spacing, shared x/y labels where possible |
