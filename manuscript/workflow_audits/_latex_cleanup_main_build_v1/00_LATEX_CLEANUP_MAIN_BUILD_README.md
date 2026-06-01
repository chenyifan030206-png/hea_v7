# LaTeX Cleanup and Main Build Audit

Date: 2026-05-19

## Objective

Clean duplicate Introduction backup files and stale alternate-job PDF/build outputs, then rebuild the manuscript using the project main file:

- `manuscript/latex/main_elsevier.tex`

The current project convention is that manuscript sections are sourced from:

- `manuscript/latex/sections/`

## Scope

This task did not rewrite manuscript prose. It only cleaned duplicate Introduction backups and obsolete alternate LaTeX job outputs, then rebuilt the standard `main_elsevier.pdf`.

## Files Read

- `manuscript/PROJECT_HANDOFF_LOG.md`
- `manuscript/latex/main_elsevier.tex`
- `manuscript/latex/sections/`
- `manuscript/latex/sections/01_introduction.tex`
- `manuscript/latex/main_elsevier.log`
- `manuscript/latex/main_elsevier.blg`
- `manuscript/latex/main_elsevier.bbl`
- `manuscript/latex/main_elsevier.pdf`

## Build Command Sequence

Run from `manuscript/latex/`:

```powershell
xelatex -interaction=nonstopmode main_elsevier.tex
bibtex main_elsevier
xelatex -interaction=nonstopmode main_elsevier.tex
xelatex -interaction=nonstopmode main_elsevier.tex
```

## Main Result

The standard `main_elsevier.pdf` was regenerated successfully. Citation undefined warnings disappeared after the full XeLaTeX/BibTeX/XeLaTeX/XeLaTeX sequence.

