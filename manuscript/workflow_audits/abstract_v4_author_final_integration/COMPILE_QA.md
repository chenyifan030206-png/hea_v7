# Abstract V4 PDF verification

Clean build from manuscript/latex using conda run --no-capture-output
-n hea_v7 latexmk -g -xelatex -interaction=nonstopmode -file-line-error
-halt-on-error -jobname=main_elsevier -outdir=<temp>/hea_abstract_v4_20261209
main_elsevier.tex. Exit 0 after XeLaTeX, BibTeX and xdvipdfmx. No
fatal errors, undefined citations or cross-references, duplicate labels,
missing figures, missing glyphs or overfull boxes. Existing xeCJK
family warning and 21 underfull boxes are unchanged.

30 pages (unchanged). All 87 BibTeX numbers and keys match the prior local
review output in sequence. Visually inspected the first page at 130 dpi:
both frontmatter columns and keywords intact, nine sentences complete,
chemical subscripts, percent signs, R² and units render correctly,
and the Introduction still begins on page 1 beneath the frontmatter.

After backing up the previous local PDF, installed the verified result at
manuscript/latex/main_elsevier.pdf. SHA-256:
49ca323ae1a3c276206d22152b4c170d0330c21b10d41cd9f5d547db250388f1.
First-page render: ABSTRACT_V4_PAGE1.png in the build temp directory.
BUILD.log and BIBTEX.log record the final runs. No PDF or artwork was
uploaded; the full reproducible local output still uses the actual B/C
review assets not yet cleared for distribution.
