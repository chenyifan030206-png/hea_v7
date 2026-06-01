from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import (
    ExtraTreesClassifier,
    ExtraTreesRegressor,
    GradientBoostingClassifier,
    GradientBoostingRegressor,
    HistGradientBoostingClassifier,
    HistGradientBoostingRegressor,
    RandomForestClassifier,
    RandomForestRegressor,
)
from sklearn.impute import SimpleImputer
from sklearn.linear_model import ElasticNet, LogisticRegression, Ridge
from sklearn.multiclass import OneVsRestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC, SVR


LINEAR_OR_SVM = {
    "ridge",
    "elasticnet_predictor",
    "logistic_regression",
    "elasticnet_logistic",
    "svr_rbf",
    "svc_rbf",
    "one_vs_rest_logistic_regression",
}
DUMMY_MODELS = {"dummy_regressor_mean", "dummy_classifier_prior"}


@dataclass(frozen=True)
class PipelineSpec:
    name: str
    task_type: str
    pipeline: Pipeline
    tuned: bool
    params: dict[str, Any]


def make_pipeline(model_name: str, task_type: str, params: dict[str, Any] | None = None, random_state: int = 1000) -> PipelineSpec:
    params = params or {}
    steps: list[tuple[str, Any]] = [("imputer", SimpleImputer(strategy="median"))]
    if model_name in LINEAR_OR_SVM:
        steps.append(("scaler", StandardScaler()))
    steps.append(("model", make_estimator(model_name, task_type, params, random_state)))
    return PipelineSpec(
        name=model_name,
        task_type=task_type,
        pipeline=Pipeline(steps),
        tuned=model_name not in DUMMY_MODELS,
        params=params,
    )


