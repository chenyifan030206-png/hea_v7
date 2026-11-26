# Abstract V2 build and layout

Ran conda run --no-capture-output -n hea_v7 latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error -jobname=main_abstract_v2_qa main_elsevier.tex. Exit 0; 27 physical pages and 76 resolved reference labels. Visually inspected the full single-paragraph Abstract on physical p. 3 (first manuscript page after graphical abstract and highlights): no clipping, missing glyphs, bad subscripts or new overflow. PDF text confirms the updated opening and closing text.

Zero undefined citations/references, duplicate labels, missing glyphs, missing figures or fatal errors. Unchanged from V1: 17 underfull hboxes, 2 overfull vboxes and 1 overfull hbox in the D composition line (24.67686 pt); the converter's existing duplicate-page-anchor notices remain. No layout or prose changes to address inherited warnings.
