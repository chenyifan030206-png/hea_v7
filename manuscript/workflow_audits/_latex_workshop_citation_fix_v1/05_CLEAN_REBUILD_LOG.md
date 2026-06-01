# 05_CLEAN_REBUILD_LOG.md — Clean Rebuild Record

## Files cleaned before rebuild (12)

| File | Reason |
|---|---|
| `main_elsevier.aux` | Stale auxiliary — may have been from alternate jobname |
| `main_elsevier.bbl` | Stale bibliography — may not match current aux |
| `main_elsevier.blg` | Did not exist |
| `main_elsevier.log` | Stale log |
| `main_elsevier.out` | Stale |
| `main_elsevier.synctex.gz` | Stale |
| `main_elsevier.spl` | elsarticle auxiliary |
| `main_elsevier.pdf` | Old PDF with possible [?] citations |
| `main_elsevier_cleanup_patch_v1.aux` | Alternate jobname aux |
| `main_elsevier_cleanup_patch_v1.bbl` | Alternate jobname bbl |
| `main_elsevier_cleanup_patch_v1.blg` | Alternate jobname blg |
| `main_elsevier_cleanup_patch_v1.log` | Alternate jobname log |
| `main_elsevier_cleanup_patch_v1.pdf` | Alternate jobname PDF |
| `main_elsevier_cleanup_patch_v1.spl` | Alternate jobname spl |

## Rebuild commands

```
Set-Location "C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\latex"

# Pass 1: xelatex (generates .aux with \citation lines)
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
→ Output: main_elsevier.pdf (4 pages, undefined citations expected)

# Pass 2: bibtex (reads .aux, writes .bbl)
bibtex main_elsevier
→ Output: main_elsevier.bbl (18 entries), main_elsevier.blg

# Pass 3: xelatex (reads .bbl, writes \bibcite into .aux)
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
→ Output: main_elsevier.pdf (5 pages, citations resolved)

# Pass 4: xelatex (stabilizes cross-references)
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
→ Output: main_elsevier.pdf (5 pages, cross-references stable)
```

## Rebuild result: PASS

| Metric | Value |
|---|---|
| Pages | 5 |
| Fatal errors | 0 |
| Undefined citations | 0 |
| Resolved \bibcite entries in .aux | 18/18 |
| References in .bbl | 18/18 |
| Font warnings | 1 (SimSun bold — not a problem for submission) |
