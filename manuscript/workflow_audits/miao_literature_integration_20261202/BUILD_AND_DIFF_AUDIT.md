# Build and diff audit

Built from `manuscript/latex` with `conda run --no-capture-output -n hea_v7 latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error -jobname=main_miao_qa -outdir=<isolated directory> main_elsevier.tex`. XeLaTeX, BibTeX and xdvipdfmx succeeded. 25 pages; 82 references. PDF SHA-256 `1555cde3ea94fe3d11e63b77099145f2a0c52719477c8451740a9af8803e51f3`.

Actual PDF citation pages for the 7 uses: p. 1 [16], p. 2 [18], p. 15 [71], p. 16 [75], p. 18 [80] and [81], p. 20 [80]. Figures 9–11 remain on pp. 15, 17 and 19 with unchanged labels; their cross-references resolve. Rendered the affected pages and full reference list (pp. 20–25); captions, Chinese text, formulas and units display without observed overlap or clipping. Parsed PDF reference labels [1]–[82] in sequence; generated AUX order equals first citation order and retains all prior keys.

Final log: zero fatal errors, undefined citations/references, duplicate labels or missing characters. Existing 1 overfull hbox (24.67686 pt) and 1 CJK family warning; no overfull vbox. Underfull hboxes 21 vs. prior 17; four additional stretch warnings, no observed layout failure.

The two prose edits are exact-scope replacements/insertions; the prior BibTeX content remains a byte-identical prefix. 26 other active inputs have matching pre/post SHA-256. No protected research files were written. Local A/D SEM composites differ from PR #63 already; the local PDF and the local render montage containing them are not pushed.
