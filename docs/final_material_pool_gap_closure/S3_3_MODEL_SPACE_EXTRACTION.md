# S3.3 Model Space Extraction — Verified

## Source: `run_fullsearch.py` model_space() lines 264–287

### Regression model pool (HV regression)
| Model | Family | Key parameters |
|---|---|---|
| ridge | Linear | alpha=1.0, uses StandardScaler |
| elasticnet | Linear | alpha=0.01, l1_ratio=0.2, max_iter=5000, uses StandardScaler |
| random_forest | Tree ensemble | n_estimators=120, min_samples_leaf=2 |
| extra_trees | Tree ensemble | n_estimators=140, min_samples_leaf=1 |
| hist_gradient_boosting | Gradient boosting | max_iter=120 |

**5 models — NOT tree-only: 2 linear + 3 ensemble.**

### Binary classification model pool (HV-high, YS-high, UTS-high, EL-good)
| Model | Family | Key parameters |
|---|---|---|
| logistic_l2 | Linear | max_iter=3000, class_weight='balanced', solver='liblinear', uses StandardScaler |
| random_forest | Tree ensemble | n_estimators=120, class_weight='balanced' |
| extra_trees | Tree ensemble | n_estimators=140, class_weight='balanced' |
| hist_gradient_boosting | Gradient boosting | max_iter=120 |

**4 models — NOT tree-only: 1 linear + 3 ensemble.**

### Multilabel model pool (phase-risk)
| Model | Family | Key parameters |
|---|---|---|
| ovr_extra_trees | MultiOutput(Tree) | ExtraTreesClassifier, n_estimators=100, class_weight='balanced' |
| ovr_random_forest | MultiOutput(Tree) | RandomForestClassifier, n_estimators=100, class_weight='balanced' |

**2 models — tree-only for multilabel.**

## Selection Results

All 6 tasks converged to tree-based models:
- HV regression: ExtraTreesRegressor (selected over Ridge, ElasticNet, RF, HGB)
- HV-high/YS-high/UTS-high/EL-good: RandomForestClassifier (selected over LogisticRegression, ExtraTrees, HGB)
- phase-risk: MultiOutputClassifier(RF) (selected over MultiOutputClassifier(ET))

## Selection Score Formula — VERIFIED
```
S = primary_metric_mean - 0.15 × stability_penalty + 0.02 × parsimony_bonus
```
Confirmed at line 672 of `run_fullsearch.py`.

## Per-sample OOF Predictions
**NOT SAVED.** Only aggregate metrics were persisted. Per-sample predicted values/probabilities would require recomputing OOF from saved Pipeline objects, which can be done read-only (no fitting).
