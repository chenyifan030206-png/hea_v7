# S3.2 Spearman SI Integration Audit

**Date:** 2026-06-05

## Objective

Place task-specific Spearman rank-correlation group figure as Supplementary Information and cite it in S3.2 as descriptor-space diagnostic context.

## Files read

- `manuscript/latex/figures/spearman@2x@2x.png` — source Spearman group figure
- `manuscript/latex/sections/03_materials_methods.tex` — S3.2 insertion target
- `manuscript/PROJECT_HANDOFF_LOG.md` — handoff log for update

## Files modified

- `manuscript/latex/figures/si_spearman/figS_taskwise_spearman_maps.png` — copied from source
- `manuscript/latex/figures/si_spearman/figS_taskwise_spearman_maps.tex` — SI figure wrapper
- `manuscript/latex/supplementary_information.tex` — SI compilation entry (created)
- `manuscript/latex/sections/03_materials_methods.tex` — Spearman paragraph inserted at end of S3.2 (line 51)
- `manuscript/PROJECT_HANDOFF_LOG.md` — Recent action log updated

## Source figure path

`manuscript/latex/figures/spearman@2x@2x.png` (4.1 MB, user-provided)

## Copied figure path

`manuscript/latex/figures/si_spearman/figS_taskwise_spearman_maps.png`

## SI figure wrapper

`manuscript/latex/figures/si_spearman/figS_taskwise_spearman_maps.tex`

## S3.2 insertion

Inserted between original last paragraph of S3.2 and `\subsection{Surrogate-model development...}`. Uses `Supplementary Fig.~S1` (manual reference, not `\ref`).

## Build results

- Main: 13 pages, 0 errors, 0 undefined citations, 0 undefined control, 0 duplicate
- SI: 2 pages, 0 errors

## Protected-artifact confirmation

No model, feature selection, candidate prediction, T1-T5 score, Pareto rank, profile score, or VC selection modified.
