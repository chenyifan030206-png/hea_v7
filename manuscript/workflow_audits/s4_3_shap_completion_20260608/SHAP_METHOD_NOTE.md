# SHAP Method Note

All tasks use shap.TreeExplainer on frozen model config (baseline tuning_candidate=0).
Binary tasks: positive-class SHAP extracted.
Phase-risk: global aggregation = mean(|SHAP|) across all 9 MultiOutputClassifier estimators.
No background sampling. Deterministic given fixed model + fixed data.
