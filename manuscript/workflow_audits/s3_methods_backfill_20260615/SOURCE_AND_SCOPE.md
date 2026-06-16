# Source and Scope

## Files read before editing

- `manuscript/PROJECT_HANDOFF_LOG.md`
- `manuscript/REPOSITORY_MANAGEMENT.md`
- `manuscript/latex/main_elsevier.tex`
- `manuscript/latex/sections/03_materials_methods.tex`
- `manuscript/latex/figures/fig2/fig2_descriptor_feature.tex`
- `manuscript/latex/figures/fig3/fig3_model_benchmark.tex`
- `manuscript/latex/bib/references.bib`

## Active LaTeX confirmation

- `main_elsevier.tex` inputs `sections/03_materials_methods`.
- Section label in the active file was `sec:materials-methods`; it was preserved.
- Fig.2 wrapper resolves to `figures/fig2/fig2`.
- Fig.3 wrapper resolves to `figures/fig3/fig3_vertical_deconflicted_no_dummy_benchmark`, the previously updated micro-PR-AUC Fig.3 file.

## Citation-key check

All requested citation keys were found in `references.bib`:
- `Alvi2025_UncertaintyAwareHEA`
- `Dunn2020_Matbench`
- `Qi2022_HEAIntermetallicML`
- `Saito2015_PrecisionRecall`
- `Breiman2001_RandomForests`
- `Geurts2006_ExtraTrees`
- `Merchant2023_ScalingDeepLearningMaterialsDiscovery`
- `Joseph2021_ComputationalAlCoCrFeNiAlTi`
- `Joseph2022_AlTiWindow`
- `Xu2022_CoCrFeNiAlTiPrecipitation`
- `Emmerich2018_MultiobjectiveOptimizationTutorial`

## Source of new text

- The replacement text came from the user-approved sealed LaTeX in the task prompt.
- No free polishing, expansion or citation-key changes were applied.
- Section 3.5 remains a placeholder and does not claim completed experiments.
- Experimental data and laser-cladding process parameters were not introduced.

## Figure scope

- Fig.2 and Fig.3 were referenced through their existing wrappers.
- Formal figure files were not regenerated in this task.
- The Fig.3 active file was only referenced by LaTeX during the build.

