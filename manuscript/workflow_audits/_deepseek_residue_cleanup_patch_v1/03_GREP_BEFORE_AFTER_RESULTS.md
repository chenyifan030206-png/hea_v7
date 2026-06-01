# 03_GREP_BEFORE_AFTER_RESULTS.md — Post-Cleanup Forbidden-Term Scan

## Method

Grep for all forbidden terms across active manuscript directories:
- `manuscript/latex/sections/` (active `.tex` files)
- `manuscript/latex/tables/`
- `manuscript/latex/styles/`
- `manuscript/latex/main_elsevier.tex`

Search pattern: `CAND|REP-CAND|Applicability-aware CAND discovery|final innovation seal|benefit-forward comparator|old route|global optimum|best alloy|optimum alloy|AI-discovered alloy|candidate-space`

## Results: ACTIVE FILES — ZERO HITS

| Directory | Hits |
|---|---|
| `manuscript/latex/sections/` (active: 01, 02, 03, 04, 05) | **0** |
| `manuscript/latex/tables/` | **0** |
| `manuscript/latex/styles/` | **0** |
| `manuscript/latex/main_elsevier.tex` | **0** |

## Results: ARCHIVED FILES ONLY (expected)

| File | Hits | Disposition |
|---|---|---|
| `02_collaborative_screening_framework.before_draft.tex` | 1 (in warning header: "historical CAND-route") | Expected — warning text only |
| `02_collaborative_screening_framework.before_chinese.tex` | ~5 (CAND references in body) | Archived, not active |

## Verdict: CLEAN

All active manuscript-facing files are free of forbidden terms. The two archived files with CAND references are not \input'd by main_elsevier.tex.
