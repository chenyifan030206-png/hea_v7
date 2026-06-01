# HPO search space by model

## RandomForest / ExtraTrees
- n_estimators: [100, 200, 300]
- max_depth: [None, 6, 10, 16]
- min_samples_split: integer 2-10
- min_samples_leaf: integer 1-5
- max_features: [sqrt, log2, 0.5, 0.8, 1.0]
- bootstrap: [True, False] for RandomForest
- criterion: regression [squared_error, absolute_error]; classification [gini, entropy, log_loss]
- class_weight: [None, balanced] for classification

## XGBoost
- Not run in this audit because no final selected model family in `02_final_model_composition.csv` uses xgboost.

## Budget
- Optuna trials per task: 12 (`runtime-controlled derived audit`).
- CV: deterministic derived 5-fold KFold or StratifiedKFold, random_state=20260513.
