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

## Auxiliary Cleanup

The first build attempt was blocked by a stale/corrupted generated `main_elsevier.aux` file from an earlier build. Only generated LaTeX auxiliary/log files were removed, then the same `latexmk` command was rerun. Source `.tex` files, figures, bibliography source, datasets, models, and protected artifacts were not removed.

Removed generated files:

```text
main_elsevier.aux
main_elsevier.out
main_elsevier.log
```

Latexmk regenerated the necessary auxiliary files and refreshed BibTeX.

## Output

- Final PDF: `manuscript/latex/main_elsevier.pdf`
- PDF page count: 20
- Default PDF updated: yes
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
978, 1000, 1032, 1038, 1045, 1051, 1059, 1065, 1082, 1087, 1092, 1097, 1102, 1107, 1112, 1117, 1123, 1129, 1134, 1140, 1145, 1150, 1155, 1160, 1165, 1170, 1175
```

Overfull vbox log lines:

```text
1018, 1025
```

The overfull vbox warnings correspond to the pre-existing float-only page warning and are not caused by the Section 2 text replacement.
