from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import (
    average_precision_score,
    balanced_accuracy_score,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    roc_auc_score,
)

from hea_v7.contracts import DATA, REPORTS
from hea_v7.io import write_markdown
from hea_v7.phase_labels import PHASE_LABELS
from hea_v7.pipeline_utils import (
    ModelSpec,
    binary_model_specs,
    phase_model_specs,
    pipeline_audit_row,
    regression_model_specs,
)


OUTPUT_ROOT = Path("outputs") / "smoke_test"
OOF_DIR = OUTPUT_ROOT / "oof_predictions"
SMOKE_REPEATS = [0, 1]
SMOKE_FOLDS = [0, 1, 2]


PERFORMANCE_TASKS = {
    "performance_hv_regression": "regression",
    "performance_hv_high_cls": "binary",
    "performance_ys_high_cls": "binary",
    "performance_uts_high_cls": "binary",
    "performance_elong_good_cls": "binary",
}


@dataclass(frozen=True)
class TaskData:
    task: str
    release: pd.DataFrame
    features: pd.DataFrame
    splits: pd.DataFrame


def run_smoke_modeling() -> dict[str, Any]:
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    OOF_DIR.mkdir(parents=True, exist_ok=True)
    metrics_rows: list[dict[str, Any]] = []
    audit_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []

    for task, task_kind in PERFORMANCE_TASKS.items():
        data = load_task_data(task, "performance")
        specs = regression_model_specs() if task_kind == "regression" else binary_model_specs()
        for spec in specs:
            audit_rows.append(pipeline_audit_row(task, spec, row_count_match=len(data.release) == len(data.features)))
            try:
                result = run_performance_task(data, spec, task_kind)
                metrics_rows.extend(result["metrics"])
            except Exception as exc:
                failures.append(failure_row(task, spec.name, "", exc))

    phase_data = load_task_data("phase_risk_internal", "phase")
    for spec in phase_model_specs():
        audit_rows.append(
            pipeline_audit_row("phase_risk_internal", spec, row_count_match=len(phase_data.release) == len(phase_data.features))
        )
        try:
            result = run_phase_task(phase_data, spec)
            metrics_rows.extend(result["metrics"])
        except Exception as exc:
            failures.append(failure_row("phase_risk_internal", spec.name, "", exc))

    metrics = pd.DataFrame(metrics_rows)
    audit = pd.DataFrame(audit_rows)
    failures_df = pd.DataFrame(failures, columns=["task", "model", "fold_id", "error_type", "error_message"])
    metrics.to_csv(REPORTS / "smoke_test_metrics.csv", index=False)
    audit.to_csv(REPORTS / "smoke_test_pipeline_audit.csv", index=False)
    failures_df.to_csv(REPORTS / "smoke_test_failures.csv", index=False)
    write_summary(metrics, audit, failures_df)
    return {"metrics": metrics, "audit": audit, "failures": failures_df}


def load_task_data(task: str, split_group: str) -> TaskData:
    release = pd.read_csv(DATA / "releases" / f"{task}.csv")
    features = pd.read_parquet(DATA / "features" / task / "X_all_active.parquet")
    split_path = DATA / "splits" / "rcv_lb_2026" / split_group / f"{task}.parquet"
    splits = pd.read_parquet(split_path)
    splits = splits[splits["repeat"].isin(SMOKE_REPEATS) & splits["fold"].isin(SMOKE_FOLDS)].copy()
    return TaskData(task=task, release=release, features=features, splits=splits)


def merge_xy(data: TaskData) -> pd.DataFrame:
    release = data.release.copy()
    release["release_row_id"] = release["row_id"].astype(str)
    if len(release) != len(data.features):
        raise ValueError(f"{data.task}: release/features row count mismatch")
    if release["release_row_id"].tolist() != data.features["release_row_id"].astype(str).tolist():
        raise ValueError(f"{data.task}: release/features row order mismatch")
    return release


def feature_columns(frame: pd.DataFrame) -> list[str]:
    return [col for col in frame.columns if col not in {"release_row_id"} and pd.api.types.is_numeric_dtype(frame[col])]


