# Manuscript LaTeX Map

## Main tex entry

- `manuscript/latex/main_elsevier.tex`
- Class: `elsarticle`, options `final,5p,times`
- Active bibliography style: `elsarticle-num`
- Active bibliography path: `bib/references`

## Section input order

`main_elsevier.tex` inputs:

1. `sections/01_introduction`
2. `sections/02_collaborative_screening_framework`
3. `sections/03_materials_methods`
4. `sections/04_results_discussion`
5. `sections/05_conclusions`

The old table inputs are commented out:

- `tables/table1_task_role_claim_boundary`
- `tables/table2_vc_shortlist`

## Active style files

- `styles/journal_macros`
- `styles/notation`

## Active figure wrappers found in section files

| Figure | Wrapper | Label |
|---|---|---|
| Fig.1 | `figures/fig1/fig1_framework.tex` | `fig:framework` |
| Fig.2 | `figures/fig2/fig2_descriptor_feature.tex` | `fig:descriptor_feature` |
| Fig.3 | `figures/fig3/fig3_model_benchmark.tex` | `fig:model_benchmark` |
| Fig.4 | `figures/fig4/fig4_data_task_role.tex` | `fig:data_task_role` |
| Fig.5 | `figures/fig5/fig5.tex` | `fig:feature_optimization_gain` |
| Fig.6 | `figures/fig6/fig6.tex` | `fig:surrogate_oof_diagnostics` |
| Fig.7 | `figures/fig7/fig7.tex` | `fig:shap_descriptor_attribution` |
| Fig.8 | `figures/fig8/fig8.tex` | `fig:candidate_prioritization` |
| Fig.9 | `figures/fig9/fig9.tex` | `fig:validation_evidence_heatmap` |

## Active tables found in section files

- `tab:task_releases` in `03_materials_methods.tex`
- `tab:frozen_surrogate_models` in `03_materials_methods.tex`
- `tab:validation_compositions` in `04_results_discussion.tex`

## SI build entry

- `manuscript/latex/supplementary_information.tex`
- Inputs `figures/si_spearman/figS_taskwise_spearman_maps`

## Inactive / legacy TeX files not to enable without explicit request

- `manuscript/latex/main_mdpi.tex`
- `manuscript/latex/main_springer.tex`
- `manuscript/latex/main_elsevier_previous_skeleton.tex`
- `main_elsevier_audit.*` and `main_elsevier_build2.*` are earlier alternate-jobname build outputs and should not become the default manuscript output.
- Commented-out table wrappers in `main_elsevier.tex` should remain inactive unless explicitly authorized.

## Notes

- `manuscript/latex/figures/fig8/fig8.tex` and `manuscript/latex/figures/fig9/fig9.tex` are present but untracked in current git status.
- Active Fig.3 caption includes internal terms such as deconflicted/greenleaf/dummy. This was only recorded as an inventory finding; no manuscript edit was made.
