# Formal build QA

Date: 2026-10-29. Source-first formal directory: `manuscript/latex`.

Command actually completed (exit 0):
```
latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex
```
Latexmk ran the required XeLaTeX/BibTeX dependency passes. No manual `.bbl` editing, alternate jobname, extra final PDF, font/layout change, or scientific computation was used.

| Check | Matched pre-task baseline | Final |
|---|---:|---:|
| Fatal errors | 0 | 0 |
| Undefined citations | 0 | 0 |
| Undefined references | 0 | 0 |
| Duplicate labels | 0 | 0 |
| Overfull hbox | 0 | 0 |
| Underfull hbox | 19 | 20 |
| Overfull vbox | 2 | 2 |
| Missing characters | 0 | 0 |

Final: 20 physical PDF pages, 60 numbered bibliography entries, zero BibTeX warnings and zero extracted `[?]` citation groups. PDF SHA256: `98aeb2cecbacaf51708ed870729577c006a916722b5b9f6bf8ab0acd9720052b`, 72,783,418 bytes. The additional underfull hbox is reference wrapping, not clipped content. Existing float-page/vbox, CJK monospace-family and xdvipdfmx page-object warnings remain; these are not undefined references or duplicate LaTeX labels. Exact log lines are in `FINAL_LOG_WARNINGS.csv`; full logs are `FINAL_BUILD_CONSOLE.txt`, `FINAL_BUILD.log` and `FINAL_BUILD.blg`.

The first attempt collided with VS Code automatic compilation. Only identified manuscript compiler processes were stopped, then one standalone final build succeeded. No VS Code configuration or reader application was changed. The collision-era log is not a valid warning baseline. Baseline warning counts use the previous audit's saved log only after matching all four original source/BibTeX hashes.

Read-only implementation check: `scripts/feature_optimized_mainline_v2/run_fullsearch.py` lines 352 and 359 use `average_precision_score` for per-label AP and flattened label-sample micro AP, respectively. No training/metric script was executed. S3.3 and its formulas were preserved byte-for-byte.
