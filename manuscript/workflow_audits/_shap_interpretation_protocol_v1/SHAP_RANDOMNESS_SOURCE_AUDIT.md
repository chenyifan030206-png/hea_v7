# Part 1: SHAP Randomness Source Audit

## Q1. Does SHAP computation use frozen saved Pipeline?
**YES.** All models loaded from `models/feature_optimized_mainline_v2_refreeze_completion/*__v2_refreeze_candidate.joblib`. Each contains a dict with `pipeline` key holding the fitted scikit-learn Pipeline.

## Q2. Did any fit/refit/retrain occur?
**NO.** Only `joblib.load()`, `pipe.named_steps["impute"].transform()`, and `shap.TreeExplainer(model_step).shap_values()` were called. No `.fit()`, no `.partial_fit()`, no model modification.

## Q3. Sources of SHAP randomness

| Source | Present in Stage 1? | Deterministic if fixed? |
|---|---|---|
| Model training seed | **NOT APPLICABLE** — model is frozen | N/A |
| Background sample seed | **NOT USED** — TreeExplainer uses training data as background by default | TreeExplainer with tree models uses internal tree structure; no background sampling |
| Explanation sample seed | **YES** — `X.sample(n=2000, random_state=20260511)` | Deterministic for fixed seed |
| Approximate SHAP | **NO** — TreeExplainer computes exact SHAP for tree models | N/A |
| Data subsampling | **YES** — 2000 samples drawn from full dataset | Deterministic for fixed seed |

## Q4. Background samples used
**0 (zero).** `shap.TreeExplainer(model)` for tree-based models does NOT require a background dataset. TreeExplainer uses the model's internal tree structure to compute exact SHAP values. This is documented in the SHAP library: "Tree SHAP is an algorithm to compute exact SHAP values for trees and ensembles of trees."

## Q5. Explanation samples used
**2,000 samples** (or fewer if dataset is smaller). Drawn via `X.sample(n=2000, random_state=20260511)`.

## Q6. Explainer type
`shap.TreeExplainer` — exact Tree SHAP for scikit-learn tree ensembles (RandomForestClassifier, ExtraTreesRegressor).

## Q7. Is SHAP deterministic when model + data are fixed?
**YES.** With a frozen tree model + fixed explanation sample + exact Tree SHAP, the SHAP values are deterministic. The seed stability audit confirmed this: Top10/Top20 overlap = 1.00 across all 10 seeds tested (0, 1, 2, 3, 4, 8, 16, 32, 42, 2026).

**Conclusion: SHAP randomness in Stage 1 comes ONLY from the explanation sample selection, not from the model or the SHAP algorithm. The observed ranking differences across seeds are due to different subsets of the full dataset being explained — not due to model instability.**
