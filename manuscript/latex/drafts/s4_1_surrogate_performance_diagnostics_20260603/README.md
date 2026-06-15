# S4.1 Frozen-Model Diagnostic Performance Audit

**Date:** 2026-06-04
**Task:** S4.1 diagnostic evaluation and Fig.4 generation

## Objective

Generate comprehensive diagnostic metrics for the 6 frozen downstream surrogate models and create Fig.4 for the manuscript.

## Status: COMPLETE

## What was done

1. Extracted diagnostic metrics from pre-computed benchmark CSV (`03_full_benchmark_results.csv`)
2. Generated summary metric tables for all 6 tasks
3. Generated phase-risk label-wise metrics
4. Created Fig.4 with 3 panels:
   - (a) Performance summary cards
   - (b) Compact diagnostic heatmap
   - (c) Task-to-evidence mapping
5. Created Fig.4 LaTeX include file
6. Built LaTeX and verified

## Key findings

- All frozen models provide screening-adequate sealed metrics
- Binary classifiers show complementary ROC-AUC from 0.857 to 0.963
- HV regression shows RMSE=96.2 HV and MAE=61.6 HV
- phase-risk per-seed benchmark macro PR-AUC (0.707) differs from sealed value (0.8585) — sealed value retained as primary
- phase-risk label-wise PR-AUC ranges from 0.269 (Sigma, low prevalence) to 0.977 (SS)

## Protected artifacts (unchanged)

- All 6 frozen model pipelines
- All feature subsets
- All candidate predictions
- All T1-T5 scores
- All Pareto assignments
- All reference-profile scalarizations
- All VC selections

## Files generated

See audit directory listing.
