# S3.3 Surrogate-Model Development and Evaluation — Material Pool

## Task-by-Task Verified Facts

### HV regression
- Type: regression
- Target: continuous HV (Vickers hardness), range 94.7–1183.0
- Data: `data/releases/performance_hv_regression.csv`, 530 records
- Features: FS5_shap_permutation_consensus_top50, **50 features**
- Final model: **ExtraTreesRegressor**, n_estimators=140, min_samples_leaf=1, bootstrap=False
- CV: 3-fold KFold, seeds [20260509, 20260510]
- Sealed metric: **R² = 0.8180**

### HV-high
- Type: binary classification
- Target: HV ≥ 586 (30% positive ratio, 159/530)
- Features: FS5_shap_permutation_consensus_top120, **120 features**
- Final model: **RandomForestClassifier**, n_estimators=120, class_weight='balanced'
- CV: 3-fold StratifiedKFold, seeds [20260509, 20260510]
- Sealed metric: **PR_AUC = 0.9495**

### YS-high
- Type: binary classification
- Target: YS ≥ 1170 MPa (30.2% positive ratio, 322/1067)
- Features: FS1_correlation_pruned_t0p95, **135 features**
- Final model: **RandomForestClassifier**, n_estimators=120, class_weight='balanced'
- Sealed metric: **PR_AUC = 0.8954**

### UTS-high
- Type: binary classification
- Target: UTS ≥ 1344 MPa (30.1% positive ratio, 162/538)
- Features: FS1_correlation_pruned_t0p95, **137 features**
- Final model: **RandomForestClassifier**, n_estimators=120, class_weight='balanced'
- Sealed metric: **PR_AUC = 0.8698**

### EL-good
- Type: binary classification
- Target: EL ≥ 27.5% (50.1% positive ratio, 309/617)
- Features: FS4_ga_multiobjective_pilot, **62 features**
- Final model: **RandomForestClassifier**, n_estimators=120, class_weight='balanced'
- Sealed metric: **PR_AUC = 0.8707**

### phase-risk
- Type: multilabel classification
- Target: 9 binary phase labels (FCC, BCC, SS, IM, B2, L12, Laves, Sigma, unknown_phase)
- Features: FS1_correlation_pruned_t0p975, **148 features**
- Final model: **MultiOutputClassifier(RandomForestClassifier)**, n_estimators=100, class_weight='balanced'
- Sealed metric: **macro_PR_AUC = 0.8585**

## Model Pipeline
All tasks: `SimpleImputer(strategy='median')` → Estimator
No StandardScaler for tree models. 3-fold CV. OOF predictions.

## Hyperparameter Provenance
All recovered from saved Pipeline objects via `get_params(deep=True)` — **HIGH confidence**.
Source: `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv`

## What S3.3 SHOULD Write
- Task definitions and target types
- Model families (ExtraTrees for regression, RF for classification)
- CV protocol (3-fold, deterministic seeds)
- Feature subset sources (FS1/FS4/FS5)
- No hyperparameter optimization (fixed model hyperparameters)

## What S3.3 MUST NOT Write
- HPO/Optuna as a method line
- "Best hyperparameters" or "tuned models"
- "Perturbation stability" or "importance-stability consensus"
- Performance metrics (those belong in S4.1)
- SHAP as a method (interpretation is S4.3)

## Recommended Table 2
**Caption:** "Frozen surrogate models: task definitions, feature subsets, model families, and fixed hyperparameters."
Columns: Task | Type | Records | Features | Model | Key Parameters
