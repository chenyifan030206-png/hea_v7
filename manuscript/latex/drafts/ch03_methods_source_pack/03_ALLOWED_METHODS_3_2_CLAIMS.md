# 03_ALLOWED_METHODS_3_2_CLAIMS.md — What Methods 3.2 Can Say

## Section scope (from framework plan)

Section 3.2 describes the modelling protocol and frozen surrogate outputs. It does NOT report performance advantages. Performance, benchmark, OOF results, and descriptor interpretation belong in Results.

## Allowed claims by category

### Descriptor hierarchy
- "A hierarchical descriptor representation was constructed, including composition descriptors, physical descriptors, thermodynamic heuristics, mechanism-inspired descriptors, and processing/context descriptors."
- "Feature optimization was performed in a task-specific manner because different property tasks exhibit different descriptor sensitivities."

### Model pool and selection
- "A model pool was evaluated for each task, including regularized linear models, random forest, extra trees, and histogram gradient boosting."
- "Model selection followed a multi-criteria protocol considering primary metric performance, split/seed stability, and feature parsimony."
- Source: `scripts/feature_optimized_mainline_v2/run_fullsearch.py` model_space() function.

### Task-specific model families (may state in Methods)

| Task | Model family | Key hyperparameters |
|---|---|---|
| HV regression | ExtraTreesRegressor | n_estimators=140, min_samples_leaf=1 |
| HV-high classification | RandomForestClassifier | n_estimators=120, class_weight=balanced |
| YS-high classification | RandomForestClassifier | n_estimators=120, class_weight=balanced |
| UTS-high classification | RandomForestClassifier | n_estimators=120, class_weight=balanced |
| EL-good classification | RandomForestClassifier | n_estimators=120, class_weight=balanced |
| Phase-risk classification | MultiOutputClassifier(RandomForestClassifier) | n_estimators=100, class_weight=balanced |

Source: `models/feature_optimized_mainline_v2_refreeze_completion/` (HIGH confidence, get_params extraction).

### Cross-validation protocol
- "All models were evaluated using 3-fold cross-validation with stratified splits for classification tasks."
- "Out-of-fold predictions were used to generate screening signals for candidate prioritization."
- Source: `scripts/feature_optimized_mainline_v2/run_fullsearch.py` (CV_SPLITS=3, SEEDS).

### Pipeline construction
- "Each task pipeline consisted of median imputation followed by the estimator. Tree-based models did not use feature scaling."
- Source: `make_pipeline()` in run_fullsearch.py; confirmed by get_params() on saved Pipelines.

### Applicability domain
- "Prediction-boundary indicators, including out-of-distribution distance metrics and calibration proxies, were computed to mark extrapolation-aware candidates."
- "These indicators are prediction-boundary markers, not full Bayesian uncertainty quantification."

### Frozen outputs
- "The feature-optimized surrogate models produced frozen screening outputs for each evidence line, which were then passed to the validation-composition prioritization protocol (Section 3.3)."

## What Methods 3.2 should do

1. Describe the modelling protocol — how models were built, evaluated, and frozen
2. State model families and key hyperparameters as implementation detail
3. Explain task-specific feature optimization
4. Define the role of applicability-domain indicators
5. Transition to Section 3.3 (validation-composition prioritization)
