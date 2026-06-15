# Current Manuscript Structure Report

**Date:** 2026-06-09

## 1. Manuscript/ top-level tree

```
manuscript/
├── PROJECT_HANDOFF_LOG.md          # Primary handoff
├── REPOSITORY_MANAGEMENT.md        # New — repository management record
├── latex/                          # LaTeX source + formal figures
│   ├── main_elsevier.tex
│   ├── supplementary_information.tex
│   ├── sections/                   # 5 section tex files
│   ├── figures/                    # fig1–fig6, si_spearman
│   ├── bib/                        # references.bib
│   ├── styles/                     # journal_macros, notation
│   ├── planning/                   # Framework, title/fig/table plans
│   └── drafts/                     # Draft tex, source packs
├── figures/                        # Prototype/demo figures (pre-LaTeX)
│   ├── fig1_framework_*/           # Framework figure trials
│   ├── fig6/                       # SHAP panel trials (v1–v3)
│   ├── shap_code_pool_examples/    # HV-high SHAP template
│   └── shap_visual_design_v*/      # Visual design iterations
├── workflow_audits/                # ~1119 items across 80+ audit dirs
├── material_pool_repository/       # Material pool (29 items)
├── chapter_audits/                 # Legacy chapter audits
└── trash/                          # Cleanup staging (0 files moved)
```

## 2. Folder purpose summary

| Folder | Purpose | Status |
|---|---|---|
| `manuscript/latex/` | Active manuscript source | Clean |
| `manuscript/latex/figures/` | Formal figures (fig1–fig6, SI) | Active, but contains 202 legacy demo paths |
| `manuscript/figures/` | Demo/prototype figures | Active, needs `figures_demo/` formalization |
| `manuscript/workflow_audits/` | All audit records | Active, 80+ directories |
| `manuscript/material_pool_repository/` | Frozen material pool | Active, snapshot 20260608 |
| `manuscript/chapter_audits/` | Legacy chapter audits | Inactive, superseded |
| `manuscript/latex/drafts/` | Writing drafts | Semi-active |

## 3. Issues found

### 3.1 Demo files inside manuscript/latex/figures/ — **202 legacy paths**

SHAP panel trial directories (`fig6_shap_intrinsic_panels/`, `fig6_shap_panels_publication_qc_v*/`, `fig6_shap_panels_formal_final*/`) and dataset-coverage trial directories (`fig4/per_task_diagnostics*/`, `fig4/fig4_dataset_*/`) are demo/trial outputs stored inside the formal-figure directory.

**Recommendation:** After verifying no active LaTeX `\includegraphics` references, migrate to `manuscript/figures_demo/legacy_20260609/`. Do NOT delete.

### 3.2 Final figures lack explicit provenance

Current active formal figures (fig1–fig6) at `manuscript/latex/figures/fig*/` do not consistently have README or SOURCE_TRACE files documenting their generation scripts.

**Recommendation:** Add brief provenance files to each active final-figure directory.

### 3.3 Workflow audit vs final outputs not clearly separated

Workflow audit directories contain both audit records and intermediate figure outputs. The `manuscript/workflow_audits/` tree has 1119 items.

**Recommendation:** Figure outputs inside audit dirs should be considered demo by default; final promotion requires explicit copying to `manuscript/latex/figures/`.

### 3.4 No `figures_demo/` directory exists

The proposed `manuscript/figures_demo/` directory for demo/trial outputs does not yet exist. All current demo outputs land in `manuscript/figures/`.

**Recommendation:** Create `manuscript/figures_demo/` and route future demo outputs there.

### 3.5 Handoff points to material pool but not repository management

The handoff had material-pool linkage but no repository-management linkage.

**Fix applied:** Handoff now includes repository-management section pointing to `REPOSITORY_MANAGEMENT.md`.

## 4. Proposed migration plan (NOT executed)

1. Create `manuscript/figures_demo/`
2. Migrate legacy demo paths from `manuscript/latex/figures/` → `manuscript/figures_demo/legacy_20260609/`
3. Add provenance files to active final-figure directories
4. Route all future CC demo outputs to `manuscript/figures_demo/`

## 5. Statistics

| Metric | Count |
|---|---|
| Total items in manuscript/ | 2070 |
| Formal figure directories | 251 items |
| Legacy demo in formal figures | 202 paths |
| Workflow audit items | 1119 |
| Material pool items | 29 |
| Handoff/control items | 20 |
