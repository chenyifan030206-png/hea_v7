# Build QA

Date: 2026-06-16

Command:

```powershell
cd manuscript/latex
latexmk -xelatex -interaction=nonstopmode -halt-on-error main_elsevier.tex
```

Result: success.

Output PDF: `manuscript/latex/main_elsevier.pdf`

PDF page count: 20.

Log scan:

- Fatal errors: 0
- Undefined citations: 0
- Undefined references: 0
- Duplicate labels: 0
- Overfull hbox: 1 (`main_elsevier.log:1017`, 0.22649 pt, existing S3.5 placeholder paragraph)
- Underfull hbox: 30 (`main_elsevier.log:977, 999, 1005, 1012, 1049, 1056, 1062, 1071, 1077, 1086, 1093, 1107, 1112, 1117, 1122, 1127, 1132, 1137, 1142, 1148, 1154, 1159, 1165, 1170, 1175, 1180, 1185, 1190, 1195, 1200`)
- Overfull vbox: 2 (`main_elsevier.log:1035, 1042`, existing float page warnings)

Notes:

- Final output remained `main_elsevier.pdf`; no alternate final PDF name was retained.
- An earlier build attempt encountered a PDF write lock from an external viewer. After the lock cleared, the build succeeded without changing manuscript prose or protected artifacts.
- No temporary jobname build was used.
