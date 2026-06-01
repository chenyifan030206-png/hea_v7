# Prototype Redesign v2 Report

## Inputs used

- Uploaded regression parity PDF and SHAP-style screenshots were used as visual layout references.
- `outputs/final_benchmark/oof_predictions/performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv`
- `reports/shap_group_importance.csv`
- `reports/shap_global_importance.csv`
- `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_scores.csv`
- `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_ranking.csv`
- `reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv`

The PDF code could not be text-extracted in the active conda environment because `pypdf` is not installed. The redesign therefore internalized the visual structure from the uploaded regression reference: parity panel, marginal distributions, fitted bias line, residual panel, and compact metrics annotation.

## Figures generated

- `fig5_parity_distribution_residual_v2.svg`
- `fig5_parity_distribution_residual_v2.pdf`
- `fig5_parity_distribution_residual_v2.png`
- `figS_descriptor_group_contribution_audit_v2.svg`
- `figS_descriptor_group_contribution_audit_v2.pdf`
- `figS_descriptor_group_contribution_audit_v2.png`
- `fig7_cand_discovery_v2.svg`
- `fig7_cand_discovery_v2.pdf`
- `fig7_cand_discovery_v2.png`

## Figure-specific decisions

### Fig. 5

Generated from real OOF HV regression predictions. The prototype now includes a composite parity layout with observed and predicted marginal distributions, y=x reference, robust fitted bias line, residual plot, residual distribution inset, and OOF artifact metrics computed from the same artifact.

### Fig. 6

Generated only as a supplementary-style descriptor-group contribution audit. Raw per-sample SHAP arrays and matching feature-value matrices were not found, so true beeswarm, dependence, interaction, heatmap, and individual-force panels were intentionally not generated.

### Fig. 7

Generated from the real final innovation-seal candidate pool and shortlist. The prototype uses the full 75,885-row score pool as a background score-space density and highlights validation-priority CAND compositions. CAND-center is shown only in the composition heat strip as a center reference composition.

## Validation

Commands run:

```powershell
conda run -n hea_v7 python -m py_compile manuscript/figures/_prototype_redesign_v2/scripts/plot_fig5_parity_distribution_residual_v2.py manuscript/figures/_prototype_redesign_v2/scripts/plot_fig6_descriptor_interpretation_v2.py manuscript/figures/_prototype_redesign_v2/scripts/plot_fig7_cand_discovery_v2.py
conda run -n hea_v7 python manuscript/figures/_prototype_redesign_v2/scripts/plot_fig5_parity_distribution_residual_v2.py
conda run -n hea_v7 python manuscript/figures/_prototype_redesign_v2/scripts/plot_fig6_descriptor_interpretation_v2.py
conda run -n hea_v7 python manuscript/figures/_prototype_redesign_v2/scripts/plot_fig7_cand_discovery_v2.py
```

All three scripts compiled and executed with exit code 0. The local conda wrapper printed an unrelated OpenCL vendor temporary-file warning, but figure exports were created.

Forbidden-claim scan over the new prototype directory returned no matches for the checked English claim phrases.

## Protected-path status

No files were intentionally written under dataset, data releases, feature releases, benchmark, deployment, final innovation-seal report artifacts, candidate rankings, or model files. New outputs were limited to `manuscript/figures/_prototype_redesign_v2/`.

## Next formal-figure requirements

- For a true main-text SHAP figure, freeze per-sample SHAP values and matching feature values for the selected task/model.
- For final Fig. 7, decide whether to plot benefit versus phase-compatibility penalty or final score versus uncertainty/OOD indicator, depending on the manuscript paragraph it supports.
- Convert Table 2 to a LaTeX `booktabs` table rather than a raster table figure.
