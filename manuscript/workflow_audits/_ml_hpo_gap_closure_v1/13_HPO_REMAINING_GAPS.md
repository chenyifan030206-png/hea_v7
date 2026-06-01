# HPO remaining gaps

## tasks skipped
- phase_risk_internal: skip: multilabel/phase internal target not handled in this controlled HPO script; 

## missing feature matrices
- none for tuned performance tasks; skipped rows recorded in task plan.

## missing splits
- exact frozen OOF fold assignment was not reconstructed; HPO used deterministic derived CV.

## missing packages
- none required; Optuna available.

## unsupported models
- `phase_risk_internal` skipped because phase internal/multilabel target is not handled in this controlled HPO script.

## inconclusive comparisons
- All baseline-vs-HPO comparisons are `derived_not_same_protocol` unless a later exact frozen fold protocol is reconstructed.

## next actions
- If SI requires exact hyperparameter table for frozen final models, locate original training logs/model cards or inspect model objects in a separate read-only audit.
