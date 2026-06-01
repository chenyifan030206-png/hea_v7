# S3.3/S4.1 Benchmark Writing Guide

## S3.3 Methods — How to Describe the Model Space

**Recommended text:**
"A benchmark model pool was defined per task type. For regression tasks, Ridge, ElasticNet, RandomForestRegressor, ExtraTreesRegressor and HistGradientBoostingRegressor were evaluated. For binary classification tasks, L2-regularized LogisticRegression, RandomForestClassifier, ExtraTreesClassifier and HistGradientBoostingClassifier were compared. For multilabel phase assessment, One-vs-Rest ExtraTrees and One-vs-Rest RandomForest classifiers were evaluated. All models used fixed hyperparameters; a model-family sensitivity check comparing the selected model against ExtraTrees with increased estimators was performed as a supplementary diagnostic and is reported in SI. Model selection employed a multi-criteria score combining the primary OOF metric, cross-validation stability, and feature parsimony."

## S3.3 Table 2 Recommendation

Caption: "Frozen surrogate models: task definitions, benchmark model pool, selected models, and fixed hyperparameters."

| Task | Type | Records | Feature subset (features) | Model pool | Selected model | Key fixed parameters |
|---|---|---|---|---|---|---|
| HV regression | Regression | 530 | FS5 (50) | Ridge, ElasticNet, RF, ET, HGB | ExtraTreesRegressor | n=140, leaf=1 |
| HV-high | Binary | 530 | FS5 (120) | LogReg, RF, ET, HGB | RandomForestClassifier | n=120, balanced |
| YS-high | Binary | 1,067 | FS1 (135) | LogReg, RF, ET, HGB | RandomForestClassifier | n=120, balanced |
| UTS-high | Binary | 538 | FS1 (137) | LogReg, RF, ET, HGB | RandomForestClassifier | n=120, balanced |
| EL-good | Binary | 617 | FS4 (62) | LogReg, RF, ET, HGB | RandomForestClassifier | n=120, balanced |
| phase-risk | Multilabel | 4,957 | FS1 (148) | ovr_ET, ovr_RF | MultiOutput(RF) | n=100, balanced |

## S4.1 Fig. 3 Recommendation

Panel structure:
- (a) Bar chart: sealed OOF metrics for 6 tasks (R² for HV reg; PR_AUC for 4 binary; macro_PR_AUC for phase-risk)
- (b) Benchmark selection scores across candidate models (optional, can go to SI)
- (c) HV regression: OOF predicted vs observed scatter (needs OOF recomputation from saved Pipeline)
- (d) Classification PR curves for 4 binary tasks (needs OOF recomputation)
- (e) phase-risk label-wise PR_AUC summary

## What Goes Where

| Item | Main text | SI |
|---|---|---|
| Model pool description | S3.3 | — |
| Selection score formula | S3.3 | — |
| Table 2 (model definitions) | S3.3 | — |
| Sealed metrics (6 tasks) | S4.1 | — |
| Benchmark leaderboard | — | SI |
| Per-fold metrics | — | SI |
| Model-family sensitivity check | — | SI |
| Supplementary non-tree baseline (if run) | — | SI |

## Forbidden Wording
- "Best model" → "Selected frozen model"
- "Hyperparameter tuning" → "Model-family sensitivity check" or omit
- "Grid search" or "Randomized search" (not done)
- "Bayesian optimization" or "Optuna" (HPO is excluded per policy)
- "Tuned parameters" → "Fixed parameters" or "Specified parameters"

## OOF Prediction Status
Per-sample OOF predictions were NOT saved during training. To generate PR curves, predicted vs observed plots, or confusion matrices, OOF predictions must be recomputed from saved Pipeline objects. This is a read-only operation: load Pipeline, call `.predict()` / `.predict_proba()` on feature data. No fitting required.
