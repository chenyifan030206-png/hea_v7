# Chapter 2 Citation Plan

Policy: use only verified keys present in `manuscript/latex/bib/references.bib`. Missing citation needs are marked TODO. Do not invent keys.

## HEA / CCA Design Complexity

- Claim function: HEA/MPEA composition-space complexity and multi-principal-element design background.
- Verified keys: `Yeh2004_HEA`, `Cantor2004_Equiatomic`, `Miracle2017_CriticalReview`, `George2019_NatRev`, `Zhang2014_Progress`.
- Use location: P1/P2 only if Section 2 needs to re-anchor design complexity after Chapter 1.

## ML-Assisted HEA Design

- Claim function: ML can support HEA candidate screening and phase/property appraisal.
- Verified keys: `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`.
- Use location: P2/P3.

## Descriptor-Based Materials ML

- Claim function: Descriptor-based materials ML provides a basis for feature-informed screening.
- Verified keys: `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`.
- Use location: P2/P6.

## Multi-Property Or Prioritized Materials Design

- Claim function: Adaptive/small-data/materials-design workflows motivate prioritization rather than exhaustive trial-and-error.
- Verified keys: `Lookman2019_ActiveLearning`, `Ling2017_MLMaterialsDesign`, `ZhangLing2018_SmallData`, `Dunn2020_Matbench`.
- Use location: P1/P4.
- TODO: Add a direct multi-objective materials optimization reference only if the main planner requires a stronger method citation.

## Phase Prediction / Phase-Compatibility Support

- Claim function: Phase-prediction and phase-stability criteria justify a phase-compatibility support signal.
- Verified keys: `Zhou2019_PhaseML`, `Huang2019_PhasePredictionHEA`, `Guo2011_VEC`, `Zhang2008_SolidSolutionHEA`, `Troparevsky2015_SinglePhaseCriteria`.
- Use location: P3/Table 1.
- Boundary: cite for phase-compatibility context, not phase fraction prediction.

## Interpretability / SHAP

- Claim function: Interpretability methods can help describe model behavior.
- Verified keys: `Lundberg2017_SHAP`.
- Use location: P6 only if SHAP/model-behavior interpretation is explicitly mentioned.
- Boundary: do not cite as mechanism proof.

## Laser-Cladding Validation Route

- Claim function: HEA coating validation via laser cladding is a relevant transition route.
- Verified keys: `Gong2023_LaserCladdingOverview`, `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`.
- Use location: P5.
- Boundary: cite for route/context only, not completed validation in this project.

## Citation Readiness

- General framework citations: ready.
- Phase-compatibility citations: ready.
- Descriptor/interpretable ML citations: ready with boundary.
- Laser-cladding route citations: ready with route-only boundary.
- Paragraph-level citation map: missing.
- `source_snapshots/references.bib`: missing; manuscript bib is the available source.
