# Build QA

Command:

```powershell
cd manuscript/latex
latexmk -xelatex -interaction=nonstopmode -halt-on-error main_elsevier.tex
```

Result: success after resolving a PDF-write lock.

Notes:
- Initial build failed because `xdvipdfmx` could not open `main_elsevier.pdf`; the PDF was locked by an external reader.
- After the lock was released, only latexmk state files (`main_elsevier.fdb_latexmk`, `main_elsevier.fls`) were removed and the same XeLaTeX build command was rerun.
- No temporary final PDF name was retained.
- No temporary jobname was used.

PDF:
- Output: `manuscript/latex/main_elsevier.pdf`
- Page count: 20

Log scan:
- Fatal errors: 0
- Undefined citations/references: 0
- Duplicate labels: 0
- Overfull hbox: 1 (`main_elsevier.log:1017`, 0.22649 pt, S3.5 placeholder paragraph)
- Underfull hbox: 29 (`main_elsevier.log:977,999,1005,1012,1049,1055,1062,1068,1076,1082,1099,1104,1109,1114,1119,1124,1129,1134,1140,1146,1151,1157,1162,1167,1172,1177,1182,1187,1192`)
- Overfull vbox: 2 (`main_elsevier.log:1035,1042`)

Other warnings:
- `xdvipdfmx` reported duplicate PDF object warnings for `@page.1` and `@page.2`.
- BibTeX reported an empty `pages` field for `Lundberg2017_SHAP`.

