# Build and visual checks

Fresh outdir, from manuscript/latex: conda run --no-capture-output -n hea_v7
latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error
-jobname=main_s45_c_review -outdir=<fresh-dir> main_elsevier.tex.

Exit 0. XeLaTeX/BibTeX/xdvipdfmx stabilized. 30 physical PDF pages, 88 bibliography
entries. Final log: zero fatal errors, undefined citations or references,
duplicate labels, missing glyphs, missing images, or overfull boxes. 21 underfull
boxes and the pre-existing xeCJK family warning remain. Both local B and C
rasters rendered. A remote checkout without those assets deliberately reports
the missing review assets; such a build is not a publication-ready build.

| Alloy | Discussion begins | First self-figure callout | Compiled caption / physical page |
|---|---:|---:|---|
| D | 16 | 16 | Fig. 10 / 17 |
| B | 17 | 18 | Fig. 11 / 19 |
| C | 20 | 20 | Fig. 12 / 21 |
| A | 22 | 22 | Fig. 13 / 24 |

Rendered and visually inspected physical pp. 16–25 (including the beginning
of Conclusions and References on p. 25) and remaining bibliography pp. 26–30.
Checked both columns, four captions and fully visible composites, progression
of paragraphs, and reference list page breaks. Table 5 and the Fig. 9 overview
were not altered. No global layout changes. On p. 16 the previous forced
line break left the first line ending after the lead-in; now the text continues
through Cr24, with Al4Ti2 starting the next line. All element symbols and their
subscripts remain indivisible. The before/after crop, page previews and full
review PDF are available locally and are not publication assets.
