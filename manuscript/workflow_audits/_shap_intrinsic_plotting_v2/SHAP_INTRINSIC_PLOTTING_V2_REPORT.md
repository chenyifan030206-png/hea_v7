# SHAP Intrinsic-Only Plotting v2 — Report

**Date:** 2026-05-21
**Environment:** hea_v7 conda (matplotlib 3.10.9, pandas 3.0.2)
**Model retraining:** NO
**Model modification:** NO
**Feature deletion from model:** NO
**Plot filtering only:** YES

## Source data

| Source | Path |
|---|---|
| Intrinsic SHAP summary | `manuscript/workflow_audits/_shap_interpretation_protocol_v1/SHAP_INTRINSIC_DESCRIPTOR_SUMMARY.csv` |
| Feature label map | `manuscript/workflow_audits/_shap_interpretation_protocol_v1/MANUSCRIPT_FEATURE_LABEL_MAP.csv` |
| Feature group map | `manuscript/workflow_audits/_shap_interpretation_protocol_v1/SHAP_FEATURE_GROUP_MAP.csv` |

## Plots generated (5 plots × 3 formats = 15 files)

| Figure | Tasks | Features | Type | Suggested use |
|---|---|---|---|---|
| **A**: Comparative overview | HV-high, YS-high, UTS-high, EL-good | Top 14 intrinsic across tasks | Bubble heatmap | **Main text Section 4.3** |
| **B**: HV-high top-8 | HV-high | Top 8 intrinsic | Horizontal bar | **Main text or SI** |
| **C1**: YS-high top-8 | YS-high | Top 8 intrinsic | Horizontal bar | **SI only** |
| **C2**: UTS-high top-8 | UTS-high | Top 8 intrinsic | Horizontal bar | **SI only** |
| **C3**: EL-good top-8 | EL-good | Top 8 intrinsic | Horizontal bar | **SI only** |

## Context/test-condition features excluded from display

The following features were excluded from all plots (present in frozen model but filtered for visualization):

| Feature | Group | Reason |
|---|---|---|
| `test_temperature_C` | context | Test condition, not alloy design |
| `is_high_temperature_test` | context | Test condition flag |
| `is_room_temperature_test` | context | Test condition flag |
| `test_temperature_missing_flag` | context | Data quality flag |
| `proc_CAST` | context | Processing context |
| `proc_ANNEAL` | context | Processing context |
| All other context-group features | context | Literature-data artifact |

**Note:** These features remain in the frozen models. They were only excluded from visualization to focus the figure on alloy-intrinsic descriptors. Their contribution is documented in the SHAP interpretation audit.

## Per-plot assessment

### Figure A: Comparative overview — RECOMMENDED FOR MAIN TEXT

- **Why better than Stage 1:** Stage 1 mixed context and intrinsic features in the same heatmap. v2 shows only intrinsic descriptors, with group color-coding and bubble sizing.
- **Caveat:** Caption must state "Context and test-condition descriptors were excluded from this intrinsic-descriptor view."
- **Data integrity:** All values from frozen TreeExplainer SHAP, seed=42, 1500 explanation samples.

### Figure B: HV-high top-8 — MAIN TEXT OR SI

- **Why better than Stage 1:** Stage 1 used raw feature names without group annotation. v2 uses manuscript-facing labels and group coloring.
- **Caveat:** HV-high is the only task with zero context contamination — safe for main text.
- **Data integrity:** Intrinsic-only; no context features exist in HV-high top 20.

### Figures C1–C3: Per-task SI set — SI ONLY

- **Why better than Stage 1:** Stage 1 showed these tasks with context features dominating. v2 filters to intrinsic-only and adds group coloring.
- **Caveat:** These tasks have context-dominant full-feature SHAP. The intrinsic-only view is a filtered subset; the full picture is documented in the audit.
- **Caption must include:** "Full-feature SHAP for this task is context-sensitive; context features are excluded here to visualize alloy-intrinsic descriptors only."

## Feature label map usage

All plots use `MANUSCRIPT_FEATURE_LABEL_MAP.csv` short_label. No raw feature names appear in visible labels. Group colors follow the project's 4 intrinsic group classification from `feature_group()` in `run_fullsearch.py`.

## Protection confirmation

| Check | Status |
|---|---|
| Model retraining | NO |
| Model modification | NO |
| Feature deletion from model | NO |
| HPO/Optuna | NO |
| Candidate screening | NO |
| Datasets modified | NO |
| Frozen artifacts modified | NO |
| references.bib modified | NO |
| LaTeX sections modified | NO |
| Only audit + figure directories written | YES |
