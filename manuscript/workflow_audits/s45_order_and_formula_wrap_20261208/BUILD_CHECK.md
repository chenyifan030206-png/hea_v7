# Build and PDF checks

- Build: `conda run --no-capture-output -n hea_v7 latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error -jobname=main_s45_order_qa -outdir=<temp-dir> main_elsevier.tex`, executed in `manuscript/latex`. XeLaTeX, BibTeX and xdvipdfmx completed successfully.
- Review PDF: 27 pages, 83 bibliography entries. No undefined citations or references, duplicate labels, missing characters, missing figures, or fatal errors in the final logs.
- Overfull boxes: 1 before (24.67686 pt, Section 4.5 line 120), 0 after. Underfull box count unchanged at 21. Existing xeCJK font-family warning remains.
- Rendered and visually checked physical page 16. D's composition starts the next line in the left column, with all six element symbols and subscripts intact and no overlap into the right column.
- Cross-checked AUX and PDF captions: Fig. 10 (D), page 17; Fig. 11 (B), page 19; Fig. 12 (A), page 21. C has no PDF placeholder or numbered figure.
- All 28 paths in the preceding integration audit's protected hash list match its after-hashes. The current commit does not include local PDF or any unapproved assets.
