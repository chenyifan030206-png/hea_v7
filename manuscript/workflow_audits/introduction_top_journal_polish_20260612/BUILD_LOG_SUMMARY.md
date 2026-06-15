# Build Log Summary

## Build Command

Working directory:

```text
manuscript/latex
```

Command:

```text
latexmk -xelatex -interaction=nonstopmode -halt-on-error main_elsevier.tex
```

Latexmk automatically refreshed BibTeX after the Introduction citation set changed. The final PDF remained:

```text
manuscript/latex/main_elsevier.pdf
```

## Output

- PDF page count: 20
- Final PDF updated: yes
- New final PDF name created or retained: no

## Final Log Checks

- Fatal errors: 0
- Undefined citations: 0
- Undefined references: 0
- Duplicate labels: 0
- Overfull hbox: 0
- Underfull hbox: 27
- Overfull vbox: 2

Underfull hbox log lines:

```text
978, 1000, 1033, 1039, 1046, 1052, 1060, 1066, 1083, 1088, 1093, 1098, 1103, 1108, 1113, 1118, 1124, 1130, 1135, 1141, 1146, 1151, 1156, 1161, 1166, 1171, 1176
```

Overfull vbox log lines:

```text
1022, 1029
```

Notes:
- The Introduction adds one underfull hbox warning in the long evidence-line sentence at `01_introduction.tex` lines 10--11.
- The two overfull vbox warnings are on the pre-existing float-only page and are not caused by the Introduction replacement.