def make_estimator(model_name: str, task_type: str, params: dict[str, Any], random_state: int):
    if model_name == "dummy_regressor_mean":
        return DummyRegressor(strategy="mean")
    if model_name == "dummy_classifier_prior":
        return DummyClassifier(strategy="prior")
    if model_name == "ridge":
        return Ridge(alpha=float(params.get("alpha", 1.0)), random_state=random_state)
    if model_name == "elasticnet_predictor":
        return ElasticNet(
            alpha=float(params.get("alpha", 0.01)),
            l1_ratio=float(params.get("l1_ratio", 0.5)),
            random_state=random_state,
            max_iter=2000,
        )
    if model_name in {"logistic_regression", "elasticnet_logistic"}:
        penalty = "elasticnet" if model_name == "elasticnet_logistic" else "l2"
        solver = "saga" if penalty == "elasticnet" else "lbfgs"
        kwargs = {"l1_ratio": float(params.get("l1_ratio", 0.5))} if penalty == "elasticnet" else {}
        return LogisticRegression(
            C=float(params.get("C", 1.0)),
            penalty=penalty,
            solver=solver,
            max_iter=1000,
            random_state=random_state,
            **kwargs,
        )
    if model_name == "random_forest_regressor":
        return RandomForestRegressor(n_estimators=int(params.get("n_estimators", 80)), max_depth=params.get("max_depth"), min_samples_leaf=int(params.get("min_samples_leaf", 2)), random_state=random_state, n_jobs=1)
    if model_name == "random_forest_classifier":
        return RandomForestClassifier(n_estimators=int(params.get("n_estimators", 80)), max_depth=params.get("max_depth"), min_samples_leaf=int(params.get("min_samples_leaf", 2)), random_state=random_state, n_jobs=1, class_weight="balanced_subsample")
    if model_name == "extra_trees_regressor":
        return ExtraTreesRegressor(n_estimators=int(params.get("n_estimators", 80)), max_depth=params.get("max_depth"), min_samples_leaf=int(params.get("min_samples_leaf", 2)), random_state=random_state, n_jobs=1)
    if model_name == "extra_trees_classifier":
        return ExtraTreesClassifier(n_estimators=int(params.get("n_estimators", 80)), max_depth=params.get("max_depth"), min_samples_leaf=int(params.get("min_samples_leaf", 2)), random_state=random_state, n_jobs=1, class_weight="balanced")
    if model_name == "hist_gradient_boosting_regressor":
        return HistGradientBoostingRegressor(learning_rate=float(params.get("learning_rate", 0.05)), max_leaf_nodes=int(params.get("max_leaf_nodes", 15)), l2_regularization=float(params.get("l2_regularization", 0.0)), random_state=random_state, max_iter=80)
    if model_name == "hist_gradient_boosting_classifier":
        return HistGradientBoostingClassifier(learning_rate=float(params.get("learning_rate", 0.05)), max_leaf_nodes=int(params.get("max_leaf_nodes", 15)), l2_regularization=float(params.get("l2_regularization", 0.0)), random_state=random_state, max_iter=80)
    if model_name == "gradient_boosting_regressor":
        return GradientBoostingRegressor(n_estimators=int(params.get("n_estimators", 80)), learning_rate=float(params.get("learning_rate", 0.05)), max_depth=int(params.get("max_depth", 2)), random_state=random_state)
    if model_name == "gradient_boosting_classifier":
        return GradientBoostingClassifier(n_estimators=int(params.get("n_estimators", 80)), learning_rate=float(params.get("learning_rate", 0.05)), max_depth=int(params.get("max_depth", 2)), random_state=random_state)
    if model_name == "lightgbm_regressor":
        from lightgbm import LGBMRegressor

        return LGBMRegressor(n_estimators=int(params.get("n_estimators", 80)), learning_rate=float(params.get("learning_rate", 0.05)), num_leaves=int(params.get("num_leaves", 15)), random_state=random_state, n_jobs=1, verbose=-1)
    if model_name == "lightgbm_classifier":
        from lightgbm import LGBMClassifier

        return LGBMClassifier(n_estimators=int(params.get("n_estimators", 80)), learning_rate=float(params.get("learning_rate", 0.05)), num_leaves=int(params.get("num_leaves", 15)), random_state=random_state, n_jobs=1, verbose=-1)
    if model_name == "xgboost_regressor":
        from xgboost import XGBRegressor

        return XGBRegressor(n_estimators=int(params.get("n_estimators", 80)), learning_rate=float(params.get("learning_rate", 0.05)), max_depth=int(params.get("max_depth", 2)), subsample=float(params.get("subsample", 1.0)), random_state=random_state, n_jobs=1, verbosity=0)
    if model_name == "xgboost_classifier":
        from xgboost import XGBClassifier

        return XGBClassifier(n_estimators=int(params.get("n_estimators", 80)), learning_rate=float(params.get("learning_rate", 0.05)), max_depth=int(params.get("max_depth", 2)), subsample=float(params.get("subsample", 1.0)), random_state=random_state, n_jobs=1, eval_metric="logloss", verbosity=0)
    if model_name == "catboost_regressor":
        from catboost import CatBoostRegressor

        return CatBoostRegressor(iterations=int(params.get("iterations", 80)), learning_rate=float(params.get("learning_rate", 0.05)), depth=int(params.get("depth", 4)), random_seed=random_state, verbose=False, allow_writing_files=False)
    if model_name == "catboost_classifier":
        from catboost import CatBoostClassifier

        return CatBoostClassifier(iterations=int(params.get("iterations", 80)), learning_rate=float(params.get("learning_rate", 0.05)), depth=int(params.get("depth", 4)), random_seed=random_state, verbose=False, allow_writing_files=False)
    if model_name == "svr_rbf":
        return SVR(C=float(params.get("C", 1.0)), gamma=params.get("gamma", "scale"), kernel="rbf")
    if model_name == "svc_rbf":
        return SVC(C=float(params.get("C", 1.0)), gamma=params.get("gamma", "scale"), kernel="rbf", probability=True, random_state=random_state)
    if model_name == "one_vs_rest_logistic_regression":
        return OneVsRestClassifier(LogisticRegression(max_iter=1000, random_state=random_state))
    if model_name == "one_vs_rest_random_forest":
        return OneVsRestClassifier(RandomForestClassifier(n_estimators=int(params.get("n_estimators", 80)), random_state=random_state, n_jobs=1, min_samples_leaf=2))
    if model_name == "one_vs_rest_extra_trees":
        return OneVsRestClassifier(ExtraTreesClassifier(n_estimators=int(params.get("n_estimators", 80)), random_state=random_state, n_jobs=1, min_samples_leaf=2))
    raise ValueError(f"Unsupported model: {model_name}")
