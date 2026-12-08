# Build report

PASS: complete XeLaTeX/BibTeX build via `conda run --no-capture-output -n hea_v7 latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error -jobname=main_title_qa -outdir=<isolated directory> main_elsevier.tex`. 24 pages, 76 references. Final PDF SHA-256: `806bf6c5a4db8229f0838885e09ed48bd7cdf9b4c059147ded9349fb81311cb9`.

No fatal error, undefined citation/reference, duplicate label or missing character. Current vs. prior: overfull hbox 1 vs. 1 (same 24.67686 pt, unrelated body text), underfull hbox 17 vs. 17, overfull vbox 0 vs. 2, float-only messages 0 vs. 4, xeCJK family warning 1 vs. 1. Logs included.
