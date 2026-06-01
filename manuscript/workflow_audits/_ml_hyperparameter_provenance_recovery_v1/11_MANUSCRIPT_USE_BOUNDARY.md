# 11_MANUSCRIPT_USE_BOUNDARY.md — Hyperparameter Provenance: Allowed and Forbidden Manuscript Use

## Status

Frozen-model hyperparameter provenance was recovered at **HIGH confidence** for all 6 manuscript-facing tasks from saved scikit-learn Pipeline objects using `get_params(deep=True)`. No fitting, prediction, training, HPO, or candidate screening was performed.

## Allowed manuscript use

1. **Methods transparency (Section 3.2):** May state model families and key hyperparameters (e.g., "RandomForestClassifier with n_estimators=120, class_weight=balanced") as implementation detail.

2. **SI hyperparameter table:** May include a hyperparameter table in Supplementary Information, citing `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv` as the provenance source.

3. **Reviewer response:** May provide recovered hyperparameters in response to reproducibility questions from reviewers.

4. **Audit trail:** May cite the recovery audit (`manuscript/workflow_audits/_ml_hyperparameter_provenance_recovery_v1/`) as documentation of model provenance.

## Forbidden manuscript use

1. **Do not claim HPO improvement.** These are frozen-mainline hyperparameters recovered from saved models, not HPO/Optuna optimization results. HPO remains excluded per Section 1B of the handoff log.

2. **Do not compare old route vs. new route.** These parameters belong to the single unique VC mainline only. No old-route comparison.

3. **Do not alter model performance claims.** The sealed_metric values in `02_final_model_composition.csv` are the authoritative performance numbers. Recovered hyperparameters do not change or upgrade any performance claim.

4. **Do not alter VC rankings or candidate selection.** Hyperparameter recovery is documentation only. It does not affect validation-composition prioritization.

5. **Do not imply retraining or model refitting.** These parameters were extracted from saved objects read-only. No new training occurred. Do not write "models were retrained with these parameters."

6. **Do not use recovered hyperparameters to claim the frozen mainline is "optimized" or "tuned."** The recovery documents what was already in the frozen artifacts. It does not demonstrate an optimization process.

7. **Do not cite HPO/derived-audit hyperparameters as mainline.** The HPO best-params table (`08_HPO_BEST_PARAMS_BY_TASK.csv`) remains DERIVED_AUDIT only.

## If a reviewer asks whether models were tuned

Safe response: "Model hyperparameters were specified during the feature-optimized mainline construction and are documented in the SI hyperparameter table. The frozen models used fixed hyperparameters throughout; no post-hoc optimization or HPO was applied to the manuscript-facing results. A derived HPO audit was performed under a different CV protocol as an internal robustness check and is not part of the manuscript mainline."

## Source path

`reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv`
