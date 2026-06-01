# 00_CLEANUP_PLAN_README.md — Full-Manuscript Old-Route Residue Scan & Cleanup Plan

**Date:** 2026-05-19
**Task:** Read-only scan of all LaTeX section files, table files, macros, and planning files for old-route residues. Produce ordered cleanup plan.
**Scope:** Audit only — no source files modified.

## Files created in this audit

| File | Content |
|---|---|
| `00_CLEANUP_PLAN_README.md` | This file |
| `01_FILES_SCANNED.md` | Complete file inventory scanned |
| `02_RESIDUE_INVENTORY.csv` | Every residue with file, line, type, severity |
| `03_SECTION_TITLE_MISMATCH_TABLE.csv` | Current vs. target section titles |
| `04_FORBIDDEN_TERM_OCCURRENCES.csv` | All forbidden term hits with context |
| `05_TABLE_AND_CAPTION_RESIDUE_SCAN.md` | Table/caption-specific analysis |
| `06_CLEANUP_ORDER_AND_PATCH_PLAN.md` | Ordered patch plan with rationale |
| `07_BEFORE_AFTER_EXAMPLES.md` | Key before/after transformation examples |
| `08_USER_DECISION_POINTS.md` | Decisions requiring user approval |
| `09_PROTECTION_CHECK.md` | Protected artifact confirmation |
| `SOURCE_TRACE_MAP.csv` | Source trace for findings |

## Summary of findings

- **12 section/subsection title mismatches** vs. VC title map
- **1 major forbidden-term hit** in active manuscript file (`Applicability-aware CAND discovery`)
- **2 table files** with CAND terminology (Table 1 all-placeholder, Table 2 CAND-labeled)
- **1 macro file** defining `\cand` = "CAND"
- **1 archived draft** (not active) with extensive CAND references
- **1 planning file** (not manuscript-facing) with old planning terminology
- **0 residues in Introduction** (confirmed clean)

## Protected artifact confirmation

No LaTeX sections, references.bib, datasets, models, candidates, SHAP artifacts, figures, experimental files, rankings, old ML outputs, frozen artifacts, or previous screening outputs were modified.
