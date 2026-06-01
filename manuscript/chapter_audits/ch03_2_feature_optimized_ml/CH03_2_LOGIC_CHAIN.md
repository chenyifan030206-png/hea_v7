# Methods 3.2 Logic Chain

- Descriptor need -> Task-role datasets require physically meaningful feature representation before modeling.
- Limitation -> Raw task labels alone do not define model inputs or interpretable signal families.
- hea_v7 feature/model response -> Use descriptor groups spanning composition, FeCoNiCrAlTi mechanism-inspired descriptors, physical/basic descriptors, thermodynamic heuristics, and processing/context descriptors.
- Evidence needed -> `reports/feature_manifest_summary.csv`, `reports/feature_activation_summary.md`, feature activation manifests.
- Allowed claim -> Descriptor-group representation supports task-specific ML implementation.
- Forbidden claim -> Descriptor groups prove material mechanisms.

- Descriptor need -> Different tasks may need different feature subsets.
- Limitation -> One universal feature subset may underfit task-specific evidence roles.
- hea_v7 feature/model response -> Use task-specific feature optimization and selected subsets recorded in final model composition.
- Evidence needed -> `02_final_model_composition.csv`, `reports/feature_optimized_mainline_v2/05_selected_feature_subsets.csv`.
- Allowed claim -> Feature optimization supports parsimony and task-specific modeling.
- Forbidden claim -> Feature selection proves universal mechanisms.

- Descriptor need -> Modeling must remain traceable and leakage-controlled.
- Limitation -> Candidate ranking or downstream discovery cannot be used to tune features/models.
- hea_v7 feature/model response -> Use frozen releases and isolated feature-optimized branch; candidate ranking not used for feature/model tuning.
- Evidence needed -> final seal report, manuscript-safe wording, final model composition.
- Allowed claim -> Implementation is branch-isolated and claim-bounded.
- Forbidden claim -> Candidate discovery guided feature selection.

- Descriptor need -> Model outputs need assessment artifacts.
- Limitation -> Methods should not report performance values or claim superiority.
- hea_v7 feature/model response -> OOF predictions, benchmark summaries, and performance synthesis are generated as assessment inputs.
- Evidence needed -> OOF prediction files and `03_performance_synthesis.csv`.
- Allowed claim -> Assessment artifacts are available for later evaluation.
- Forbidden claim -> Model performance proves coating validation.

- Descriptor need -> Descriptor/SHAP outputs can help later interpretation.
- Limitation -> Interpretation can be overread as physics proof.
- hea_v7 feature/model response -> Generate SHAP/group-importance artifacts as model-behavior outputs.
- Evidence needed -> `reports/shap_group_importance.csv`, `reports/shap_global_importance.csv`, derived HV SHAP metadata/summary.
- Allowed claim -> Descriptor-level model-behavior output was generated.
- Forbidden claim -> SHAP proves mechanism.

- Descriptor need -> Methods 3.2 must hand off to candidate construction.
- Limitation -> Candidate-space scoring belongs to 3.3.
- hea_v7 feature/model response -> End with a transition from task models to candidate-space construction.
- Evidence needed -> planning file and final model composition.
- Allowed claim -> Task models provide inputs to candidate prioritization protocol.
- Forbidden claim -> CAND ranking or discovery result in Methods 3.2.
