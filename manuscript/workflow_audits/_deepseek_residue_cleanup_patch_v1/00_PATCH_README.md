# 00_PATCH_README.md — Structural Residue Cleanup Patch v1

**Date:** 2026-05-19
**Task:** Apply approved structural residue cleanup across active LaTeX files.
**Scope:** Section titles, table structure, macros, archived draft header. No data-bearing prose, no VC composition population.

## Decisions applied

| Decision | Action | Status |
|---|---|---|
| D1 | Section 4.4: "Applicability-aware CAND discovery" → "Selection of validation compositions" | APPLIED |
| D2 | Table 2 renamed, caption/label/columns cleaned, placeholder rows only | APPLIED |
| D3 | `\cand` → `\vc`, `\phasecompat` filter removed (grep confirmed zero active usage) | APPLIED |
| D4 | Section 2 Chinese title kept (not changed) | NOT APPLIED (correct) |
| D5 | Archived draft warning header added | APPLIED |

## Files modified (7)

1. `manuscript/latex/sections/03_materials_methods.tex` — 4 subsection titles + labels
2. `manuscript/latex/sections/04_results_discussion.tex` — 7 subsection titles + labels
3. `manuscript/latex/tables/table2_vc_shortlist.tex` — new file (renamed from table2_cand_shortlist.tex)
4. `manuscript/latex/tables/table2_cand_shortlist.tex` — DELETED
5. `manuscript/latex/styles/journal_macros.tex` — `\cand`→`\vc`, `\phasecompat` filter removed
6. `manuscript/latex/main_elsevier.tex` — updated `\input` reference
7. `manuscript/latex/sections/02_collaborative_screening_framework.before_draft.tex` — warning header added

## Build result: PASS

- Jobname: `main_elsevier_cleanup_patch_v1`
- Output: 5 pages
- No fatal errors
- Undefined citations: none (all resolved after bibtex)
- Font warnings: minor (SimSun substitution, non-blocking)

## Protected artifacts: CONFIRMED UNTOUCHED
