# Mainline Protection Confirmation

**Date:** 2026-06-04
**Task:** S4.1 diagnostic evaluation and Fig.4 generation

## Protected Artifacts — ALL UNCHANGED

| Artifact | Status | Verified |
|---|---|---|
| Frozen model pipelines (6 .joblib files) | UNCHANGED | YES |
| Feature subsets (FS1/FS4/FS5) | UNCHANGED | YES |
| Candidate predictions | UNCHANGED | YES |
| T1-T5 evidence-line scores | UNCHANGED | YES |
| Pareto rank assignments | UNCHANGED | YES |
| Reference-profile scalarizations | UNCHANGED | YES |
| VC selection (VC-1 through VC-S1) | UNCHANGED | YES |
| Sealed metrics in 02_final_model_composition.csv | UNCHANGED | YES |
| Fig.3 source and figure | UNCHANGED | YES |

## Operations performed

1. Read-only extraction from `03_full_benchmark_results.csv`
2. Read-only extraction from `02_final_model_composition.csv`
3. Read-only extraction from hyperparameter provenance table
4. Generated diagnostic summary tables (new files in audit directory)
5. Generated Fig.4 (new figure in fig4 directory)
6. Created Fig.4 LaTeX include (new file)

## What was NOT done

- No model loading, refitting, or retraining
- No feature subset modification
- No candidate screening rerun
- No ranking overwrite
- No VC selection change
- No challenger/HPO model insertion into mainline

## Confirmation

All frozen models and downstream candidate workflow remain unchanged.
Diagnostic metrics are derived from existing benchmark data only.
