# TRUE SHAP FEASIBILITY AUDIT

## Feasibility result

Passed. The HV regression true SHAP artifacts can be computed without retraining.

## Exact frozen model

- `models\feature_optimized_mainline_v2_refreeze_completion\performance_hv_regression__v2_refreeze_candidate.joblib`
- Task: `performance_hv_regression`
- Subset: `FS5_shap_permutation_consensus_top50`
- Model: `extra_trees`
- Model class used by explainer: `ExtraTreesRegressor`

## Exact feature matrix

- `data\features\performance_hv_regression\X_all_active.parquet`
- Matrix shape before feature subset: `(530, 181)`
- Selected feature count: `50`
- Sample count: `530`

## Feature-order verification

The model bundle stores the selected feature list. Each selected feature was present in `X_all_active.parquet`, and the SHAP input matrix was constructed as `X_all_active[model_bundle['features']]`, preserving exact order. All selected features were also found as active features in `feature_activation_manifest.csv`.

## Sample IDs and labels

`release_row_id` is available in the feature matrix. OOF labels and OOF predictions were joined from `outputs\final_benchmark\oof_predictions\performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv` where available for sample metadata.

## Direct SHAP computation

The frozen pipeline contains a median imputer followed by an ExtraTreesRegressor. SHAP was computed on the imputed matrix using `shap.TreeExplainer` on the fitted tree model. No retraining, candidate ranking, or rescreening was performed.

## Derived outputs

- `reports/derived_shap_for_manuscript_v1/hv_regression_shap_values.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_feature_values.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_imputed_feature_values.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_shap_summary.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_sample_metadata.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_shap_metadata.json`
