# S2 Visual-Design Codex Report

## 1. Executive verdict

Recommended immediate S2 framework candidates:
- `A_records_lollipop_styleA`
- `B_feature_pool_gauge_styleA`
- `C_pareto_clean_scatter_styleA`
- `D_profile_heatmap_styleA or D_profile_radar_styleB`
- `E_vc_composition_stacked_styleA`
- `F_task_evidence_bracket_styleB`

These are visualization prototypes, not a scientific workflow modification. The Pareto panels use existing project Pareto data; other panels use the verified constants supplied for this pass.

## 2. Files read

- `manuscript/workflow_audits/_s2_real_data_insets_v3/make_s2_insets_v3.py`
- `manuscript/workflow_audits/_s2_real_data_insets_v3/S2_ASSET_MANIFEST_V3.csv`
- `reports/derived_rep_cand_v1/08_PARETO_FRONT_ASSIGNMENT.csv`
- `reports/derived_rep_cand_v1/09_REFERENCE_PROFILE_SCALARIZATION.csv`
- `manuscript/PROJECT_HANDOFF_LOG.md`

## 3. Files generated

- `manuscript/figures/s2_visual_design_codex_v1/svg/A_records_lollipop_styleA.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/A_records_lollipop_styleA.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/A_records_lollipop_styleA.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/A_records_capsules_styleB.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/A_records_capsules_styleB.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/A_records_capsules_styleB.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/B_feature_pool_gauge_styleA.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/B_feature_pool_gauge_styleA.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/B_feature_pool_gauge_styleA.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/B_feature_radial_gauges_styleB.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/B_feature_radial_gauges_styleB.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/B_feature_radial_gauges_styleB.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/C_pareto_clean_scatter_styleA.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/C_pareto_clean_scatter_styleA.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/C_pareto_clean_scatter_styleA.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/C_pareto_hexbin_styleB.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/C_pareto_hexbin_styleB.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/C_pareto_hexbin_styleB.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/D_profile_heatmap_styleA.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/D_profile_heatmap_styleA.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/D_profile_heatmap_styleA.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/D_profile_radar_styleB.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/D_profile_radar_styleB.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/D_profile_radar_styleB.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/D_profile_score_strips_styleC.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/D_profile_score_strips_styleC.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/D_profile_score_strips_styleC.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/E_vc_composition_stacked_styleA.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/E_vc_composition_stacked_styleA.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/E_vc_composition_stacked_styleA.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/E_vc_composition_heatmap_styleB.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/E_vc_composition_heatmap_styleB.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/E_vc_composition_heatmap_styleB.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/E_vc_composition_donut_glyphs_styleC.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/E_vc_composition_donut_glyphs_styleC.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/E_vc_composition_donut_glyphs_styleC.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/F_task_evidence_alluvial_styleA.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/F_task_evidence_alluvial_styleA.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/F_task_evidence_alluvial_styleA.png`
- `manuscript/figures/s2_visual_design_codex_v1/svg/F_task_evidence_bracket_styleB.svg`
- `manuscript/figures/s2_visual_design_codex_v1/pdf/F_task_evidence_bracket_styleB.pdf`
- `manuscript/figures/s2_visual_design_codex_v1/png/F_task_evidence_bracket_styleB.png`
- `manuscript/workflow_audits/_s2_visual_design_codex_v1/S2_VISUAL_DESIGN_CODEX_MANIFEST.json`

## 4. Environment used

- Python executable: `C:\Users\user\.conda\envs\hea_v7\python.exe`
- Conda environment: `hea_v7`
- Conda prefix: `C:\Users\user\.conda\envs\hea_v7`
- Platform: `Windows-10-10.0.19045-SP0`

## 5. Packages available / missing

- Available: matplotlib, numpy, pandas, plotly, scipy
- Missing optional packages: PyComplexHeatmap, adjustText, cmcrameri, colorcet, mpltern, scienceplots, upsetplot
- Fallback used: Matplotlib-only implementation for optional design features; manual label offsets for VC labels because `adjustText` was missing.

## 6. Plot-by-plot table

