# Reference Addition Log

## Purpose

Safely add only approved, externally verified references from:

- `manuscript/latex/drafts/ch01_introduction_audit/reference_verification_v1/BIBTEX_ADDITION_CANDIDATES_DO_NOT_APPLY.bib`
- `manuscript/latex/drafts/ch01_introduction_audit/reference_verification_v1/CANDIDATE_REFERENCES_TO_ADD.csv`

to:

- `manuscript/latex/bib/references.bib`

This update only strengthens the reference pool for Introduction V2. It does not insert citations into LaTeX and does not rewrite manuscript prose.

## Backup

Created:

- `manuscript/latex/bib/references.bib.bak_before_intro_v2_reference_additions`

## References added

### High-priority Intro references

- `MaLiu2024_ChemicalInhomogeneity`
- `Sohail2025_FeNiCoAlTaML`
- `Rao2022_MLHEADiscovery`
- `Yang2018_MulticomponentIntermetallicNanoparticles`
- `Liang2018_CoherentNanoprecipitates`

### Al/Ti system-priority references

- `Joseph2021_ComputationalAlCoCrFeNiTi`
- `Joseph2022_AlTiWindow`
- `Xu2022_CoCrFeNiAlTiPrecipitation`

### Optional references added because they were cleanly verified and had no duplicate key conflict

- `Zhao2019_TiAlRatioL12`
- `Fan2023_Al03CoCrFeNiTix`
- `Kaspar2023_LaserCladdedAlCoCrFeNiTi`

## References skipped

- `Zhang2023_NiCoCrAlTiArxiv`: skipped because it is arXiv/preprint-only in the verification pass and was explicitly not approved for addition.
- `Li2026_NiCoCrAlTiFeMediated`: skipped because final issue/page status requires further control and it was explicitly listed as do not add now.
- `Bo2022_FeCoNiCrAlTiCoating`: skipped because it was optional and explicitly listed as do not add now.
- `Ding2021_AlTiFeCoCrNiL12`: skipped because it was explicitly listed as do not add now.
- `Kumar2023_FeCoNiCrAlTiDeformation`: skipped because it was explicitly listed as do not add now.
- `Wang2024_NiCoCrAlTiSynergy`: skipped because it was explicitly listed as do not add now.

## Build / syntax check

Commands attempted from `manuscript/latex/`:

1. `xelatex -interaction=nonstopmode main_elsevier.tex`
   - Result: failed at PDF write stage.
   - Cause reported by `xdvipdfmx`: `Unable to open "main_elsevier.pdf"`.
   - Interpretation: likely output PDF was locked/open; not a BibTeX parse failure.

2. `bibtex main_elsevier`
   - Result: returned error because `main_elsevier.aux` contained no citation commands.
   - Message: `I found no \citation commands`.
   - Database file `bib/references.bib` was opened.

No unrelated LaTeX warnings were fixed.
