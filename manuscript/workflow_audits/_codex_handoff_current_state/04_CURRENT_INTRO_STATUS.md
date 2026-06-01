# Current Introduction Status

## Structure check

`manuscript/latex/sections/01_introduction.tex` is a 5-paragraph Chinese Introduction and matches the requested approximate structure:

| Paragraph | Expected function | Status |
|---|---|---|
| P1 | Ultra-high-strength alloys, advanced steels near 2 GPa, microstructural strengthening, ductility/plastic-stability challenge. | Present. |
| P2 | HEA platform, local chemical fluctuation, short-range order, variable stacking-fault energy, FeCoNiCrAlTi as Al/Ti-regulated system. | Present. |
| P3 | Al/Ti opportunity-risk, L1$_2$/gamma-prime window, B2 competing phase, phase compatibility. | Present. |
| P4 | ML for HEA screening, limitation of single-target ranking, multi-objective collaborative screening framework, evidence lines. | Present. |
| P5 | Laser-cladding validation, non-equilibrium processing, composition transfer, coherent nanoprecipitation-mediated strengthening path. | Present. |

## Current status

The Introduction appears current in narrative structure and terminology, but is not final because citation QA fails.

## Citation keys used in Introduction

- `Jiang2017_UltrastrongSteel`
- `Li2023_Ductile2GPaSteels`
- `He2016_PrecipitationHEA`
- `Liang2018_CoherentNanoprecipitates`
- `Yang2021_BifunctionalNanoprecipitates`
- `Yeh2004_HEA`
- `Cantor2004_Equiatomic`
- `MaLiu2024_ChemicalInhomogeneity`
- `Li2016_TRIPHEA`
- `MaWu2019_HeterogeneityStrengthDuctility`
- `Joseph2022_AlTiWindow`
- `Joseph2021_ComputationalAlCoCrFeNiTi`
- `Xu2022_CoCrFeNiAlTiPrecipitation`
- `Wen2019_HEAML`
- `Rao2022_MLHEADiscovery`
- `Sohail2025_FeNiCoAlTaML`
- `Gong2023_LaserCladdingOverview`
- `Kaspar2023_LaserCladdedAlCoCrFeNiTi`

## Missing keys in `references.bib`

- `Jiang2017_UltrastrongSteel`
- `Li2023_Ductile2GPaSteels`
- `Yang2021_BifunctionalNanoprecipitates`
- `MaWu2019_HeterogeneityStrengthDuctility`

These keys were not found in the prior reference verification audit files inspected during this onboarding pass. No unverified BibTeX was added.

## Build QA

The requested build sequence produced a PDF, but with undefined citation warnings. The extracted PDF text shows visible `?` markers in P1, P2 and P5 citation clusters.

## Rendering notes

- `L1$_2$` and `\(\gamma^\prime\)` render in extracted text as L12 / gamma-prime style.
- Citation spaces are generally present, but undefined citations create visible `?` artifacts.
- Citation-order QA cannot be considered passed until missing keys are resolved and BibTeX is rerun.

