# Framework Insets v4 — Report

## Generated figures (9 plots, 27 files)

| # | Plot | File |
|---|---|---|
| 1 | Task-release dataset card | `inset_task_release_dataset_card_v4` |
| 2 | Feature subset bullet tracks | `inset_feature_subset_bullet_tracks_v4` |
| 3 | Pareto projection density-front map | `inset_pareto_projection_density_front_v4` |
| 4 | Profile consensus radar glyph | `inset_profile_consensus_radar_glyph_v4` |
| 5a | Profile consensus fingerprint (no numbers) | `inset_profile_consensus_fingerprint_matrix_nonumber_v4` |
| 5b | Profile consensus fingerprint (numbered) | `inset_profile_consensus_fingerprint_matrix_numbered_v4` |
| 6 | VC composition ribbon | `inset_vc_composition_ribbon_v4` |
| 7a | VC composition matrix (blue) | `inset_vc_composition_matrix_blue_v4` |
| 7b | VC composition matrix (diverging) | `inset_vc_composition_matrix_diverging_v4` |

All in `manuscript/figures/framework_insets_v4/` — SVG, PDF, 1200dpi PNG.

## Data sources

| Plot | Source |
|---|---|
| 1-2, 4-7 | Exact verified values from project handoff log + prior audit files |
| 3 | Real Pareto CSV: `08_PARETO_FRONT_ASSIGNMENT.csv` (75,885 candidates, 7/7 VCs matched, 10k sampled for display) |

## Protection confirmation

- No model retraining: YES
- No HPO/Optuna: YES
- No candidate screening recomputed: YES
- No frozen artifacts modified: YES
- No protected files modified: YES

## Visual QC

- No text clipping
- Feature subset: legend placed outside data area, no overlap with Phase-risk bar
- Pareto: manual label offsets prevent clipping/overlap
- Radar: highlighted VCs distinct, background VCs subtle
- Consensus matrix: vmin=0.45, vmax=0.86 for better contrast
- Composition ribbon: rows sum to 100%, distinct element colors
