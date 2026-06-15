# Protected Artifact Confirmation

## Protected artifacts confirmed from project controls

The following are protected and were not modified:

- Frozen model pipelines: `models/feature_optimized_mainline_v2_refreeze_completion/*.joblib`
- Feature selection outputs: `reports/feature_optimized_mainline_v2/05_selected_feature_subsets.csv`
- Candidate predictions and frozen response outputs under `reports/feature_optimized_mainline_v2_refreeze_completion/`
- Candidate artifacts
- SHAP artifacts
- T1--T5 scores
- Pareto ranks
- Reference profiles
- Validation-composition selections
- Experimental raw data
- Old ML outputs
- Previous screening outputs

## Forbidden actions not performed

- No model retraining
- No HPO rerun
- No candidate screening rerun
- No candidate ranking overwrite
- No refreeze
- No replacement of frozen artifacts with audit outputs
- No figure redraw
- No LaTeX build
- No new manuscript-facing scientific claim
- No experimental-result claim

## Files modified by this takeover

Only:

- `manuscript/workflow_audits/codex_takeover_20260611/`
- `manuscript/PROJECT_HANDOFF_LOG.md`

## Pre-existing dirty worktree note

Before Codex takeover edits, git status already showed modified/untracked manuscript and workflow files, including `04_results_discussion.tex`, Fig.8/Fig.9 wrappers, and many workflow audit directories. These were not reverted or modified by the takeover.