| Plot name | Data used | Visualization type | Recommended placement | Claim risk | Notes |
|---|---|---|---|---|---|
| `A_records_lollipop_styleA` | verified task-release sample counts | records card + proportional lollipop | left/data foundation inset | low | Most compact count summary. |
| `A_records_capsules_styleB` | verified task-release sample counts | ranked capsule bars | left/data foundation alternate | low | Useful if vertical space is tight. |
| `B_feature_pool_gauge_styleA` | verified feature subset counts + ~180 active pool | baseline-pool gauge bars | feature selection inset | low | Directly communicates selected-from-shared-pool. |
| `B_feature_radial_gauges_styleB` | verified feature subset counts + ~180 active pool | small-multiple radial gauges | feature selection alternate | low | More graphic; less precise than bars. |
| `C_pareto_clean_scatter_styleA` | real Pareto CSV: reports/derived_rep_cand_v1/08_PARETO_FRONT_ASSIGNMENT.csv | candidate cloud + source Pareto highlight + VC markers | candidate prioritization inset | medium | Uses source front ranks; no front recomputation. |
| `C_pareto_hexbin_styleB` | real Pareto CSV: reports/derived_rep_cand_v1/08_PARETO_FRONT_ASSIGNMENT.csv | hexbin density + Pareto/VC overlay | candidate prioritization alternate | medium | Density is visual aggregation only. |
| `D_profile_heatmap_styleA` | verified reference-profile consensus scores | compact annotated heatmap | consensus evidence inset | low | Highest readability. |
| `D_profile_radar_styleB` | verified reference-profile consensus scores | radar profile glyph | consensus alternate | low-medium | Good for shape comparison; less exact. |
| `D_profile_score_strips_styleC` | verified reference-profile consensus scores | mini horizontal score strips | consensus alternate | low | Compact dashboard-like option. |
| `E_vc_composition_stacked_styleA` | verified nominal VC at.% compositions | 100% stacked composition bars | composition inset | low | Best composition-specific encoding. |
| `E_vc_composition_heatmap_styleB` | verified nominal VC at.% compositions | compact composition heatmap | composition alternate | low | Matrix backup with readable values. |
| `E_vc_composition_donut_glyphs_styleC` | verified nominal VC at.% compositions | composition glyphs | composition alternate | low-medium | Visual summary; should remain secondary. |
| `F_task_evidence_alluvial_styleA` | verified task-to-evidence mapping | static alluvial-style flow | workflow mapping inset | low | Equal widths, visual only. |
| `F_task_evidence_bracket_styleB` | verified task-to-evidence mapping | bracket-flow schematic | workflow mapping inset | low | Cleanest replacement for dense boxes. |

## 7. Aesthetic diagnosis

- Previous CC plots were technically correct but too dependent on default heatmaps, tables, and plain bars.
- The visual grammar was repetitive: several panels looked like matrices even when the data were counts, compositions, or workflow mappings.
- Contrast and hierarchy were weak relative to the Image2-style framework target, with oversized text and insufficient panel-header/icon balance.
- Composition data were not encoded composition-specifically; a 100% stacked representation better reflects row sums of 100 at.%.

## 8. Improved design rationale

- Counts -> lollipop and capsule bars: compact, proportional, and less table-heavy.
- Feature subsets -> active-pool gauges: directly shows selected subset size against the shared descriptor pool.
- Pareto projection -> pale candidate cloud plus highlighted source front ranks and VC markers: preserves real O4/O1 data without adding a false front.
- Profile consensus -> heatmap/radar/score strips: heatmap supports exact reading; radar highlights profile-shape similarity for VC-1, VC-5, and VC-S1.
- VC composition -> 100% stacked bars: composition-specific and honest for at.% rows summing to 100.
- Task-evidence mapping -> alluvial/bracket flow: expresses routing without spaghetti arrows or fake weights.

## 9. Data authenticity checks

- Pareto CSV rows read: 75885; expected candidate pool: 75,885; match: True.
- VC markers matched in Pareto CSV: VC-1, VC-2, VC-3, VC-4, VC-5, VC-6, VC-S1.
- Pareto highlight rule: pareto_front_rank <= 2 from source CSV.
- Composition row sums: {'VC-1': 100.0, 'VC-2': 100.0, 'VC-3': 100.0, 'VC-4': 100.0, 'VC-5': 100.0, 'VC-6': 100.0, 'VC-S1': 100.0}.
- Records, feature subset counts, consensus scores, VC compositions, and task-evidence links are exactly the verified values supplied for this pass.

## 10. Protection confirmation

- No model retraining performed.
- No HPO, Optuna, grid search, random search, or model refitting performed.
- No candidate screening, Pareto ranking, VC compositions, or scientific conclusions modified.
- No protected model/data artifacts modified.
- No fabricated data, points, spectra, microscopy, curves, labels, or experimental results used.
- Existing manuscript figures were not overwritten; outputs were written only under the requested new directories.

## 11. Limitations and unresolved decisions

- Visual inspection in the final composite S2 layout is still required; these are standalone inset prototypes.
- Pareto label placement uses deterministic manual offsets because `adjustText` is unavailable.
- Hexbin density is a visual aggregation only and should be captioned accordingly if used.
- Donut composition glyphs are optional and should be used only if the final layout needs very compact composition symbols.
