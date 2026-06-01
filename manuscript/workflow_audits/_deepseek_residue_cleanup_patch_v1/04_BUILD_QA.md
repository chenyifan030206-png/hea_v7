# 04_BUILD_QA.md — Build Quality Check

## Build command

```
xelatex -interaction=nonstopmode -jobname=main_elsevier_cleanup_patch_v1 main_elsevier.tex
bibtex main_elsevier_cleanup_patch_v1
xelatex -interaction=nonstopmode -jobname=main_elsevier_cleanup_patch_v1 main_elsevier.tex
xelatex -interaction=nonstopmode -jobname=main_elsevier_cleanup_patch_v1 main_elsevier.tex
```

## Results

| Pass | Command | Output |
|---|---|---|
| 1 | xelatex | 4 pages, undefined citation warning (expected), no .bbl |
| 2 | bibtex | Successful, database bib/references.bib found |
| 3 | xelatex | 5 pages, citations resolved |
| 4 | xelatex | 5 pages, cross-references stable |

## Warnings

| Warning | Severity | Resolution |
|---|---|---|
| `Package natbib: There were undefined citations` (pass 1 only) | Expected | Resolved after bibtex in passes 3-4 |
| `LaTeX Font: Some font shapes were not available, defaults substituted` | Minor | SimSun CJK font substitution — non-blocking |
| `Label(s) may have changed. Rerun to get cross-references right` (pass 1 only) | Expected | Stable after pass 4 |

## Fatal errors: NONE

## Output: `main_elsevier_cleanup_patch_v1.pdf` — 5 pages, build clean

## Citation check

- All Introduction citations resolved
- No undefined citations in final output
- No `?` markers in PDF (verified by absence of unresolved reference warnings in pass 4)

## Section title check

- Section 2: 多目标协同筛选框架 (Chinese, per D4)
- Section 3: Materials and Methods (correct)
- Section 3.1: Data foundation and task-role definition (correct)
- Section 3.2: Feature-optimized surrogate modelling (correct)
- Section 3.3: Validation-composition prioritization (correct)
- Section 3.4: Laser-cladding validation and characterization (correct)
- Section 4: Results and Discussion (correct)
- Section 4.1-4.7: All match VC title map
- Section 5: Conclusions (correct)
- Table 2: Role-defined validation compositions (correct, placeholder)
