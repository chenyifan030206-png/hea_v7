# 04_FORBIDDEN_METHODS_3_2_CLAIMS.md — What Methods 3.2 Must Not Say

## Performance claims (belong in Results 4.2)

- Do not report R², PR-AUC, RMSE, or any performance metric values.
- Do not claim "the model achieves state-of-the-art performance."
- Do not compare model performance against literature baselines.
- Do not report OOF error quantiles or benchmark tables.
- Do not report feature optimization before/after comparison.

## Overclaiming model capability

- Do not claim the models "predict coating performance."
- Do not claim the models "guarantee experimental success."
- Do not claim the models "discovered the alloy."
- Do not call models "highly accurate" or "precise" without quantitative evidence in Results.

## HPO and tuning

- Do not mention Optuna, HPO, or hyperparameter optimization.
- Do not claim models were "tuned" or "optimized."
- Do not cite HPO best-params or HPO trial logs.
- Safe wording: "Model hyperparameters were specified during model construction and held fixed." (This is accurate — the frozen models used fixed hyperparameters set in the training script.)

## Old-route terms

- Do not use CAND, REP-CAND, final innovation seal, benefit-forward comparator, or candidate-space wording.
- Use "validation-composition prioritization" and "frozen surrogate outputs."

## Mechanism claims

- Do not interpret descriptor importance as physical mechanism proof.
- Do not claim SHAP or permutation importance "proves" any strengthening mechanism.
- Descriptor interpretation belongs in Results 4.3 with appropriate claim boundaries.

## Phase claims

- Do not claim phase-risk predicts phase fractions.
- Do not claim phase-risk output is a quantitative phase constitution prediction.
- phase-risk is a phase-compatibility risk signal only.

## VC and ranking claims

- Do not introduce VC compositions or ranking results.
- VC selection belongs in Methods 3.3 and Results 4.4.

## Experimental claims

- Do not claim models were validated by experiments.
- Do not claim laser-cladding results confirm model predictions.
- Experimental validation belongs in Results 4.5-4.7.

## Comparison claims

- Do not compare current models against old-route models.
- Do not claim improvement over previous screening attempts.
- The manuscript has one unique mainline.

## Full-text verification disclaimer

Hyperparameters were recovered from saved model objects at HIGH confidence. However, this is provenance documentation, not an independent reproduction. If full reproducibility is required for SI, a separate rerun under controlled conditions would be needed.
