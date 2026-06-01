# HPO split protocol

- Existing frozen OOF split files were not reused as exact fold assignments unless present in benchmark OOF artifacts; this HPO uses deterministic derived CV splits in script memory.
- Regression: KFold 5-fold, shuffle=True, random_state=20260513.
- Classification: StratifiedKFold 5-fold where class counts allow.
- Protocol label: `derived_not_same_as_frozen_oof_protocol`.
- Candidate artifacts not used: yes.
- CAND rows not used: yes.
- Deployment outputs not used for HPO: yes.
- SHAP/candidate ranking not used for HPO objective: yes.

## Leakage protocol source excerpt
# Leakage-safe protocol

Feature-Optimized Mainline v2 is a replacement-candidate branch. Label-aware
selection is either fold-local inside the estimator pipeline (`FS2`) or treated
as a development-only branch candidate whose limitations are explicitly recorded.

Track B, deployment outputs, candidate rankings, and candidate identities are not
used for feature selection, hyperparameter tuning, or screening weight selection.
Any eventual promotion would require human review and a formal refreeze.
