# LaTeX Workshop Build Guide for HEA_v7

## Quick start

Open `main_elsevier.tex` in VS Code. The build recipe runs automatically on save.

## Recipe

**HEA_v7: xelatex → bibtex → xelatex×2** (default)

This runs the full citation cycle:
1. `xelatex` — generates `.aux` with `\citation{...}` lines
2. `bibtex` — reads `.aux`, writes `.bbl` with formatted references
3. `xelatex` — reads `.bbl`, resolves citations to numbers
4. `xelatex` — stabilizes cross-references

## If citations show [?]

1. Clean: **Ctrl+Alt+C**
2. Build: **Ctrl+Alt+B**
3. Wait for all 4 passes

## Command-line fallback

```powershell
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
bibtex main_elsevier
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
```

## Why xelatex not pdflatex

`main_elsevier.tex` uses `xeCJK` + `\setCJKmainfont{SimSun}` for Chinese text. `pdflatex` cannot handle these — use `xelatex` only.
