# S4.1 Surrogate Performance Material Pool

**Date:** 2026-06-03

## Status

| Item | Status |
|---|---|
| Sealed metrics verified | YES — `02_final_model_composition.csv` |
| Model families verified | YES — `final_hyperparameter_provenance_table.csv` |
| CV protocol documented | YES — 2 seeds, 3-fold OOF |
| Fig.3 active and clean | YES — no-dummy vertical benchmark |
| OOF predictions saved | **NO** — per-sample OOF not archived |
| PR curves available | **NO** — need OOF recomputation (diagnostic only) |

## READY_TO_WRITE = YES

S4.1 can be drafted with sealed metrics, model-family context from deconflicted Fig.3, and evidence-line mapping. PR curves and OOF diagnostics are deferred to diagnostic-only audit.

## Missing items

1. Per-sample OOF predictions — not saved (acceptable; S4.1 can use sealed metrics)
2. Phase-risk per-label PR-AUC — partially available from benchmark CSV
3. OOF diagnostic plots — need read-only recomputation from frozen Pipelines (deferred)

## Recommended Fig.4

Panel A: sealed primary metric bar/dot chart for 6 tasks.
Panel B: task-to-evidence mapping strip.
Panel C (optional): phase-risk label-wise PR-AUC.

## Current Fig.3 status

Active in manuscript: `fig3_vertical_deconflicted_no_dummy_benchmark.pdf`. No Dummy, no contribution stacking, no challenger models. Clean.
