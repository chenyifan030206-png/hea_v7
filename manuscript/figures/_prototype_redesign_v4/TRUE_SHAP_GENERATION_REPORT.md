# TRUE SHAP GENERATION REPORT

## Files used

- Model: `models\feature_optimized_mainline_v2_refreeze_completion\performance_hv_regression__v2_refreeze_candidate.joblib`
- Feature matrix: `data\features\performance_hv_regression\X_all_active.parquet`
- Active feature manifest: `data\features\performance_hv_regression\feature_activation_manifest.csv`
- OOF metadata source: `outputs\final_benchmark\oof_predictions\performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv`

## Matrix shapes

- Raw selected feature matrix: `(530, 50)`
- Imputed SHAP input matrix: `(530, 50)`
- SHAP matrix: `(530, 50)`

## No-retraining confirmation

The script loaded the frozen v2 refreeze candidate model and used its fitted pipeline. No `.fit()` method was called. Candidate ranking and screening artifacts were not read or used for SHAP generation.

## Top 15 features by mean absolute SHAP

- FCC_stabilizer_sum: mean_abs_shap=21.3633, group=X_feconicralti_mechanism
- BCC_B2_stabilizer_sum: mean_abs_shap=17.2221, group=X_feconicralti_mechanism
- shear_modulus_GPa_weighted_std: mean_abs_shap=14.4932, group=X_phys_basic
- VEC: mean_abs_shap=12.8534, group=X_phys_basic
- atomic_radius_weighted_mean: mean_abs_shap=12.6026, group=X_phys_basic
- atomic_radius_weighted_std: mean_abs_shap=11.3652, group=X_phys_basic
- atomic_size_mismatch_delta: mean_abs_shap=10.198, group=X_phys_basic
- metallic_radius_weighted_mean: mean_abs_shap=10.0112, group=X_phys_basic
- valence_electrons_weighted_mean: mean_abs_shap=8.89601, group=X_phys_basic
- metallic_radius_weighted_std: mean_abs_shap=8.09971, group=X_phys_basic
- proc_POWDER: mean_abs_shap=7.71109, group=X_processing_context
- melting_point_K_weighted_std: mean_abs_shap=7.19694, group=X_phys_basic
- Laves_risk_heuristic: mean_abs_shap=6.94793, group=X_feconicralti_mechanism
- Cr_times_Al: mean_abs_shap=6.89657, group=X_feconicralti_mechanism
- at_Cr: mean_abs_shap=6.51431, group=X_comp

## Caveats

SHAP values are descriptor/model-behavior evidence for the frozen HV regression model. They should not be described as direct proof of physical mechanism. The feature-value matrix contains the pre-imputation selected active feature values; the SHAP computation itself used the frozen pipeline imputed values.
