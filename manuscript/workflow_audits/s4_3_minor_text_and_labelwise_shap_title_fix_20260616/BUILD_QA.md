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
- Underfull hbox: 30 (`main_elsevier.log:977, 999, 1005, 1012, 1049, 1056, 1062, 1070, 1076, 1085, 1092, 1106, 1111, 1116, 1121, 1126, 1131, 1136, 1141, 1147, 1153, 1158, 1164, 1169, 1174, 1179, 1184, 1189, 1194, 1199`)
- Overfull vbox: 2 (`main_elsevier.log:1035, 1042`, existing float page warnings)

No alternate final PDF name was retained.
