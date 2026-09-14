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

## 2A. Unique-mainline governance and cross-worktree provenance

`manuscript/PROJECT_HANDOFF_LOG.md`, especially Sections 1A and 1E, is the authoritative current-mainline record. Older planning documents, audit reports, worktree proposals, and historical action-log entries remain provenance sources but do not define a competing manuscript route.

The only active mainline registered on 2026-09-07 is:

```text
frozen multi-objective screening artifacts
-> role-defined validation-composition prioritization
-> four prior experimental anchors (A/VC-4, B/VC-1, C/VC-5, D/VC-6)
-> laser cladding on 316L
-> candidate-level experimental feedback
-> task-wise transfer calibration
-> AL-CAL1 information-acquisition experiment
-> five-point feedback update
-> AL-OPT1 final optimized composition
-> final laser-cladding validation and evidence-bounded interpretation
```

Folder and provenance mapping:

| Content | Authoritative/current location | Management rule |
|---|---|---|
| Current unique mainline and scientific boundaries | `manuscript/PROJECT_HANDOFF_LOG.md`, Sections 1A and 1E | Read first; overrides conflicting historical route descriptions |
| Frozen ML and candidate provenance | Existing main-repository model, report, and workflow-audit locations indexed by handoff | Read-only unless separately authorized; no refit, rescore, or ranking overwrite |
| Four-anchor experimental bookkeeping | Main-repository experimental audits plus the validated feedback packages indexed by their provenance records | Use candidate-level records; do not infer completion from filenames |
| Latest task-wise transfer/active-learning method provenance | `C:/Users/user/Desktop/科研小论文/hea_v7_worktrees/cross-process-transfer-active-learning-v3-1-20260801/`, commit `e5d35d84b90e263fe945ff6ebe6176f16b675427` | Method/provenance source; synthetic candidates are software checks, not real recommendations |
| Current governance-update audit | `manuscript/workflow_audits/mainline_governance_update_20260907/` | Contains the source trace, change scope, checks, and protected-artifact confirmation |

The 316L substrate and exclusion of coherent-nanoprecipitate contribution are active scientific boundaries. Folder names or older records containing AlSi10Mg, L1_2, precipitation-targeted, seven-VC-only, independent-route, or pre-closed-loop language are historical evidence only. Do not rename, move, or delete those historical folders solely to make their names match the current narrative.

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

Current material pool: `manuscript/material_pool_repository/snapshot_20260720/`
Index: `manuscript/material_pool_repository/MATERIAL_POOL_REPOSITORY_INDEX.md`

## 8. Legacy path issues

**202 legacy demo/trial paths found inside `manuscript/latex/figures/`.** These include:
- `fig4/per_task_diagnostics/`, `fig4/per_task_diagnostics_v2/`, `fig4/per_task_diagnostics_final/`, `fig4/per_task_diagnostics_final_corrected/`
- `fig4/fig4_dataset_coverage/`, `fig4/fig4_dataset_coverage_single_panels_v2/`, `fig4/fig4_dataset_coverage_single_panels_v3/`
- `fig4/fig4_dataset_architecture_*/`, `fig4/fig4_dataset_architecture_redesign*/`
- `fig6_shap_intrinsic_panels/`, `fig6_shap_panels_publication_qc_v*/`, `fig6_shap_panels_formal_final*/`

**Proposed migration (NOT executed):** Move legacy demo directories to `manuscript/figures_demo/legacy_20260609/` after verifying no active LaTeX references depend on them.

## 9. Update protocol

Every future Codex task that creates files must state:
- Whether output is demo or final
- Exact output directory
- Whether LaTeX insertion is expected
- Whether handoff or repository management record needs updating

## 10. Codex/assistant coordination rule

1. Prompt must specify if output is `demo` or `final`.
2. Demo outputs → `manuscript/figures_demo/`.
3. Final manuscript figures → `manuscript/latex/figures/`.
4. Workflow logs and QC reports → `manuscript/workflow_audits/`.
5. Handoff remains the top-level control document.
6. Material pool managed through handoff; never duplicated into figure-output folders.
7. No script shall silently write into `manuscript/latex/figures/` unless the task explicitly says the output is final.

## 11. Recent repository records

- 2026-09-07: Registered the unique closed-loop manuscript mainline in `manuscript/PROJECT_HANDOFF_LOG.md` and this repository-management record. The registered route uses the frozen screening provenance, four prior anchors A/VC-4, B/VC-1, C/VC-5, and D/VC-6 on 316L, task-wise transfer calibration, one AL-CAL1 information-acquisition experiment, a five-point update, and one AL-OPT1 final optimized composition followed by experimental validation. Coherent-nanoprecipitate contribution is excluded from the active mechanism narrative. Added cross-worktree provenance and version-precedence rules; updated the current material-pool pointer to `snapshot_20260720/`. No directory migration, file move, model fitting, candidate screening, ranking change, experimental-data edit, figure edit, or LaTeX edit was performed. Audit path: `manuscript/workflow_audits/mainline_governance_update_20260907/`.

- 2026-06-16: Minor manuscript text repair and phase-risk label-wise SHAP demo/supporting figure title update completed. Active Section 3/4 text patched; demo/supporting label-wise SHAP figure regenerated from existing CSV under `manuscript/figures_demo/s4_3_phase_labelwise_shap/20260616/` with `Unknown phase` display title. No formal figure promotion and no directory role changes. Audit path: `manuscript/workflow_audits/s4_3_minor_text_and_labelwise_shap_title_fix_20260616/`.

- 2026-06-16: S4.3/S4.4 targeted text patch, formal Fig.8 replacement, and phase-risk label-wise SHAP demo/supporting figure generation completed. Active Fig.8 updated under formal LaTeX figure path using user-confirmed revised figure. Label-wise SHAP supporting figure generated under `manuscript/figures_demo/s4_3_phase_labelwise_shap/20260616/` and not promoted to formal LaTeX figures. Audit path: `manuscript/workflow_audits/s4_3_s4_4_fig8_labelwise_shap_update_20260616/`. No directory role changes.

- 2026-06-15: Targeted manuscript repair completed after S3 Methods backfill. Resolved unresolved Git conflict markers in `manuscript/latex/sections/01_introduction.tex`; repaired S3.3 phase-risk micro-PR-AUC equation layout and separated micro precision/recall equation numbering in `manuscript/latex/sections/03_materials_methods.tex`; changed Table 2 to a selected-surrogate-model summary; cleaned Fig.3 caption to remove internal audit terminology without regenerating figure files. Build output updated: `manuscript/latex/main_elsevier.pdf`. Audit path: `manuscript/workflow_audits/s3_intro_formula_caption_repair_20260615/`. No directory role changes.

- 2026-06-15: Formal manuscript text-backfill task completed for Methods Section 3. Active LaTeX section modified: `manuscript/latex/sections/03_materials_methods.tex`. Formal figures were not regenerated; Fig.3 active file was only referenced by the LaTeX build, not modified. Build output updated: `manuscript/latex/main_elsevier.pdf`. Audit path: `manuscript/workflow_audits/s3_methods_backfill_20260615/`. No directory role changes.

