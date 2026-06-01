# 00_LATEX_WORKSHOP_FIX_README.md — LaTeX Workshop Citation Fix v1

**Date:** 2026-05-19
**Task:** Fix VS Code LaTeX Workshop build so `main_elsevier.tex` compiles with correct numeric citations.

## Root cause
LaTeX Workshop was configured with `latexmk -pdf` (pdflatex mode), but `main_elsevier.tex` requires `xelatex` for Chinese text support (xeCJK). The pdflatex-based recipe either failed or didn't run bibtex, producing `[?]` citations.

## Fix applied
1. Replaced `latexmk`/`pdflatex` tools with `xelatex` + `bibtex` tools
2. Created 4-step recipe: xelatex → bibtex → xelatex → xelatex
3. Set as default recipe (`"first"`)
4. Cleaned all auxiliary files (12 removed)
5. Ran clean 4-step rebuild — 5 pages, all 18 citations resolved

## Files modified
- `.vscode/settings.json` — LaTeX Workshop recipe and tools
- `manuscript/latex/main_elsevier.pdf` — rebuilt (overwritten during clean rebuild)
- `manuscript/latex/main_elsevier.*` (aux, bbl, blg, log, etc.) — rebuilt

## Protected artifacts: UNTOUCHED
- references.bib — not modified
- All .tex section files — not modified
- Introduction — not modified
- datasets, models, candidates, SHAP, figures, experiments, rankings — not touched

## User action required
Restart VS Code LaTeX Workshop or run "Build LaTeX project" to use the new recipe.
