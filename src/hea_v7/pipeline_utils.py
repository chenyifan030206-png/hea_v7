from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.multiclass import OneVsRestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


ModelKind = Literal["regression", "binary_classification", "multilabel_classification"]


@dataclass(frozen=True)
class ModelSpec:
    name: str
    kind: ModelKind
    pipeline: Pipeline
    scaler_expected: str


def regression_model_specs(random_state: int = 2026) -> list[ModelSpec]:
    return [
        ModelSpec(
            name="dummy_regressor_mean",
            kind="regression",
            pipeline=Pipeline(
                [
                    ("imputer", SimpleImputer(strategy="median")),
                    ("model", DummyRegressor(strategy="mean")),
                ]
            ),
            scaler_expected="not_applicable",
        ),
        ModelSpec(
            name="ridge_baseline",
            kind="regression",
            pipeline=Pipeline(
                [
                    ("imputer", SimpleImputer(strategy="median")),
                    ("scaler", StandardScaler()),
                    ("model", Ridge(alpha=1.0, random_state=random_state)),
                ]
            ),
            scaler_expected="yes",
        ),
        ModelSpec(
            name="random_forest_regressor_small",
            kind="regression",
            pipeline=Pipeline(
                [
                    ("imputer", SimpleImputer(strategy="median")),
                    (
                        "model",
                        RandomForestRegressor(
                            n_estimators=100,
                            random_state=random_state,
                            n_jobs=1,
                            min_samples_leaf=2,
                        ),
                    ),
                ]
            ),
            scaler_expected="not_applicable",
        ),
    ]


def binary_model_specs(random_state: int = 2026) -> list[ModelSpec]:
    return [
        ModelSpec(
            name="dummy_classifier_prior",
            kind="binary_classification",
            pipeline=Pipeline(
                [
                    ("imputer", SimpleImputer(strategy="median")),
                    ("model", DummyClassifier(strategy="prior")),
                ]
            ),
            scaler_expected="not_applicable",
        ),
        ModelSpec(
            name="logistic_regression_baseline",
            kind="binary_classification",
            pipeline=Pipeline(
                [
                    ("imputer", SimpleImputer(strategy="median")),
                    ("scaler", StandardScaler()),
                    (
                        "model",
                        LogisticRegression(max_iter=1000, solver="lbfgs", random_state=random_state),
                    ),
                ]
            ),
            scaler_expected="yes",
        ),
        ModelSpec(
            name="random_forest_classifier_small",
            kind="binary_classification",
            pipeline=Pipeline(
                [
                    ("imputer", SimpleImputer(strategy="median")),
                    (
                        "model",
                        RandomForestClassifier(
                            n_estimators=100,
                            random_state=random_state,
                            n_jobs=1,
                            min_samples_leaf=2,
                            class_weight="balanced_subsample",
                        ),
                    ),
                ]
            ),
            scaler_expected="not_applicable",
        ),
    ]


def phase_model_specs(random_state: int = 2026) -> list[ModelSpec]:
    return [
        ModelSpec(
            name="one_vs_rest_logistic_regression_baseline",
            kind="multilabel_classification",
            pipeline=Pipeline(
                [
                    ("imputer", SimpleImputer(strategy="median")),
                    ("scaler", StandardScaler()),
                    (
                        "model",
                        OneVsRestClassifier(
                            LogisticRegression(max_iter=1000, solver="lbfgs", random_state=random_state)
                        ),
                    ),
                ]
            ),
            scaler_expected="yes",
        )
    ]


def pipeline_audit_row(task: str, spec: ModelSpec, row_count_match: bool) -> dict[str, str | int]:
    step_names = [name for name, _ in spec.pipeline.steps]
    return {
        "task": task,
        "model": spec.name,
        "pipeline_steps": "|".join(step_names),
        "imputer_inside_pipeline": "yes" if "imputer" in step_names else "no",
        "scaler_inside_pipeline": spec.scaler_expected,
        "feature_selection_used": "no",
        "hyperparameter_tuning_used": "no",
        "raw_dataset_used": "no",
        "X_all_active_used": "yes",
        "row_count_match": "yes" if row_count_match else "no",
        "smoke_only": "yes",
    }
