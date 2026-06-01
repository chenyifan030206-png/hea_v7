# 04_LATEX_WORKSHOP_SETTINGS_PATCH.md — Settings Changes

## Old settings (PROBLEMATIC)

```json
"latex-workshop.latex.recipe.default": "latexmk",
"latex-workshop.latex.tools": [
  {
    "name": "latexmk",
    "command": "C:/texlive/2026/bin/windows/latexmk.exe",
    "args": ["-synctex=1", "-interaction=nonstopmode", "-file-line-error", "-pdf", "%DOC%"]
  },
  {
    "name": "pdflatex",
    "command": "C:/texlive/2026/bin/windows/pdflatex.exe",
    "args": ["-synctex=1", "-interaction=nonstopmode", "-file-line-error", "%DOC%"]
  }
],
"latex-workshop.latex.recipes": [
  { "name": "latexmk", "tools": ["latexmk"] },
  { "name": "pdflatex", "tools": ["pdflatex"] }
]
```

**Problems:**
1. `latexmk -pdf` forces pdflatex — incompatible with xeCJK/Chinese text
2. No bibtex tool defined
3. Single-tool recipes — no xelatex→bibtex→xelatex→xelatex chain
4. Hard-coded absolute paths to TeX Live binaries (fragile across machines)

## New settings (FIXED)

```json
"latex-workshop.latex.recipe.default": "first",
"latex-workshop.latex.tools": [
  {
    "name": "xelatex",
    "command": "xelatex",
    "args": ["-synctex=1", "-interaction=nonstopmode", "-file-line-error", "%DOC%"]
  },
  {
    "name": "bibtex",
    "command": "bibtex",
    "args": ["%DOCFILE%"]
  }
],
"latex-workshop.latex.recipes": [
  {
    "name": "HEA_v7: xelatex → bibtex → xelatex×2",
    "tools": ["xelatex", "bibtex", "xelatex", "xelatex"]
  },
  {
    "name": "HEA_v7: xelatex only",
    "tools": ["xelatex"]
  }
]
```

**Fixes:**
1. `xelatex` tool — proper compiler for xeCJK/Chinese
2. `bibtex` tool — runs bibliography generation
3. 4-step recipe — full citation resolution cycle
4. Default `"first"` — uses the first recipe (HEA_v7 full cycle)
5. Relative command names — relies on PATH, portable

## Preserved settings
- Python interpreter path, pytest, extraPaths — unchanged
- PDF viewer tab, synctex keybinding — unchanged
- Clean file types + subfolder enabled — retained
