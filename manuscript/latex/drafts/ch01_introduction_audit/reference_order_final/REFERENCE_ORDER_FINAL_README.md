# Reference Order Final README

## Objective

Final reference/BibTeX/citation-order QA for the current `manuscript/latex/sections/01_introduction.tex`.

## Scope

Allowed source changes:

- `manuscript/latex/bib/references.bib`
- `manuscript/latex/sections/01_introduction.tex` only if cite-key order inside an existing `\cite{}` cluster required repair
- audit files under this directory

## Actions completed

- Created requested backups.
- Extracted Introduction citation keys in first-use order.
- Confirmed exact Kaspar key is `Kaspar2023_LaserCladdedAlCoCrFeNiTi`; no AlTi key mismatch exists in the current Introduction.
- Confirmed all Introduction citation keys exist in `references.bib`.
- Confirmed no duplicate BibTeX keys and balanced braces.
- Verified the four recently added references against DOI/publisher metadata.
- Repaired title capitalization/bracing for cited BibTeX entries where the bibliography style would otherwise downcase chemical formulas or units.
- Built `main_elsevier_reference_order_final.pdf`.
- Confirmed no undefined citations and no visible citation-order disorder.

## Files modified

- `manuscript/latex/bib/references.bib`
- `manuscript/PROJECT_HANDOFF_LOG.md`

## Files not modified

- `manuscript/latex/sections/01_introduction.tex`
- other LaTeX sections
- datasets, models, candidate artifacts, SHAP artifacts, figures, experimental files, rankings, old ML outputs

