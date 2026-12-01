# LaTeX build

The verified build was installed locally. The review branch does not update the tracked PDF because the local build includes pre-existing revisions to two unrelated SEM figures (see protection check).

`latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error -jobname=main_s02_qa -outdir=<isolated temporary directory> main_elsevier.tex` in `manuscript/latex` via conda environment `hea_v7`. Full XeLaTeX/BibTeX passes and xdvipdfmx succeeded. Output: 25 pages, 76 bibliography entries, SHA-256 `b5b47bdde81bb3ba2ca1830c27118c411ba39018a98c0fb49d3307f8f3f01ed2`. No fatal errors, undefined citations or references, or multiply defined labels. Existing 1 overfull hbox (24.67686 pt in Section 4), 17 underfull hboxes, 2 overfull vboxes, 4 float-only warnings and 1 CJK family warning are unchanged. Engine, console and BibTeX logs are included.
