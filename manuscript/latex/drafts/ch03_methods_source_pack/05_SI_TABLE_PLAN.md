# 05_SI_TABLE_PLAN.md — SI Hyperparameter Table Plan

## Proposed SI table

**Title:** Hyperparameters of feature-optimized surrogate models

**Placement:** Supplementary Information, referenced from Methods 3.2

## Columns

| Column | Description | Example |
|---|---|---|
| Evidence line | Strengthening benefit / Strength threshold / Ductility safety / Phase compatibility | Strengthening benefit |
| Task | Internal task identifier | performance_hv_regression |
| Task type | regression / binary / multilabel | regression |
| Model family | scikit-learn estimator family | ExtraTreesRegressor |
| Feature subset | Selected feature subset ID | FS5_shap_permutation_consensus_top50 |
| Feature count | Number of selected features | 50 |
| n_estimators | Number of trees | 140 |
| class_weight | Class weighting (classification only) | balanced |
| min_samples_leaf | Minimum samples per leaf | 1 |
| Imputer strategy | Missing-value imputation | median |
| Scaler | Feature scaling (none for tree-based) | none |
| CV splits | Cross-validation folds | 3 |
| Sealed metric | Frozen mainline performance (reference only) | R² = 0.818 |
| Hyperparameter source | Provenance path | models/...hv_regression...joblib |
| Recovery method | How parameters were obtained | get_params(deep=True) from saved Pipeline |
| Confidence | HIGH / MEDIUM / LOW | HIGH |

## Rows (6 tasks)

1. **Strengthening benefit — HV regression:** ExtraTreesRegressor, n_estimators=140, FS5, 50 features
2. **Strengthening benefit — HV-high:** RandomForestClassifier, n_estimators=120, class_weight=balanced, FS5, 120 features
3. **Strength threshold — YS-high:** RandomForestClassifier, n_estimators=120, class_weight=balanced, FS1, 135 features
4. **Strength threshold — UTS-high:** RandomForestClassifier, n_estimators=120, class_weight=balanced, FS1, 137 features
5. **Ductility safety — EL-good:** RandomForestClassifier, n_estimators=120, class_weight=balanced, FS4, 62 features
6. **Phase compatibility — phase-risk:** MultiOutputClassifier(RandomForestClassifier), n_estimators=100, class_weight=balanced, FS1, 148 features

## Optional additional rows

If the reviewer or journal requests full pipeline details:
- Imputer: `SimpleImputer(strategy='median')` for all tasks
- Scaler: None for all tasks (tree-based models)
- Random state: 20260509 for all tasks
- Bootstrap: True (classification), False (regression)
- Criterion: gini (classification), squared_error (regression)

## Source

All hyperparameter values from `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv` (HIGH confidence, get_params extraction from saved Pipeline objects).
