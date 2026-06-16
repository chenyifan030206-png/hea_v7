# Build QA

Date: 2026-06-15

## Build route

Requested route:
- `latexmk -pdf main_elsevier.tex`

Observed issue:
- The standard main jobname was blocked by a stale/corrupted locked `main_elsevier.aux` state from the existing workspace, producing an aux parsing failure before a normal run could complete.
- A subsequent direct XeLaTeX build with the main jobname was also affected by the same locked aux state.

Successful route:
- `xelatex -jobname=main_elsevier_temp -interaction=nonstopmode -halt-on-error main_elsevier.tex`
- `bibtex main_elsevier_temp`
- `xelatex -jobname=main_elsevier_temp -interaction=nonstopmode -halt-on-error main_elsevier.tex`
- `xelatex -jobname=main_elsevier_temp -interaction=nonstopmode -halt-on-error main_elsevier.tex`
- `main_elsevier_temp.pdf` was copied to `main_elsevier.pdf`.
- The temporary PDF was removed; no alternate final PDF name was retained.

BibTeX:
- Completed.
- Warning retained: `empty pages in Lundberg2017_SHAP`.

## Final PDF

Output:
- `manuscript/latex/main_elsevier.pdf`

Page count:
- 20.

## Final log scan

Log scanned:
- `manuscript/latex/main_elsevier_temp.log`

Results:
- Fatal errors: 0.
- Undefined citations/references: 0.
- Duplicate labels: 0.
- Overfull hbox: 0.
- Underfull hbox: 27.
- Overfull vbox: 2.

Underfull hbox line numbers:
- 978, 1000, 1032, 1038, 1045, 1051, 1059, 1065, 1082, 1087, 1092, 1097, 1102, 1107, 1112, 1117, 1123, 1129, 1134, 1140, 1145, 1150, 1155, 1160, 1165, 1170, 1175.

Overfull vbox line numbers:
- 1018, 1025.

## Visual QA

Rendered pages:
- `pdf_pages/fig3_qa_page-05.png`
- `pdf_pages/fig3_qa_page-06.png`
- `pdf_pages/fig3_qa_page-07.png`
- `pdf_pages/fig3_qa_page-08.png`
- `pdf_pages/fig3_qa_page-09.png`

Findings:
- S3.3 title and equations render normally.
- Micro-PR-AUC equations fit within the column.
- Fig.3 renders correctly.
- The phase-risk panel is updated to the micro-PR-AUC values.
- The other five panels retain the same visual layout.
- Table 2 is intact.
- S3.4 and Section 4 pagination remain acceptable.