def run_performance_task(data: TaskData, spec: ModelSpec, task_kind: str) -> dict[str, Any]:
    frame = merge_xy(data)
    x_cols = feature_columns(data.features)
    features_by_id = data.features.set_index("release_row_id")
    metrics_rows = []
    oof_rows = []
    for repeat, fold, train_idx, valid_idx in fold_indices(data.splits):
        fold_id = f"repeat={repeat};fold={fold}"
        train_ids = row_ids_for_indices(data.release, train_idx)
        valid_ids = row_ids_for_indices(data.release, valid_idx)
        train = frame[frame["release_row_id"].isin(train_ids)].copy()
        valid = frame[frame["release_row_id"].isin(valid_ids)].copy()
        X_train = features_by_id.loc[train["release_row_id"], x_cols]
        X_valid = features_by_id.loc[valid["release_row_id"], x_cols]
        if task_kind == "regression":
            y_train = pd.to_numeric(train["target_value"], errors="coerce")
            y_valid = pd.to_numeric(valid["target_value"], errors="coerce")
            model = clone(spec.pipeline)
            model.fit(X_train, y_train)
            pred = model.predict(X_valid)
            metrics_rows.append(regression_metrics(data.task, spec.name, repeat, fold, y_valid, pred))
            oof_rows.extend(oof_prediction_rows(data.task, spec.name, repeat, fold, valid["release_row_id"], y_valid, pred, "y_pred"))
        else:
            y_train = pd.to_numeric(train["label"], errors="coerce").astype(int)
            y_valid = pd.to_numeric(valid["label"], errors="coerce").astype(int)
            if y_train.nunique() < 2:
                metrics_rows.append(skip_metrics(data.task, spec.name, repeat, fold, "train_one_class"))
                continue
            model = clone(spec.pipeline)
            model.fit(X_train, y_train)
            score = positive_scores(model, X_valid)
            pred = (score >= 0.5).astype(int)
            metrics_rows.append(binary_metrics(data.task, spec.name, repeat, fold, y_valid, pred, score))
            oof_rows.extend(oof_prediction_rows(data.task, spec.name, repeat, fold, valid["release_row_id"], y_valid, score, "y_score"))
    write_oof(data.task, spec.name, oof_rows)
    return {"metrics": metrics_rows}


def run_phase_task(data: TaskData, spec: ModelSpec) -> dict[str, Any]:
    frame = merge_xy(data)
    x_cols = feature_columns(data.features)
    features_by_id = data.features.set_index("release_row_id")
    metrics_rows = []
    oof_rows = []
    labels = [label for label in PHASE_LABELS if label in frame.columns]
    for repeat, fold, train_idx, valid_idx in fold_indices(data.splits):
        train_ids = row_ids_for_indices(data.release, train_idx)
        valid_ids = row_ids_for_indices(data.release, valid_idx)
        train_all = frame[frame["release_row_id"].isin(train_ids)].copy()
        valid_all = frame[frame["release_row_id"].isin(valid_ids)].copy()
        valid_label_metrics = []
        skipped = 0
        for label in labels:
            train = train_all[train_all[label].notna()].copy()
            valid = valid_all[valid_all[label].notna()].copy()
            if train.empty or valid.empty:
                skipped += 1
                continue
            y_train = pd.to_numeric(train[label], errors="coerce").astype(int)
            y_valid = pd.to_numeric(valid[label], errors="coerce").astype(int)
            if y_train.nunique() < 2 or y_valid.nunique() < 2:
                skipped += 1
                continue
            model = clone(spec.pipeline)
            X_train = features_by_id.loc[train["release_row_id"], x_cols]
            X_valid = features_by_id.loc[valid["release_row_id"], x_cols]
            model.fit(X_train, y_train)
            score = positive_scores(model, X_valid)
            pred = (score >= 0.5).astype(int)
            row = binary_metrics(data.task, spec.name, repeat, fold, y_valid, pred, score)
            row["label"] = label
            valid_label_metrics.append(row)
            oof_rows.extend(
                oof_prediction_rows(
                    data.task,
                    spec.name,
                    repeat,
                    fold,
                    valid["release_row_id"],
                    y_valid,
                    score,
                    "y_score",
                    label=label,
                )
            )
        metrics_rows.extend(valid_label_metrics)
        if valid_label_metrics:
            macro = macro_phase_metrics(data.task, spec.name, repeat, fold, valid_label_metrics, skipped)
            metrics_rows.append(macro)
        else:
            metrics_rows.append(skip_metrics(data.task, spec.name, repeat, fold, "all_labels_skipped", skipped_labels=skipped))
    write_oof(data.task, spec.name, oof_rows)
    return {"metrics": metrics_rows}


def fold_indices(splits: pd.DataFrame):
    for (repeat, fold), group in splits.groupby(["repeat", "fold"], sort=True):
        train = group[group["split_role"] == "train"]["row_id"].astype(str).tolist()
        valid = group[group["split_role"] == "test"]["row_id"].astype(str).tolist()
        yield int(repeat), int(fold), train, valid


def row_ids_for_indices(release: pd.DataFrame, row_ids: list[str]) -> set[str]:
    available = set(release["row_id"].astype(str))
    return set(row_ids) & available


def positive_scores(model, X_valid: pd.DataFrame) -> np.ndarray:
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(X_valid)
        if isinstance(proba, list):
            return np.asarray(proba[0])[:, 1]
        return np.asarray(proba)[:, 1]
    if hasattr(model, "decision_function"):
        raw = model.decision_function(X_valid)
        return 1.0 / (1.0 + np.exp(-raw))
    return np.asarray(model.predict(X_valid), dtype=float)


def regression_metrics(task: str, model: str, repeat: int, fold: int, y_true, y_pred) -> dict[str, Any]:
    rmse = float(np.sqrt(mean_squared_error(y_true, y_pred)))
    row = {
        "task": task,
        "model": model,
        "repeat": repeat,
        "fold": fold,
        "label": "",
        "metric_family": "regression",
        "r2": float(r2_score(y_true, y_pred)),
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "rmse": rmse,
        "spearman": np.nan,
        "roc_auc": np.nan,
        "pr_auc": np.nan,
        "balanced_accuracy": np.nan,
        "f1": np.nan,
        "positive_rate_valid": np.nan,
        "skipped_labels_count": 0,
        "status": "ok",
    }
    try:
        from scipy.stats import spearmanr

        row["spearman"] = float(spearmanr(y_true, y_pred, nan_policy="omit").statistic)
    except Exception:
        row["spearman"] = np.nan
    return row


