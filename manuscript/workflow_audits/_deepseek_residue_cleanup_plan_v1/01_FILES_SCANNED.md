# 01_FILES_SCANNED.md — Complete File Inventory

## Active manuscript files (included via `\input` in main_elsevier.tex)

| File | Status | Residues found |
|---|---|---|
| `manuscript/latex/sections/01_introduction.tex` | **CLEAN** | 0 |
| `manuscript/latex/sections/02_collaborative_screening_framework.tex` | Title mismatch | 1 (Chinese title vs. English target) |
| `manuscript/latex/sections/03_materials_methods.tex` | Section + 4 subsection mismatches | 5 |
| `manuscript/latex/sections/04_results_discussion.tex` | Section + 7 subsection mismatches, 1 major forbidden term | 8 |
| `manuscript/latex/sections/05_conclusions.tex` | Placeholder only | 0 (just `\placeholder{}`) |
| `manuscript/latex/tables/table1_task_role_claim_boundary.tex` | All-placeholder, CAND-free | 0 |
| `manuscript/latex/tables/table2_cand_shortlist.tex` | CAND-labeled placeholder, filename uses "cand" | 3 |
| `manuscript/latex/main_elsevier.tex` | Clean structure | 0 |

## Macro/style files

| File | Status | Residues found |
|---|---|---|
| `manuscript/latex/styles/journal_macros.tex` | `\cand` = "CAND", `\phasecompat` = "phase-compatibility filter" | 2 |
| `manuscript/latex/styles/notation.tex` | Clean | 0 |

## Archived/non-active files (NOT \input'd by main_elsevier.tex)

| File | Status | Residues found |
|---|---|---|
| `manuscript/latex/sections/02_collaborative_screening_framework.before_draft.tex` | Archived draft with extensive old-route text | ~20+ CAND/CAND-ID references |
| `manuscript/latex/sections/02_collaborative_screening_framework.before_chinese.tex` | Duplicate of active file (same Chinese title) | 1 (same as active) |

## Planning files (not manuscript-facing)

| File | Status | Notes |
|---|---|---|
| `manuscript/latex/planning/00_full_manuscript_logic_plan.tex` | Planning document | Contains old-route terms in planning context — not manuscript prose |

## Reference files read for target comparison

| File | Purpose |
|---|---|
| `manuscript/latex/planning/final_section_title_map_vc_mainline.md` | Target section titles |
| `manuscript/latex/planning/final_figure_table_plan_vc_mainline.md` | Target Table 2 spec |
| `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md` | Target framework |
| `CLAUDE.md` | Forbidden term list |
| `manuscript/PROJECT_HANDOFF_LOG.md` | Known residue summary |
| `manuscript/latex/drafts/_writing_training/HEA_V7_FORBIDDEN_AND_ALLOWED_CLAIM_LANGUAGE.md` | Forbidden/allowed language |

## Total files scanned: 14
