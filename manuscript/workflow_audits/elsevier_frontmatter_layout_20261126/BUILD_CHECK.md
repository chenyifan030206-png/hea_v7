# Build and PDF verification

1. Generated independent, real-content split and native smoke fixtures from formal TeX. XeLaTeX in `hea_v7` compiled both, with one page each, no overfull boxes and no missing glyphs. The split fixture shows five aligned rows and the complete V2; the standard fallback uses the native full-width abstract and inline keyword list. Both resume the normal two-column layout below the title block.
2. Built from the formal LaTeX directory, isolated from the formal PDF: `conda run --no-capture-output -n hea_v7 latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error -jobname=main_frontmatter_qa -outdir=<temporary QA directory> main_elsevier.tex`. Latexmk ran XeLaTeX, BibTeX and reruns through xdvipdfmx; exit 0. Final PDF SHA-256: `e012d5af14dec494d16e1deb1bed78e1dbf85087e933d3f361b3769d2972ce1b`.
3. Rendered both title pages at 200 dpi (physical p. 3 before, p. 1 after). Visual check: aligned bold headings and rules, clean gutter, no missing text, aligned keywords, proper subscripts/superscript, normal leading, justified abstract and Introduction starts on p. 1 in two columns.
4. Rendered all 25 new pages and corresponding non-preliminary baseline pages. Contact sheet and page comparisons showed normal reflow, no new blank pages, cut-off figures or overlapped content. With the 2-page offset, figure/table placement was retained: Fig. 1–11 on pp. 3, 4, 6, 9, 10, 11, 13, 14, 15, 17, 19; Table 1–5 on pp. 4, 6, 7, 8, 15. Formula pages checked at pp. 4–8 and 14; SEM/EDS floats p. 17 and p. 19; Conclusions spans pp. 20–21. Existing figure-only pp. 9 and 11 are pixel-identical to the baseline at review resolution. The compiled reference list contains [1] through [76], in order, in both PDFs.

| Final log check | Baseline | Current |
| --- | ---: | ---: |
| Fatal errors, undefined references/citations, duplicate labels | 0 | 0 |
| Missing characters or graphics | 0 | 0 |
| Overfull hbox | 1 | 1 |
| Underfull hbox | 17 | 17 |
| Overfull vbox | 2 | 2 |
| Underfull vbox | 0 | 0 |
| Float-only page messages | 4 | 4 |
| Unknown CJK family messages | 1 | 1 |

The existing D composition line overflow (24.67686 pt) and two output-box messages (5.6866 pt) were not changed. Logs here are the final engine log, BibTeX log, full latexmk console and both smoke-test logs. The formal PDF is installed from the checked output, not from a stale local build.
