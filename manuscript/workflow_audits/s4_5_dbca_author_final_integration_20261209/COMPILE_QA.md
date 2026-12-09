# Build and PDF inspection

Clean outdir under TEMP named hea_s45_dbca_approved_20261209. From
manuscript/latex, ran conda run --no-capture-output -n hea_v7 latexmk
-g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error
-jobname=main_s45_dbca_review -outdir=<outdir> main_elsevier.tex.

XeLaTeX, BibTeX and xdvipdfmx stabilized: 30 physical pages; 87 cited
references. Final log has no LaTeX errors, undefined citation/reference,
duplicate label, missing figure, missing character, or overfull box.
21 underfull boxes, with the existing xeCJK family warning. Initial build
revealed two missing Unicode decimal-subscript glyphs in the D discussion;
converted the Ti decimal subscript and built again in a separate clean outdir.

Rendered and inspected every Section 4.5 physical page, pp. 14–25. The
Overview/D/B/C/A figure order and captions are stable, no placeholder or
cropped figure observed. Nominal formulas stay within columns, and a formula
may wrap between whole element-subscript units; no force break or global
typographic change. Active self-figure callouts and captions:

| Figure | First callout page | Caption page |
|---|---:|---:|
| 9 overview | 14 | 15 |
| 10 D | 16 | 17 |
| 11 B | 18 | 19 |
| 12 C | 20 | 21 |
| 13 A | 22 | 23 |

Local review PDF and render grids are in the same outdir. BUILD.log is the
final TeX cycle; BIBTEX.log is the actual bibliography build record.
