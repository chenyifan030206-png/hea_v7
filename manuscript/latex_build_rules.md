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

## Elsevier first-page layout

- `main_elsevier.tex` loads `styles/elsevier_frontmatter_layout.tex`. By default, the title block is followed by the 23% ARTICLE INFO and 73% ABSTRACT columns, separated by a 4% gutter.
- To restore the native `elsarticle` abstract and keyword layout, define `\HEAStandardFrontmatter` before the style input, for example `\def\HEAStandardFrontmatter{}`. This switch does not change the approved keywords.
- Graphical Abstract and Highlights pages are independently off by default. To restore their existing contents, define `\HEAEnableFrontmatterPrelims` before the guarded environments.
- Test changes with an alternate jobname and XeLaTeX/BibTeX before replacing the formal PDF. Keep the system class and global manuscript settings unchanged.
