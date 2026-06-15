# Manuscript Cleanup Plan

**Date:** 2026-06-08
**Status:** DRY-RUN ONLY (no files moved)

## Active dependencies (DO NOT MOVE)

21 active tex dependencies identified (see ACTIVE_TEX_DEPENDENCIES.csv). All exist.

## Keep (core figures and source data)

- `manuscript/latex/figures/fig1/`, `fig2/`, `fig3/`, `fig4/`, `fig5/`, `si_spearman/`
- `manuscript/latex/sections/`, `styles/`, `bib/`, `planning/`
- `manuscript/latex/supplementary_information.tex`, `main_elsevier.tex`
- `manuscript/latex/figures/fig4_dataset_coverage_final_v4/`
- `manuscript/latex/figures/fig5/fig5a_*`
- `manuscript/PROJECT_HANDOFF_LOG.md`
- `manuscript/material_pool_repository/`

## Safe to move to trash

- Old audit directories already merged into material pool:
  - `manuscript/workflow_audits/s4_1_dataset_coverage_fig4_20260605/` → merged
  - `manuscript/workflow_audits/s4_1_dataset_coverage_single_panels_20260606/` → merged
  - `manuscript/workflow_audits/s4_1_umap_repair_20260606/` → merged
  - `manuscript/workflow_audits/s4_1_dataset_architecture_redesign_20260608/` → merged
- LaTeX auxiliary files: `*.aux`, `*.log`, `*.out`, `*.toc`, `*.fls`, `*.fdb_latexmk`
- Old figure versions superseded by final:
  - `manuscript/latex/figures/fig4_dataset_coverage_single_panels/` (v1)
  - `manuscript/latex/figures/fig4_dataset_coverage_single_panels_v2/` (v2)
  - `manuscript/latex/figures/fig4_dataset_coverage_single_panels_v3/` (v3)
  - `manuscript/latex/figures/fig4_dataset_architecture_single_panels/`
  - `manuscript/latex/figures/fig4_dataset_architecture_redesign/`
  - `manuscript/latex/figures/fig4_dataset_architecture_redesign_v2/`
  - `manuscript/latex/figures/fig4/per_task_diagnostics/` (v1)
  - `manuscript/latex/figures/fig4/per_task_diagnostics_v2/` (v2)
  - `manuscript/latex/figures/fig4/per_task_diagnostics_final/` (v3)
  - `manuscript/latex/figures/fig4/per_task_diagnostics_final_corrected/` (v4)
- Old card/heatmap Fig.4 versions superseded by final assembled Fig.4

## UNCERTAIN — review before moving

- `manuscript/latex/figures/spearman@2x@2x.png` — source for SI Spearman, but also at `si_spearman/figS_taskwise_spearman_maps.png`. Keep source if different.
- `manuscript/latex/figures/fig4/spearman.psd` — source PSD, keep if needed for future edits.

## Pre-move build status

- Main: 15 pages, 0 errors, 0 undefined
- SI: 2 pages, 0 errors

## Post-move checks

- [ ] Main build: verify all \input and \includegraphics paths resolve
- [ ] SI build: verify Spearman figure reference resolves
- [ ] RESTORE_COMMANDS.sh generated and tested
