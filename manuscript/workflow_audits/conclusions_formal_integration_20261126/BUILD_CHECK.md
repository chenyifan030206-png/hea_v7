# Build and PDF check

In manuscript/latex: conda run --no-capture-output -n hea_v7 latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error -jobname=main_conclusions_qa main_elsevier.tex. Exit 0; isolated job name avoids disturbing the established formal PDF until the full build succeeds. Verified PDF installed at main_elsevier.pdf.

26 physical pages; 76 resolved references. Conclusions are complete on physical p. 22 (printed 20); references start on physical p. 23. Viewed both renders: heading, overview, items (1)–(5), superscript/subscripts, percentages, units and transition all rendered, without clipping or new overflow.

Zero fatal errors, undefined citations/references, duplicate labels, missing characters or missing figures. Same box counts as PR #58: 17 underfull hboxes, 2 overfull vboxes (5.6866 pt), and 1 overfull hbox (24.67686 pt, D composition line in Section 4), unchanged. Existing duplicate-page-anchor converter notices remain. No new conclusion layout warning.
