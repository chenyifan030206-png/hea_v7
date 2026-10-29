# Fresh formal PDF build and page review

Actual completed recipe in formal `manuscript/latex`:
```
latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex
```
Latexmk explicitly reran BibTeX, XeLaTeX and xdvipdfmx after the Cantor BibTeX edit. Exit0. The previous automatic build finished before starting the final standalone build; no concurrent build or PDF-reader intervention was required. No alternate jobname, extra final PDF, manual bbl edits, global layout/font changes, negative spacing or page-count forcing.

Actual final output:20 pages,72,782,200 bytes; SHA256 `da608b49525d91e2d3d1d3ba078ba8d56335229be9a31287bf9deb464b74fd98`. `BUILD_EXIT.json` confirms actual output modification time after the source edit; the final standalone run changed the PDF hash from its pre-run value. No old PDF was passed off as newly compiled.

| Check | Before | After |
|---|---:|---:|
| Fatal |0|0|
| Undefined citation |0|0|
| Undefined reference |0|0|
| Duplicate label |0|0|
| Missing character |0|0|
| Overfull hbox |0|0|
| Underfull hbox |20|20|
| Overfull vbox |2|2|

BibTeX parse/warnings0; whole rendered bibliography61 entries, active pool101. Exact warning types/lines: `LOG_WARNINGS.csv`; complete console/log/aux/bbl/blg archived. Existing CJK monospace-family, float-page/vbox and xdvipdfmx frontmatter page-object warnings remain; none was suppressed through unrelated formatting edits.

All20 physical pages were rendered and visually reviewed using five contact sheets. The printed numbering excludes the two frontmatter pages. Introduction starts physical p3 and ends at p4 left top, with S2 following on the same page. S3 begins p4 right. Chinese text, citation punctuation, formulas and paragraph continuity render normally. Final Cantor[4] bibliography range renders as375-377 with a typographic range dash on p17. Giles[23]/Zhao[25] appear normally on p19.

| Object | Physical page | QA |
|---|---:|---|
| Fig1 /Table1 |5|Complete and unchanged |
| Fig2 |6|Complete; Spearman equation remains in column |
| Fig3 /Table2 |8|Unchanged data/caption; formulas on p7 fit |
| Table3 /Table4 |9|Correct numbering; Table4 remains single-column beside S3.5 |
| S4.1 |10|Source byte-identical; no rollback |
| Fig4 |11|Panels a/b/c, full caption and double-column extent intact |
| Fig5 |12|No float-placement regression |
| Fig6 |13|No float-placement regression |
| Fig7 |14|Complete unchanged |
| Fig8 |16|Complete unchanged |
| Fig9 /Table5 |17|Complete unchanged |
| References |17-20|61 entries; authors/titles/DOIs/numbering checked visually |

No image/table clipping, overlapping references, missing citation markers or new abnormal whitespace observed. Existing graphical-abstract/highlights p1-2 and experimental/conclusion placeholders remain out of scope. Double-column float whitespace was not eliminated through layout hacks.

Ch1-3:34 unique works/34 occurrences; first-use numbering exactly agrees with compiled aux/bbl; groups ascend. The old `[12,10]`/`[16,14]` examples belong to older formal versions, not current source. Legitimate later reuse in protected Section4 retains its number;15 existing descending Section4 groups remain explicitly outside this task's allowed scope. `CITATION_OLD_NEW_CROSSWALK.csv` separates actual old formal numbers from the PR9 predicted-only sequence. No hardcoded reference numbers were inserted.
