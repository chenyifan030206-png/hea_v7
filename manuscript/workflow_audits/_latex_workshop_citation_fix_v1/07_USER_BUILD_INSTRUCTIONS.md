# 07_USER_BUILD_INSTRUCTIONS.md — How to Compile in VS Code

## Automatic build (recommended)

1. Open `manuscript/latex/main_elsevier.tex` in VS Code
2. The new default recipe `HEA_v7: xelatex → bibtex → xelatex×2` runs automatically on file save
3. If auto-build is off, use: **Ctrl+Alt+B** (LaTeX Workshop: Build) or click "Build LaTeX project" in the TeX sidebar

## Manual recipe selection

The TeX sidebar shows available recipes:
- **HEA_v7: xelatex → bibtex → xelatex×2** — full citation cycle (use for normal editing)
- **HEA_v7: xelatex only** — single pass (use for quick preview, citations may show [?])

## If citations still show [?]

1. Clean auxiliary files: **Ctrl+Alt+C** (LaTeX Workshop: Clean)
2. Rebuild: **Ctrl+Alt+B** (LaTeX Workshop: Build)
3. Wait for all 4 passes to complete

## Command-line fallback

If LaTeX Workshop still has issues:

```powershell
cd "C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\latex"
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
bibtex main_elsevier
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
```

## Note

The old `latexmk` and `pdflatex` recipes have been removed. Only `xelatex`-based recipes remain, matching the document's `% !TEX program = xelatex` declaration.
