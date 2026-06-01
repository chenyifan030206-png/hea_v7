# BibTeX Metadata Repair Log

## Metadata verification

The four recently added references were checked against DOI/publisher metadata:

| Key | DOI source | Status |
|---|---|---|
| `Jiang2017_UltrastrongSteel` | https://doi.org/10.1038/nature22032 | metadata retained |
| `Li2023_Ductile2GPaSteels` | https://doi.org/10.1126/science.add7857 | metadata retained; title bracing repaired |
| `Yang2021_BifunctionalNanoprecipitates` | https://doi.org/10.1038/s41586-021-03607-y | metadata retained |
| `MaWu2019_HeterogeneityStrengthDuctility` | https://doi.org/10.1038/s41467-019-13311-1 | metadata retained |

## Entries added

None in this final order-check task.

## Entries repaired

Only title bracing/capitalization repairs were made. No DOI, volume, page, journal, year, or author metadata was invented.

Repaired title fields:

- `Li2023_Ductile2GPaSteels`: protected `{2-GPa}`.
- `Sohail2025_FeNiCoAlTaML`: protected `{FeNiCoAlTa}`.
- `Joseph2021_ComputationalAlCoCrFeNiTi`: protected `{Al-Co-Cr-Fe-Ni-Ti}`.
- `Joseph2022_AlTiWindow`: protected `{Al}`, `{Ti}`, `{L12}`, and `{Al-Co-Cr-Fe-Ni-Ti}`.
- `Xu2022_CoCrFeNiAlTiPrecipitation`: protected `{CoCrFeNi}`, `{Al/Ti}`, and `{B2}`.
- `Kaspar2023_LaserCladdedAlCoCrFeNiTi`: protected `{Al-Co-Cr-Fe-Ni-Ti}`.

## Rationale

`elsarticle-num` lowercases article titles in the bibliography. Bracing chemically meaningful tokens prevents corrupted capitalization such as `fenicoalta`, `cocrfeni`, `al/ti`, or `b2`.

