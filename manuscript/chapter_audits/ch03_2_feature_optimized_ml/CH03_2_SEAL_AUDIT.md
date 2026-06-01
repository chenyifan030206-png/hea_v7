# Methods 3.2 Seal Audit

## Section Function

Methods 3.2 should explain how the task-role datasets from Methods 3.1 are converted into feature-optimized task models. It should cover descriptor-group representation, task-specific feature optimization, model implementation, leakage-controlled evaluation protocol, and output artifacts at the method level.

## Seal Status

**YELLOW**

## One-Sentence Judgment

Methods 3.2 is logically necessary and mostly evidence-supported, but it should not be prose-sealed until the final SI plan for selected features, model families, and hyperparameters is confirmed.

## Logic Validity

- Necessary after 3.1: yes.
- 3.1 defines released task datasets and roles; 3.2 must explain descriptor representation and feature-optimized task modeling.
- Final model composition is traceable from `02_final_model_composition.csv`.
- Descriptor group structure is traceable from feature manifest summaries.
- OOF prediction artifacts exist as later Fig. 5 inputs.
- SHAP summary and derived HV SHAP artifacts exist as later Fig. 6 inputs, with no-retraining metadata.

## Weak Or Unreasonable Points

- Detailed selected-feature lists and hyperparameter tables are not yet organized into a final SI plan.
- The `PHYSICS_SANITY_AUDIT.md` requested under `reports/derived_shap_for_manuscript_v1/` is missing.
- `08_CLAIM_BOUNDARY_AND_FORBIDDEN_WORDING.md` and `source_snapshots/references.bib` are missing.
- `03_performance_synthesis.csv` contains performance values, but Methods 3.2 must only cite it as an output/assessment artifact pointer.
- SHAP outputs can be described as generated artifacts, but interpretation belongs to Results 4.3.

## Overlap With 3.1 / 3.3 / 4.2 / 4.3

- Overlap with 3.1: avoid re-explaining data releases, labels, row counts, and thresholds.
- Overlap with 3.3: avoid candidate-space construction, screening weights, final scores, and CAND ranking.
- Overlap with Results 4.2: avoid model performance metrics, comparisons, and performance claims.
- Overlap with Results 4.3: avoid SHAP physical interpretation, dependence plots, descriptor mechanism claims, and applicability conclusions.

## Missing Evidence

- final SI table for selected features per task.
- final SI table for model families / hyperparameters / evaluation setup.
- formal claim-boundary file if it exists outside checked paths.
- `reports/derived_shap_for_manuscript_v1/PHYSICS_SANITY_AUDIT.md`.
- explicit final decision on whether Fig. 3 is main text or SI.

## Final Recommendation

Proceed with Methods 3.2 skeleton planning only. Main text should describe descriptor groups, task-specific feature optimization, model implementation roles, leakage-controlled evaluation, and generated artifacts. Detailed performance, SHAP interpretation, and candidate discovery must be deferred to Results 4.2-4.4.
