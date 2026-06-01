# 06_FINAL_PDF_CITATION_QA.md — Post-Rebuild Citation Verification

## .aux citation resolution

All 18 `\bibcite{...}` entries present in `main_elsevier.aux`:

| Citation key | Resolved number |
|---|---|
| `Jiang2017_UltrastrongSteel` | [1] |
| `Li2023_Ductile2GPaSteels` | [2] |
| `He2016_PrecipitationHEA` | [3] |
| `Liang2018_CoherentNanoprecipitates` | [4] |
| `Yang2021_BifunctionalNanoprecipitates` | [5] |
| `Yeh2004_HEA` | [6] |
| `Cantor2004_Equiatomic` | [7] |
| `MaLiu2024_ChemicalInhomogeneity` | [8] |
| `Li2016_TRIPHEA` | [9] |
| `MaWu2019_HeterogeneityStrengthDuctility` | [10] |
| `Joseph2022_AlTiWindow` | [11] |
| `Joseph2021_ComputationalAlCoCrFeNiTi` | [12] |
| `Xu2022_CoCrFeNiAlTiPrecipitation` | [13] |
| `Wen2019_HEAML` | [14] |
| `Rao2022_MLHEADiscovery` | [15] |
| `Sohail2025_FeNiCoAlTaML` | [16] |
| `Gong2023_LaserCladdingOverview` | [17] |
| `Kaspar2023_LaserCladdedAlCoCrFeNiTi` | [18] |

## .bbl content

All 18 references present with complete metadata and DOI links.

## .blg report

- 18 entries processed
- 0 warnings
- Database: `bib/references.bib` found

## Citation order in Introduction

First-appearance order: [1]→[2]→[3,4,5]→[6,7]→[8]→[9,10]→[11]→[12]→[13]→[14]→[15]→[16]→[17,18]→[3,4,5]

No visual disorder (no `[4,5,3]` patterns). All clusters in ascending order.

## Verdict: PASS

PDF generated with correct numeric citations. No `[?]` markers. References list complete. Build reproducible with the new `.vscode/settings.json` recipe.