def binary_metrics(task: str, model: str, repeat: int, fold: int, y_true, y_pred, y_score) -> dict[str, Any]:
    both = pd.Series(y_true).nunique() == 2
    return {
        "task": task,
        "model": model,
        "repeat": repeat,
        "fold": fold,
        "label": "",
        "metric_family": "classification",
        "r2": np.nan,
        "mae": np.nan,
        "rmse": np.nan,
        "spearman": np.nan,
        "roc_auc": float(roc_auc_score(y_true, y_score)) if both else np.nan,
        "pr_auc": float(average_precision_score(y_true, y_score)) if both else np.nan,
        "balanced_accuracy": float(balanced_accuracy_score(y_true, y_pred)),
        "f1": float(f1_score(y_true, y_pred, zero_division=0)),
        "positive_rate_valid": float(pd.Series(y_true).mean()),
        "skipped_labels_count": 0,
        "status": "ok" if both else "one_class_valid",
    }


def macro_phase_metrics(task: str, model: str, repeat: int, fold: int, rows: list[dict[str, Any]], skipped: int) -> dict[str, Any]:
    frame = pd.DataFrame(rows)
    return {
        "task": task,
        "model": model,
        "repeat": repeat,
        "fold": fold,
        "label": "macro_valid_labels",
        "metric_family": "multilabel_macro",
        "r2": np.nan,
        "mae": np.nan,
        "rmse": np.nan,
        "spearman": np.nan,
        "roc_auc": float(frame["roc_auc"].mean(skipna=True)),
        "pr_auc": float(frame["pr_auc"].mean(skipna=True)),
        "balanced_accuracy": float(frame["balanced_accuracy"].mean(skipna=True)),
        "f1": float(frame["f1"].mean(skipna=True)),
        "positive_rate_valid": float(frame["positive_rate_valid"].mean(skipna=True)),
        "skipped_labels_count": skipped,
        "status": "ok",
    }


def skip_metrics(task: str, model: str, repeat: int, fold: int, reason: str, skipped_labels: int = 0) -> dict[str, Any]:
    return {
        "task": task,
        "model": model,
        "repeat": repeat,
        "fold": fold,
        "label": "",
        "metric_family": "skip",
        "r2": np.nan,
        "mae": np.nan,
        "rmse": np.nan,
        "spearman": np.nan,
        "roc_auc": np.nan,
        "pr_auc": np.nan,
        "balanced_accuracy": np.nan,
        "f1": np.nan,
        "positive_rate_valid": np.nan,
        "skipped_labels_count": skipped_labels,
        "status": reason,
    }


def oof_prediction_rows(task: str, model: str, repeat: int, fold: int, row_ids, y_true, values, value_col: str, label: str = ""):
    rows = []
    for row_id, y, value in zip(row_ids, y_true, values):
        rows.append(
            {
                "task": task,
                "model": model,
                "repeat": repeat,
                "fold": fold,
                "label": label,
                "release_row_id": row_id,
                "y_true": y,
                value_col: value,
                "split_role": "valid",
            }
        )
    return rows


def write_oof(task: str, model: str, rows: list[dict[str, Any]]) -> None:
    path = OOF_DIR / f"{task}__{model}.csv"
    pd.DataFrame(rows).to_csv(path, index=False)


def failure_row(task: str, model: str, fold_id: str, exc: Exception) -> dict[str, str]:
    return {
        "task": task,
        "model": model,
        "fold_id": fold_id,
        "error_type": type(exc).__name__,
        "error_message": str(exc),
    }


def write_summary(metrics: pd.DataFrame, audit: pd.DataFrame, failures: pd.DataFrame) -> None:
    lines = [
        "This is a smoke test only.",
        "The results are not formal benchmark results.",
        "No hyperparameter tuning was performed.",
        "No feature selection was performed.",
        "No SHAP/LASSO/GA/RFECV/SFS/permutation importance was performed.",
        "Full RCV-LB-2026 benchmark remains a later stage.",
        "`dataset/` was not modified.",
        "",
        f"- Metrics rows: {len(metrics)}",
        f"- Pipeline audit rows: {len(audit)}",
        f"- Failure rows: {len(failures)}",
    ]
    if not metrics.empty:
        lines.append("")
        lines.append("Metric range sanity:")
        for metric in ["r2", "mae", "rmse", "spearman", "roc_auc", "pr_auc", "balanced_accuracy", "f1"]:
            if metric in metrics:
                vals = pd.to_numeric(metrics[metric], errors="coerce").dropna()
                if not vals.empty:
                    lines.append(f"- {metric}: min={vals.min():.6g}, max={vals.max():.6g}")
    write_markdown(REPORTS / "smoke_test_summary.md", "Smoke test summary", lines)
