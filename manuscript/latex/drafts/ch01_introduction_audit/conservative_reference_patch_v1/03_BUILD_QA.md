# 03_BUILD_QA.md — Build Quality Check After Patch

## Build command

```
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
bibtex main_elsevier
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
```

## Results

| Pass | Command | Output |
|---|---|---|
| 1 | xelatex | 4 pages, no fatal errors |
| 2 | bibtex | Successful: 18 entries from bib/references.bib |
| 3 | xelatex | 5 pages, citations resolved |
| 4 | xelatex | 5 pages, cross-references stable |

## Citation resolution

- **All 20 citation keys resolved** (18 unique keys, Liang2018 and Yang2021 used twice each)
- `.aux` contains `\bibcite{}` entries for all 18 keys
- Liang2018 resolved as [4], Yang2021 resolved as [5]
- P5 final sentence cites [4,5] — confirmed in `.aux` line 15: `\citation{Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}`

## Warnings

| Warning | Severity | Status |
|---|---|---|
| Font shape `TU/SimSun(0)/b/n' undefined` | Minor | Non-blocking — CJK font substitution |

## Fatal errors: NONE

## Undefined citations: NONE

## New forbidden terms: NONE VERIFIED

Grep check: zero hits for CAND, REP-CAND, old route, global optimum, best alloy, optimum alloy, AI-discovered, candidate-space, final innovation seal, benefit-forward comparator.

## Verdict: BUILD PASS
