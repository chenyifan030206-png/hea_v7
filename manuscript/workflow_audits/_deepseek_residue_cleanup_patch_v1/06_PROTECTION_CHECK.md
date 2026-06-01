# 06_PROTECTION_CHECK.md — Protected Artifact Confirmation

## Protected artifacts — NOT modified

| Category | Status |
|---|---|
| `manuscript/latex/bib/references.bib` | NOT TOUCHED |
| `.bbl` files | NOT TOUCHED |
| datasets | NOT TOUCHED |
| model files | NOT TOUCHED |
| candidate artifacts | NOT TOUCHED |
| SHAP artifacts | NOT TOUCHED |
| figures | NOT TOUCHED |
| experimental files | NOT TOUCHED |
| rankings | NOT TOUCHED |
| frozen artifacts | NOT TOUCHED |
| old ML outputs | NOT TOUCHED |
| previous screening outputs | NOT TOUCHED |
| `01_introduction.tex` | NOT TOUCHED |

## Additional protections

| Action | Status |
|---|---|
| No model retraining | CONFIRMED |
| No candidate screening rerun | CONFIRMED |
| No candidate ranking overwrite | CONFIRMED |
| No frozen artifacts replaced | CONFIRMED |
| No source data modified | CONFIRMED |
| No Section 2 prose written | CONFIRMED |
| No data-bearing Table 2 rows populated | CONFIRMED (placeholder only) |

## Allowed modifications made

| # | File | Modification |
|---|---|---|
| 1 | `manuscript/latex/sections/03_materials_methods.tex` | 4 subsection titles + labels |
| 2 | `manuscript/latex/sections/04_results_discussion.tex` | 7 subsection titles + labels |
| 3 | `manuscript/latex/tables/table2_vc_shortlist.tex` | New file (renamed, structural cleanup) |
| 4 | `manuscript/latex/tables/table2_cand_shortlist.tex` | Deleted |
| 5 | `manuscript/latex/styles/journal_macros.tex` | `\cand`→`\vc`, `\phasecompat` tidy |
| 6 | `manuscript/latex/main_elsevier.tex` | Updated table2 `\input` |
| 7 | `manuscript/latex/sections/02_collaborative_screening_framework.before_draft.tex` | Warning header added |
| — | `manuscript/PROJECT_HANDOFF_LOG.md` | Recent action log updated |
| — | `manuscript/workflow_audits/_deepseek_residue_cleanup_patch_v1/` | 8 audit files created |
