# Handoff: Spearman Diagnostic Figure Decision

**Date:** 2026-06-05

## Decision

- HV regression Spearman rank-correlation figure is retained as a Supplementary / S3.2 feature-space diagnostic figure.
- It is **not** used as a main S4 result figure.
- It is **not** interpreted as causal evidence, feature independence proof, or model-performance evidence.
- It is used only to inspect descriptor-space structure in a representative task-specific feature subset.
- VIF panel is removed from the main Spearman figure because deterministic composition-derived variables can make VIF unstable or visually distracting.
- Similar Spearman-only figures will be generated for the remaining five task lines as SI-level task-specific diagnostics.

## Scope

1. This decision only affects figure placement and interpretation.
2. It does **not** change: models, feature selection, candidate predictions, T1--T5 scores, Pareto ranks, reference-profile scalarizations, or VC selections.
3. Spearman figures are diagnostic only.
4. HV-reg template has been accepted as the style baseline: square matrix, upper-triangle rho heatmap, lower-triangle bubbles, top x labels, no VIF, no left-side group labels.

## Five task lines covered

| Task | Feature subset | Selected features |
|---|---|---|
| HV-high | FS5_shap_permutation_consensus_top120 | 120 |
| YS-high | FS1_correlation_pruned_t0p95 | 135 |
| UTS-high | FS1_correlation_pruned_t0p95 | 137 |
| EL-good | FS4_ga_multiobjective_pilot | 62 |
| phase-risk | FS1_correlation_pruned_t0p975 | 148 |

## Per-task colormaps (muted, diverging)

Each task uses a distinct diverging colormap to avoid visual repetition across SI figures.
