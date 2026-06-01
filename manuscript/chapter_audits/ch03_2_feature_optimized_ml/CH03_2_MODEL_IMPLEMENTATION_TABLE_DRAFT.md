# Methods 3.2 Model Implementation Table Draft

Draft only. Not prose. Not final LaTeX.

| Task | Feature/descriptor input | Model/evaluation artifact | Method-level role | Main-text use | SI details | Cannot support |
|---|---|---|---|---|---|---|
| HV regression | FS5_shap_permutation_consensus_top50; descriptor groups from active feature matrix | extra_trees; OOF prediction artifact; performance synthesis pointer | Continuous hardness-potential model | Mention model family and feature subset role | selected features, hyperparameters, OOF artifact path | Coating hardness validation or mechanism proof |
| HV-high | FS5_shap_permutation_consensus_top120; active feature matrix | random_forest; OOF prediction artifact; performance synthesis pointer | High-hardness screening classifier | Mention as hardness-oriented classification model | selected features, hyperparameters, threshold details in SI/3.1 | Guaranteed high hardness after cladding |
| YS-high | FS1_correlation_pruned_t0p95; active feature matrix | random_forest; OOF prediction artifact; performance synthesis pointer | Yield-strength-oriented screening model | Mention as strength signal implementation | selected features, hyperparameters, OOF artifact path | Measured coating yield strength |
| UTS-high | FS1_correlation_pruned_t0p95; active feature matrix | random_forest; OOF prediction artifact; performance synthesis pointer | Tensile-strength-oriented screening model | Mention as complementary strength model | selected features, hyperparameters, OOF artifact path | Measured coating tensile strength |
| EL-good | FS4_ga_multiobjective_pilot; active feature matrix | random_forest; OOF prediction artifact; performance synthesis pointer | Ductility-safety screening model | Mention as conservative ductility-safety implementation | selected features, hyperparameters, threshold details in SI/3.1 | Confirmed ductility or toughness |
| phase-risk / phase-support | FS1_correlation_pruned_t0p975; active feature matrix | ovr_random_forest; OOF prediction artifact; performance synthesis pointer | Phase-compatibility support model | Mention as phase-support implementation only | label mapping, unknown handling, selected features | Phase fraction prediction, XRD/TEM proof, or mechanism proof |
