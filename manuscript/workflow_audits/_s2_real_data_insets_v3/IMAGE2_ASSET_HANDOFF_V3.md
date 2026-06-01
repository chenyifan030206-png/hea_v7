# Image2 Asset Handoff v3

## Must insert exactly (no redraw)

| Asset | File | Position |
|---|---|---|
| Data release count table | `s2_data_release_counts_table_embed_v3` | Left column, data foundation section |
| Feature subset | `s2_feature_subset_embed_v3` | Middle column, feature engineering section |
| Pareto projection | `s2_pareto_projection_embed_v3` | Right column, candidate screening section |
| Profile consensus (heatmap recommended) | `s2_profile_consensus_heatmap_embed_v3` | Right column, consensus section |
| VC composition matrix (contrast recommended) | `s2_vc_composition_matrix_contrast_embed_v3` | Right column, composition section |

## Alternatives (available but not primary)

| Alternative | Reason |
|---|---|
| Profile consensus radar (`s2_profile_consensus_radar_embed_v3`) | Radar may be too crowded in small S2 panel; use heatmap |
| VC composition blue (`s2_vc_composition_matrix_blue_embed_v3`) | Blue palette blends with S2 navy theme; contrast better for readability |

## Standalone only (do not embed)

All standalone versions are for inspection only. Do not embed in S2 framework.

## Should never be redrawn by Image2

- These assets use real project data (75,885 candidates, 7 VCs, confirmed at.% compositions, audited profile scores).
- Image2 must not regenerate, redraw, or reinterpret any data-bearing panel.
- Image2 may only place the embed SVG assets and apply minor cropping/scaling.
- If any asset doesn't fit, report to user — do not replace with a fake.

## Recommended final set

1. `s2_data_release_counts_table_embed_v3` — data foundation
2. `s2_feature_subset_embed_v3` — feature engineering
3. `s2_pareto_projection_embed_v3` — candidate screening
4. `s2_profile_consensus_heatmap_embed_v3` — profile consensus (heatmap over radar)
5. `s2_vc_composition_matrix_contrast_embed_v3` — VC composition (contrast over blue)
