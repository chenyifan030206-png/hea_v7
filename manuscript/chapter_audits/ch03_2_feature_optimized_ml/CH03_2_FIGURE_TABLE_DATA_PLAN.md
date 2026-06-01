# Methods 3.2 Figure / Table / Data Plan

## Fig. 3 Need

- Fig. 3 is useful for descriptor hierarchy plus feature optimization workflow.
- Main-text role: show descriptor groups and task-specific feature/model routing.
- SI role: full feature lists, selected feature manifests, model families, hyperparameters, and feature subset search details.
- Boundary: Fig. 3 must not imply feature selection proves mechanisms or candidate ranking guided feature selection.

## Model Implementation Table

- A compact model implementation table can appear in main text if it lists task, selected feature subset family, model family, and method-level role.
- Full selected features, hyperparameters, model zoo, and all feature subset comparisons should go to SI.

## Supporting Artifacts

- `02_final_model_composition.csv`: final task model and feature subset mapping.
- `reports/feature_manifest_summary.csv`: descriptor group structure.
- `reports/feature_activation_summary.md`: active feature matrices.
- `reports/feature_optimized_mainline_v2/05_selected_feature_subsets.csv`: selected subset summary.
- OOF prediction artifacts: later Fig. 5 input.
- `03_performance_synthesis.csv`: Results 4.2 pointer, not Methods result.
- SHAP group/global and derived HV SHAP artifacts: later Fig. 6 input.

## Should Not Appear Here

- detailed model metrics.
- Fig. 5 performance plot.
- true SHAP beeswarm/dependence interpretation.
- CAND ranking or Fig. 7.
- candidate scores or shortlist interpretation.
- experimental validation figures.
- mechanism proof.
