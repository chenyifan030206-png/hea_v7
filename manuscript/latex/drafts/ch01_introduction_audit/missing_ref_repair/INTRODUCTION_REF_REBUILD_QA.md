# Introduction Reference Rebuild QA

## Commands

From `manuscript/latex/`:

```text
xelatex -interaction=nonstopmode -jobname=main_elsevier_intro_refcheck main_elsevier.tex
bibtex main_elsevier_intro_refcheck
xelatex -interaction=nonstopmode -jobname=main_elsevier_intro_refcheck main_elsevier.tex
xelatex -interaction=nonstopmode -jobname=main_elsevier_intro_refcheck main_elsevier.tex
```

## Output

- `main_elsevier_intro_refcheck.pdf`
- `main_elsevier_intro_refcheck.log`
- `main_elsevier_intro_refcheck.blg`
- `main_elsevier_intro_refcheck.bbl`

## Result

Build completed and produced PDF.

## Undefined citation check

Final build log and BibTeX log show no missing database entry warnings and no undefined citation warnings.

## Remaining warnings

Remaining warnings are unrelated template/layout issues:

- SimSun bold font substitution.
- Overfull boxes from placeholder Methods/table content.
- Underfull boxes in bibliography entries.

These were not repaired because they are outside the missing-reference task.

