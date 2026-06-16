# Build QA

Date: 2026-06-15

## Command

Working directory:
- `manuscript/latex`

Command:
- `latexmk -xelatex -interaction=nonstopmode -halt-on-error main_elsevier.tex`

Result:
- Success.
- No temporary jobname used.
- No auxiliary-file deletion or cleanup was needed.
- BibTeX ran under `latexmk`.

BibTeX warning:
- `Warning--empty pages in Lundberg2017_SHAP`

xdvipdfmx warnings:
- `Object @page.1 already defined.`
- `Object @page.2 already defined.`

## Final PDF

Output:
- `manuscript/latex/main_elsevier.pdf`

Page count:
- 20.

## Log scan

Scanned log:
- `manuscript/latex/main_elsevier.log`

Fatal errors:
- 0.

Undefined citations/references:
- 0.

Duplicate labels:
- 0.

Overfull hbox:
- 1.
- Line 1017: `0.22649pt too wide`, associated with the Section 3.5 placeholder text.

Underfull hbox:
- 29.
- Line numbers: 977, 999, 1005, 1012, 1050, 1056, 1063, 1069, 1077, 1083, 1100, 1105, 1110, 1115, 1120, 1125, 1130, 1135, 1141, 1147, 1152, 1158, 1163, 1168, 1173, 1178, 1183, 1188, 1193.

Overfull vbox:
- 2.
- Line numbers: 1036, 1043.
- Both correspond to the existing float-only page behavior.

Notes:
- The one overfull hbox is visually negligible and does not cause visible column overflow in the rendered page.
- No layout hack was applied.

