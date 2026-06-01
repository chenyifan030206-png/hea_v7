# 01_INITIAL_WARNING_DIAGNOSIS.md — Root Cause

## Symptom
PDF shows `[?]` citations in Introduction. VS Code LaTeX Workshop reports `Package natbib: Citation ... undefined` warnings.

## Root cause: LaTeX Workshop recipe mismatch

The `.vscode/settings.json` configures:
- Default recipe: `latexmk` (single tool)
- `latexmk` tool: `latexmk.exe -pdf %DOC%` — **-pdf flag forces pdflatex, but document requires xelatex**
- No xelatex tool defined
- No bibtex tool defined
- No multi-step recipe

The document (`main_elsevier.tex`) uses `xeCJK` for Chinese text and `\setCJKmainfont{SimSun}`. `pdflatex` cannot handle these — it either crashes or produces incomplete output. When the first pass fails or produces a broken `.aux`, bibtex is never invoked, and `[?]` appears.

## Evidence

### .aux file exists and is correct
- Contains `\citation{...}` lines for all 18 citation keys
- Contains `\bibdata{bib/references}` pointing to correct bib file
- Contains resolved `\bibcite{...}` entries from a previous successful build

### .bbl file exists and is correct
- Contains all 18 references with proper formatting
- All DOI links present

### .vscode/settings.json uses pdflatex
```json
"latex-workshop.latex.recipe.default": "latexmk",
"latex-workshop.latex.tools": [
  {
    "name": "latexmk",
    "command": "C:/texlive/2026/bin/windows/latexmk.exe",
    "args": ["-synctex=1", "-interaction=nonstopmode", "-file-line-error", "-pdf", "%DOC%"]
  }
]
```

The `-pdf` flag tells latexmk to use pdflatex. This is incompatible with xeCJK.

## Fix
1. Add `xelatex` tool definition
2. Add `bibtex` tool definition
3. Create 4-step recipe: xelatex → bibtex → xelatex → xelatex
4. Set as default recipe
5. Clean auxiliary files
6. Rebuild
