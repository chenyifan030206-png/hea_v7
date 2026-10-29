# Actual build and complete PDF QA

Actual command in formal `manuscript/latex`, exit0:
```
latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex
```
The existing LaTeX Workshop automatic build was allowed to finish before the standalone build started; no concurrent builds were launched, no reader closed, no configuration changed, no alternate jobname and no extra final PDF created. XeLaTeX/BibTeX dependency passes completed; `.bbl` was generated, not manually edited.

20 physical pages; SHA256 `44139883ad675096e3091bc627b752cf3ceb654ded99b4d75e7defd6b95f32f6`;72,782,192 bytes. Fatal0, undefined citations0, undefined references0, duplicate labels0, missing characters0, overfull hbox0, underfull hbox20, overfull vbox2; BibTeX warnings0. Counts are unchanged from the PR11 base. Existing CJK monospace-family and xdvipdfmx frontmatter page-object warnings remain; not hidden or fixed with unrelated layout changes. Exact warnings and line numbers: `LOG_WARNINGS.csv`.

All20 pages rendered and visually reviewed in five contact sheets; Chinese, math, reference numbering, DOI/author wrapping and captions show no clipping/overlap. New entries [10]Wu,[16]Du on physical p18 and [25]Zhao on p19 were checked. Li2019[6]/Chen2024[7] remain correctly assigned. Chao now follows Liu: Liu[14],Chao[15]. Actual ordering comes from compiled aux/bbl, not manually entered numbers.

| Object | Base physical page | Final physical page |
|---|---:|---:|
| Fig1 /Table1 |5|5|
| Fig2 |6|6|
| Fig3 /Table2 |8|8|
| Table3 /Table4 |9|9|
| Fig4 |11|11|
| Fig5 |12|12|
| Fig6 |13|13|
| Fig7 |14|14|
| Fig8 |16|16|
| Fig9 /Table5 |17|17|

Introduction starts p3 and finishes at p4 left-column top; S2 then starts on that same page. S3 starts p4 right column. S3.2 continues across p4-6 around existing floats; all formulas/figures/tables render. References begin p17 right column and continue through p20. Existing graphical abstract/highlights placeholders p1-2 and experimental/conclusion placeholders p17 are protected, not silently filled. Existing float whitespace is unchanged. No figure/table placement command was edited.

All Ch1-3 citation groups ascend by actual rendered number; four requested duplicate keys each appear once. Ch1-3 has34 works/34 occurrences. Whole-manuscript necessary repeats, including references in protected Sections4/5 and scientific methods, keep the same numbers and are not purged for cosmetic zero-repeat goals. Complete order/locations: `CH1_3_REFERENCE_ORDER.csv`; complete61-entry bibliography: `ALL_FINAL_REFERENCE_NUMBERS.csv`.

GitHub CI checks provenance/citations/dependencies and Python syntax only. The real XeLaTeX build and visual page checks above occurred locally; a passing CI is not an independent cloud LaTeX build or evidence-grade certification.
