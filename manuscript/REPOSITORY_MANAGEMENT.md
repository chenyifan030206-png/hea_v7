# Repository Management Record

**Created:** 2026-06-09
**Status:** ACTIVE

## 1. Purpose

This record defines folder roles, figure-output rules, and handoff linkage for the HEA_v7 manuscript repository.

## 2. Current manuscript folder structure

```
manuscript/
├── PROJECT_HANDOFF_LOG.md          # Primary handoff (project-level control)
├── REPOSITORY_MANAGEMENT.md        # This file
├── latex/                          # LaTeX manuscript
│   ├── main_elsevier.tex           # Primary manuscript document
│   ├── supplementary_information.tex
│   ├── sections/                   # Section tex files (01--05)
│   ├── figures/                    # Final manuscript figures (active)
│   ├── bib/                        # references.bib
│   ├── styles/                     # journal_macros, notation
│   ├── planning/                   # Framework, figure/table plans
│   └── drafts/                     # Writing drafts, training, source packs
├── figures/                        # Demo/working/prototype figures
│   ├── fig1_framework_v1/
│   ├── fig6/shap_panels*/          # SHAP panel trials (v1--v3)
│   ├── shap_code_pool_examples/
│   └── ... (legacy demo outputs)
├── workflow_audits/                # All workflow audit directories
│   ├── repository_management_YYYYMMDD/
│   ├── fig6_shap_final_v1_YYYYMMDD/
│   ├── s4_1_*/ s4_2_*/ s4_3_*/    # Section-specific audits
│   └── ...
├── material_pool_repository/       # Frozen material pool snapshots
│   ├── MATERIAL_POOL_REPOSITORY_INDEX.md
│   └── snapshot_YYYYMMDD/
└── chapter_audits/                 # Chapter-level audit records (legacy)
```

## 3. Directory role table

| Directory | Current role | Allowed content | Write rule | Status |
|---|---|---|---|---|
| `manuscript/latex/` | LaTeX source | tex, cls, sty, bib, bbl, pdf | Manuscript builds only | ACTIVE |
| `manuscript/latex/figures/` | Formal figures | Final QC-approved figures only | Explicit approval required | ACTIVE (202 legacy demo paths) |
| `manuscript/figures/` | Demo/working figures | Prototypes, trials, drafts | Any demo output | ACTIVE |
| `manuscript/figures_demo/` | Proposed demo root | Demo, trial, QC, intermediate outputs | Default for non-final outputs | **PROPOSED — not yet created** |
| `manuscript/workflow_audits/` | Workflow audits | Audit logs, QC reports, source traces | Every substantive task | ACTIVE |
| `manuscript/material_pool_repository/` | Material pool | Frozen fact locks, registries, completeness ledgers | Updates via handoff | ACTIVE |
| `manuscript/latex/drafts/` | Writing drafts | Draft tex, source packs, training docs | Draft-phase only | ACTIVE |
| `manuscript/latex/planning/` | Planning documents | Framework, title maps, figure/table plans | Reference only | ACTIVE |

## 4. Figure-output policy

### Demo and working figures
All demo, trial, intermediate, draft, QC, and exploratory figures must be written under:
`manuscript/figures_demo/`

Recommended structure: `manuscript/figures_demo/<task_slug>/<YYYYMMDD_run_label>/`

### Formal manuscript figures
Only final, QC-approved figures ready for LaTeX reference may be written under:
`manuscript/latex/figures/`

Recommended structure: `manuscript/latex/figures/<figure_id>/`

### Promotion rule
A figure moves from demo to formal only after:
1. Scientific content approved
2. Labels and terminology approved
3. Source/provenance recorded
4. Output formats complete (pdf + svg + png)
5. Final path explicitly requested

Promotion = copying approved file into `manuscript/latex/figures/`; do NOT delete the demo source.

## 5. Script output rule

All figure-generation scripts must expose an explicit output directory:
- Demo: `outdir = manuscript/figures_demo/<task_slug>/<date_run>/`
- Final: `outdir = manuscript/latex/figures/<figure_id>/`
- Never use implicit default output paths.

## 6. Handoff linkage

Handoff (`PROJECT_HANDOFF_LOG.md`) is the project-level control index. It points to:
- Material pool: `manuscript/material_pool_repository/`
- Repository management: `manuscript/REPOSITORY_MANAGEMENT.md`
- Latest workflow audits: `manuscript/workflow_audits/`
- This file is subordinate to handoff.

## 7. Material pool linkage

Current material pool: `manuscript/material_pool_repository/snapshot_20260608/`
Index: `manuscript/material_pool_repository/MATERIAL_POOL_REPOSITORY_INDEX.md`

## 8. Legacy path issues

**202 legacy demo/trial paths found inside `manuscript/latex/figures/`.** These include:
- `fig4/per_task_diagnostics/`, `fig4/per_task_diagnostics_v2/`, `fig4/per_task_diagnostics_final/`, `fig4/per_task_diagnostics_final_corrected/`
- `fig4/fig4_dataset_coverage/`, `fig4/fig4_dataset_coverage_single_panels_v2/`, `fig4/fig4_dataset_coverage_single_panels_v3/`
- `fig4/fig4_dataset_architecture_*/`, `fig4/fig4_dataset_architecture_redesign*/`
- `fig6_shap_intrinsic_panels/`, `fig6_shap_panels_publication_qc_v*/`, `fig6_shap_panels_formal_final*/`

**Proposed migration (NOT executed):** Move legacy demo directories to `manuscript/figures_demo/legacy_20260609/` after verifying no active LaTeX references depend on them.

## 9. Update protocol

Every future CC task that creates files must state:
- Whether output is demo or final
- Exact output directory
- Whether LaTeX insertion is expected
- Whether handoff or repository management record needs updating

## 10. Assistant and CC coordination rule

1. Prompt must specify if output is `demo` or `final`.
2. Demo outputs → `manuscript/figures_demo/`.
3. Final manuscript figures → `manuscript/latex/figures/`.
4. Workflow logs and QC reports → `manuscript/workflow_audits/`.
5. Handoff remains the top-level control document.
6. Material pool managed through handoff; never duplicated into figure-output folders.
7. No script shall silently write into `manuscript/latex/figures/` unless the task explicitly says the output is final.
