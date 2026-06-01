from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesClassifier, ExtraTreesRegressor, RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    balanced_accuracy_score,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    roc_auc_score,
)
from sklearn.model_selection import KFold, StratifiedKFold
from sklearn.pipeline import Pipeline


RANDOM_STATE = 20260513


def is_classification(task: str) -> bool:
    return task.endswith("_cls") or "phase" in task


def base_subset_id(subset_id: str) -> str:
    if subset_id.startswith("FS1_correlation_pruned"):
        return "FS1_correlation_pruned"
    if subset_id.startswith("FS4_ga_multiobjective"):
        return "FS4_ga_multiobjective"
    if subset_id.startswith("FS5_shap_permutation_consensus"):
        return "FS5_shap_permutation_consensus"
    return subset_id


def model_from_family(model_family: str, task: str, params: dict[str, Any]):
    model_family = str(model_family)
    # n_jobs=1 avoids Windows joblib thread/process backend permission issues
    # in this controlled derived audit environment.
    common = {"random_state": RANDOM_STATE, "n_jobs": 1}
    if "extra_trees" in model_family:
        cls = ExtraTreesClassifier if is_classification(task) else ExtraTreesRegressor
    elif "random_forest" in model_family or "ovr_random_forest" in model_family:
        cls = RandomForestClassifier if is_classification(task) else RandomForestRegressor
    else:
        raise ValueError(f"unsupported model family: {model_family}")
    return cls(**common, **params)


def suggest_tree_params(trial, model_family: str, task: str) -> dict[str, Any]:
    params: dict[str, Any] = {
        "n_estimators": trial.suggest_categorical("n_estimators", [100, 200, 300]),
        "max_depth": trial.suggest_categorical("max_depth", [None, 6, 10, 16]),
        "min_samples_split": trial.suggest_int("min_samples_split", 2, 10),
        "min_samples_leaf": trial.suggest_int("min_samples_leaf", 1, 5),
        "max_features": trial.suggest_categorical("max_features", ["sqrt", "log2", 0.5, 0.8, 1.0]),
    }
    if "random_forest" in model_family:
        params["bootstrap"] = trial.suggest_categorical("bootstrap", [True, False])
    if is_classification(task):
        params["class_weight"] = trial.suggest_categorical("class_weight", [None, "balanced"])
        params["criterion"] = trial.suggest_categorical("criterion", ["gini", "entropy", "log_loss"])
    else:
        params["criterion"] = trial.suggest_categorical("criterion", ["squared_error", "absolute_error"])
    return params


def make_cv(task: str, y: np.ndarray, n_splits: int = 5):
    if is_classification(task):
        counts = pd.Series(y).value_counts()
        min_count = int(counts.min()) if len(counts) else 0
        splits = max(2, min(n_splits, min_count)) if min_count >= 2 else 2
        return StratifiedKFold(n_splits=splits, shuffle=True, random_state=RANDOM_STATE), splits
    return KFold(n_splits=n_splits, shuffle=True, random_state=RANDOM_STATE), n_splits


def score_fold(task: str, y_true, pred, proba=None) -> dict[str, float]:
    if is_classification(task):
        out = {
            "accuracy": accuracy_score(y_true, pred),
            "balanced_accuracy": balanced_accuracy_score(y_true, pred),
            "F1": f1_score(y_true, pred, zero_division=0),
        }
        if proba is not None and len(np.unique(y_true)) == 2:
            try:
                out["ROC_AUC"] = roc_auc_score(y_true, proba)
            except Exception:
                pass
            try:
                out["PR_AUC"] = average_precision_score(y_true, proba)
            except Exception:
                pass
        return out
    return {
        "R2": r2_score(y_true, pred),
        "RMSE": math.sqrt(mean_squared_error(y_true, pred)),
        "MAE": mean_absolute_error(y_true, pred),
    }


def primary_metric_name(task: str) -> str:
    return "R2" if not is_classification(task) else "ROC_AUC"


def primary_from_scores(task: str, scores: dict[str, float]) -> float:
    name = primary_metric_name(task)
    if name in scores:
        return float(scores[name])
    if is_classification(task):
        return float(scores.get("balanced_accuracy", scores.get("F1", 0.0)))
    return float(scores.get("R2", -999.0))


def cv_evaluate(task: str, X: pd.DataFrame, y: np.ndarray, model_family: str, params: dict[str, Any]):
    cv, n_folds = make_cv(task, y)
    fold_scores: list[dict[str, float]] = []
    oof_pred = np.empty(len(y), dtype=float)
    oof_score = np.full(len(y), np.nan, dtype=float)
    for tr, te in cv.split(X, y):
        model = model_from_family(model_family, task, params)
        pipe = Pipeline([("imputer", SimpleImputer(strategy="median")), ("model", model)])
        pipe.fit(X.iloc[tr], y[tr])
        pred = pipe.predict(X.iloc[te])
        proba = None
        if is_classification(task) and hasattr(pipe.named_steps["model"], "predict_proba"):
            pp = pipe.predict_proba(X.iloc[te])
            if isinstance(pp, list):
                pp = pp[0]
            if getattr(pp, "ndim", 1) == 2 and pp.shape[1] >= 2:
                proba = pp[:, 1]
            else:
                proba = np.asarray(pp).ravel()
        oof_pred[te] = pred
        if proba is not None:
            oof_score[te] = proba
        fold_scores.append(score_fold(task, y[te], pred, proba))
    keys = sorted(set(k for fs in fold_scores for k in fs))
    mean_scores = {k: float(np.nanmean([fs.get(k, np.nan) for fs in fold_scores])) for k in keys}
    std_scores = {k: float(np.nanstd([fs.get(k, np.nan) for fs in fold_scores])) for k in keys}
    return mean_scores, std_scores, oof_pred, oof_score, n_folds
