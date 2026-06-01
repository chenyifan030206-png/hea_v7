# LaTeX build rules

## Primary working file
Use `manuscript/latex/main_elsevier.tex` as the primary working file until a final journal is selected.

## Build commands
Preferred local commands when LaTeX is installed:

```powershell
cd manuscript/latex
pdflatex main_elsevier.tex
bibtex main_elsevier
pdflatex main_elsevier.tex
pdflatex main_elsevier.tex
```

Alternative:

```powershell
cd manuscript/latex
latexmk -pdf main_elsevier.tex
```

## Rules
- Do not require journal-specific class files that are not installed unless the corresponding wrapper is explicitly being tested.
- Keep shared section files compatible across Elsevier, Springer, and MDPI wrappers.
- Keep all figure/table labels stable.
- Do not compile by modifying scientific artifacts.
