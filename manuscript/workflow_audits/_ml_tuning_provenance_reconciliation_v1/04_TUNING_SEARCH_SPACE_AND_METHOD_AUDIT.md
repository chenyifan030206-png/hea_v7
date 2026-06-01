# Tuning search space and method audit

## Method evidence
- `scripts/feature_optimized_mainline_v2/run_fullsearch.py` explicitly labels this as `Controlled tuning proxy`.
- The script compares the selected model with a small alternate hyperparameter sweep for the selected family.
- `04_tuning_summary.md` states that this is a controlled branch-local sweep, not a sealed mainline tuning overwrite.

## Search space evidence
```yaml
random_forest_extra_trees:
  n_estimators: [120, 160, 220]
  min_samples_leaf: [1, 2]
linear:
  alpha_or_C: compact branch-local defaults
notes: Track B and candidate ranking were not used for tuning.
```

## Extracted method properties
- tuning type: controlled branch-local lightweight sweep / proxy, not Optuna-scale Bayesian HPO.
- model families tuned: final selected model families present in `05_selected_feature_subsets.csv` and `04_tuning_results.csv`.
- tuning candidates evaluated: 12
- budget: small candidate sweep; exact row-level params are not preserved in `04_tuning_results.csv`.
- CV protocol: script-level evidence shows `CV_SPLITS = 3`, `SEEDS = [20260509, 20260510]`; tuning section uses `SEEDS[0]`.
- metric used for tuning: task primary metrics are defined in script TASKS, e.g. R2 for HV regression, PR_AUC for binary tasks, macro_PR_AUC for phase-risk.
- feature selection and tuning separation: selected models/features are written before controlled tuning section; tuning is a post-selection branch-local proxy.

## Exclusion evidence
# Leakage-safe protocol

Feature-Optimized Mainline v2 is a replacement-candidate branch. Label-aware
selection is either fold-local inside the estimator pipeline (`FS2`) or treated
as a development-only branch candidate whose limitations are explicitly recorded.

Track B, deployment outputs, candidate rankings, and candidate identities are not
used for feature selection, hyperparameter tuning, or screening weight selection.
Any eventual promotion would require human review and a formal refreeze.

## Missing details
- row-level `params_json` or explicit final selected hyperparameters are not present in `04_tuning_results.csv`.
- Candidate 0 / candidate 1 parameter mapping is partially visible in script but not serialized into the tuning results table.
