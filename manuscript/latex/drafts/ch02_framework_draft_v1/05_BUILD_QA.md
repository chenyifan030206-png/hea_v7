# 05_BUILD_QA.md — Build Quality Check

## Build command

```
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
bibtex main_elsevier
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
xelatex -interaction=nonstopmode -file-line-error main_elsevier.tex
```

## Results

| Pass | Command | Output |
|---|---|---|
| 1 | xelatex | 4 pages |
| 2 | bibtex | 20 entries processed, 0 warnings |
| 3 | xelatex | 5 pages, all citations resolved |
| 4 | xelatex | 5 pages, cross-references stable |

## Warnings

| Warning | Severity | Status |
|---|---|---|
| Font shape `TU/SimSun(0)/b/n' undefined` | Minor | CJK font substitution — non-blocking |

## Fatal errors: NONE

## New references: BOTH RESOLVED

- Alvi2025_UncertaintyAwareHEA → [19]
- Solomou2018_MultiObjectiveBayesianMaterialsDiscovery → [20]

## Section rendering

All 5 manuscript sections render:
1. Introduction (Chinese, 5 paragraphs)
2. 多目标协同筛选框架 (Chinese, 2 paragraphs — NEW)
3. Materials and Methods (placeholders)
4. Results and Discussion (placeholders)
5. Conclusions (placeholder)

Tables: Table 1 and Table 2 render with placeholders.

## Verdict: BUILD PASS
