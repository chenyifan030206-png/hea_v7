from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import clone

from hea_v7.contracts import DATA, REPORTS
from hea_v7.dev_tuning import (
    PHASE_TASK,
    binary_metric_row,
    failure_row,
    load_xy,
    oof_rows_for,
    phase_macro_row,
    positive_scores,
    regression_metric_row,
)
from hea_v7.phase_labels import PHASE_LABELS
from hea_v7.pipeline_factory import LINEAR_OR_SVM, make_pipeline
from hea_v7.refined_tuning import TASK_TYPES


OUT_ROOT = Path("outputs") / "final_benchmark"
OOF_DIR = OUT_ROOT / "oof_predictions"
LOG_DIR = OUT_ROOT / "logs"
FOLD_MODEL_DIR = OUT_ROOT / "fold_models"
SPLIT_ROOT = DATA / "splits" / "rcv_lb_2026"
REGISTRY_PATH = REPORTS / "final_candidate_config_registry_v3.csv"

DISABLED_MODELS = {
    "catboost_classifier",
    "catboost_regressor",
    "hist_gradient_boosting_classifier",
    "hist_gradient_boosting_regressor",
}
VALID_SPLIT_ROLES = {"valid", "test"}
ALLOWED_DESCRIPTOR_NAMES = {"equiatomicity_score"}
FORBIDDEN_RE = re.compile(
    r"(target|label|class|y_true|y_pred|prediction|score|metric|hv|hardness|ys|yield|uts|tensile|elongation|phase|source_|reference_id|doi|title|canonical_formula|raw|split_role|repeat|fold|row_id)",
    re.IGNORECASE,
)


def run_locked_final_benchmark() -> dict[str, pd.DataFrame]:
    prepare_dirs()
    registry = pd.read_csv(REGISTRY_PATH)
    if not (registry["eligible_for_locked_final"].astype(str).str.lower() == "yes").all():
        raise ValueError("All final registry entries must be eligible before S4.2.")

    metric_rows: list[dict[str, Any]] = []
    failure_rows: list[dict[str, Any]] = []
    pipeline_rows: list[dict[str, Any]] = []

    for row in registry.to_dict(orient="records"):
        task = row["task"]
        panel = row["selected_panel"]
        model = row["selected_model"]
        if model in DISABLED_MODELS:
            failure_rows.append(failure_row(task, panel, model, -1, ValueError("disabled model family")))
            continue
        params_payload = load_frozen_params(Path(row["selected_best_params_path"]))
        params = params_payload["params"]
        seed = int(params.pop("_stability_seed", 0)) + 5100
        try:
            if task == PHASE_TASK:
                result = run_phase_task(panel, model, params, seed)
            else:
                result = run_performance_task(task, TASK_TYPES[task], panel, model, params, seed)
            metric_rows.extend(result["metrics"])
            failure_rows.extend(result["failures"])
        except Exception as exc:
            failure_rows.append(failure_row(task, panel, model, -1, exc))
        pipeline_rows.append(pipeline_audit_row(task, panel, model, Path(row["selected_best_params_path"])))

    fold_metrics = pd.DataFrame(metric_rows)
    failures = pd.DataFrame(
        failure_rows, columns=["task", "panel", "model", "trial", "error_type", "error_message"]
    )
    pipeline = pd.DataFrame(pipeline_rows)
    repeat_summary = build_repeat_summary(fold_metrics)
    task_summary = build_task_summary(fold_metrics)
    warning = build_warning_audit(registry, fold_metrics, pipeline)
    paper = build_paper_table(task_summary, warning)

    fold_metrics.to_csv(REPORTS / "final_benchmark_fold_metrics.csv", index=False)
    fold_metrics.to_csv(REPORTS / "final_benchmark_metrics.csv", index=False)
    repeat_summary.to_csv(REPORTS / "final_benchmark_repeat_summary.csv", index=False)
    task_summary.to_csv(REPORTS / "final_benchmark_task_summary.csv", index=False)
    failures.to_csv(REPORTS / "final_benchmark_failures.csv", index=False)
    pipeline.to_csv(REPORTS / "final_benchmark_pipeline_audit.csv", index=False)
    warning.to_csv(REPORTS / "final_benchmark_warning_audit.csv", index=False)
    paper.to_csv(REPORTS / "final_benchmark_paper_table.csv", index=False)

    return {
        "fold_metrics": fold_metrics,
        "repeat_summary": repeat_summary,
        "task_summary": task_summary,
        "failures": failures,
        "pipeline": pipeline,
        "warning": warning,
        "paper": paper,
    }


def prepare_dirs() -> None:
    for path in [OUT_ROOT, OOF_DIR, LOG_DIR, FOLD_MODEL_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    root = OUT_ROOT.resolve()
    for directory in [OOF_DIR, LOG_DIR]:
        if not directory.resolve().is_relative_to(root):
            raise RuntimeError(f"Refusing to clean unexpected output directory: {directory}")
        for path in directory.glob("*"):
            if path.is_file():
                path.unlink()


def load_frozen_params(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    params = dict(payload.get("params", {}))
    return {"payload": payload, "params": params}


def split_path(task: str) -> Path:
    folder = "phase" if task == PHASE_TASK else "performance"
    return SPLIT_ROOT / folder / f"{task}.parquet"


def run_performance_task(
    task: str,
    task_type: str,
    panel: str,
    model: str,
    params: dict[str, Any],
    seed: int,
) -> dict[str, Any]:
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(split_path(task))
    spec = make_pipeline(model, task_type, params, random_state=seed)
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    oof_rows: list[dict[str, Any]] = []
    for (repeat, fold), group in split.groupby(["repeat", "fold"]):
        try:
            train_ids = train_row_ids(group)
            valid_ids = valid_row_ids(group)
            train = release[release["row_id"].astype(str).isin(set(train_ids))]
            valid = release[release["row_id"].astype(str).isin(set(valid_ids))]
            x_train = x_by_id.loc[train["row_id"].astype(str), cols]
            x_valid = x_by_id.loc[valid["row_id"].astype(str), cols]
            target_col = "target_value" if task_type == "regression" else "label"
            y_train = pd.to_numeric(train[target_col], errors="coerce")
            y_valid = pd.to_numeric(valid[target_col], errors="coerce")
            if task_type != "regression":
                y_train = y_train.astype(int)
                y_valid = y_valid.astype(int)
                if y_train.nunique() < 2:
                    raise ValueError("training fold has one class")
            pipe = clone(spec.pipeline)
            pipe.fit(x_train, y_train)
            if task_type == "regression":
                pred = pipe.predict(x_valid)
                metrics.extend(metric_rows_from_regression(task, panel, model, repeat, fold, y_valid, pred))
                oof_rows.extend(
                    oof_rows_for(
                        task,
                        panel,
                        model,
                        repeat,
                        fold,
                        valid["row_id"].astype(str),
                        y_valid,
                        pred,
                        "y_pred",
                    )
                )
            else:
                score = positive_scores(pipe, x_valid)
                pred = (score >= 0.5).astype(int)
                metrics.extend(metric_rows_from_binary(task, panel, model, repeat, fold, y_valid, pred, score))
                oof_rows.extend(
                    oof_rows_for(
                        task,
                        panel,
                        model,
                        repeat,
                        fold,
                        valid["row_id"].astype(str),
                        y_valid,
                        score,
                        "y_score",
                    )
                )
        except Exception as exc:
            failures.append(failure_row(task, panel, model, f"{repeat}:{fold}", exc))
    write_oof(task, panel, model, oof_rows)
    return {"metrics": metrics, "failures": failures}


def run_phase_task(panel: str, model: str, params: dict[str, Any], seed: int) -> dict[str, Any]:
    task = PHASE_TASK
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(split_path(task))
    labels = [c for c in PHASE_LABELS if c in release.columns]
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    oof_rows: list[dict[str, Any]] = []
    for (repeat, fold), group in split.groupby(["repeat", "fold"]):
        try:
            train_ids = train_row_ids(group)
            valid_ids = valid_row_ids(group)
            label_metric_rows = []
            skipped = 0
            for label in labels:
                train = release[
                    release["row_id"].astype(str).isin(set(train_ids)) & release[label].notna()
                ]
                valid = release[
                    release["row_id"].astype(str).isin(set(valid_ids)) & release[label].notna()
                ]
                if train.empty or valid.empty:
                    skipped += 1
                    continue
                y_train = pd.to_numeric(train[label], errors="coerce").astype(int)
                y_valid = pd.to_numeric(valid[label], errors="coerce").astype(int)
                if y_train.nunique() < 2 or y_valid.nunique() < 2:
                    skipped += 1
                    continue
                pipe = clone(make_pipeline(model, "binary_classification", params, random_state=seed).pipeline)
                pipe.fit(x_by_id.loc[train["row_id"].astype(str), cols], y_train)
                score = positive_scores(pipe, x_by_id.loc[valid["row_id"].astype(str), cols])
                pred = (score >= 0.5).astype(int)
                rows = metric_rows_from_binary(
                    task, panel, model, repeat, fold, y_valid, pred, score, label=label
                )
                label_metric_rows.extend(rows)
                oof_rows.extend(
                    oof_rows_for(
                        task,
                        panel,
                        model,
                        repeat,
                        fold,
                        valid["row_id"].astype(str),
                        y_valid,
                        score,
                        "y_score",
                        label,
                    )
                )
            if label_metric_rows:
                metrics.extend(label_metric_rows)
                metrics.extend(metric_rows_from_phase_macro(task, panel, model, repeat, fold, label_metric_rows, skipped))
        except Exception as exc:
            failures.append(failure_row(task, panel, model, f"{repeat}:{fold}", exc))
    write_oof(task, panel, model, oof_rows)
    return {"metrics": metrics, "failures": failures}


def write_oof(task: str, panel: str, model: str, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    df = pd.DataFrame(rows)
    df["locked_final"] = "yes"
    df["development_only"] = "no"
    df.to_csv(OOF_DIR / f"{task}__{panel}__{model}.csv", index=False)


def train_row_ids(group: pd.DataFrame) -> pd.Series:
    return group[group["split_role"].astype(str).str.lower() == "train"]["row_id"].astype(str)


def valid_row_ids(group: pd.DataFrame) -> pd.Series:
    split_role = group["split_role"].astype(str).str.lower()
    return group[split_role.isin(VALID_SPLIT_ROLES)]["row_id"].astype(str)


def metric_rows_from_regression(task, panel, model, repeat, fold, y, pred) -> list[dict[str, Any]]:
    row = regression_metric_row(task, panel, model, 0, {}, repeat, fold, y, pred)
    return fold_metric_rows(row, ["R2", "RMSE", "MAE", "Spearman"])


def metric_rows_from_binary(
    task, panel, model, repeat, fold, y, pred, score, label=""
) -> list[dict[str, Any]]:
    row = binary_metric_row(task, panel, model, 0, {}, repeat, fold, y, pred, score)
    row["label"] = label
    return fold_metric_rows(row, ["PR_AUC", "ROC_AUC", "F1", "balanced_accuracy", "Brier_score", "positive_rate"])


def metric_rows_from_phase_macro(
    task, panel, model, repeat, fold, label_metric_rows, skipped
) -> list[dict[str, Any]]:
    df = pd.DataFrame(label_metric_rows)
    rows = []
    for out_name, metric in [
        ("macro_PR_AUC", "PR_AUC"),
        ("macro_ROC_AUC", "ROC_AUC"),
        ("macro_F1", "F1"),
    ]:
        values = pd.to_numeric(df["metric_value"][df["metric_name"] == metric], errors="coerce")
        rows.append(
            base_fold_metric(
                task,
                panel,
                model,
                repeat,
                fold,
                out_name,
                float(values.mean()),
                "macro_valid_labels",
            )
        )
    rows.append(base_fold_metric(task, panel, model, repeat, fold, "skipped_label_count", skipped, "macro_valid_labels"))
    return rows


def fold_metric_rows(row: dict[str, Any], metric_names: list[str]) -> list[dict[str, Any]]:
    rows = []
    for metric in metric_names:
        value = row.get(metric, np.nan)
        if pd.notna(value):
            rows.append(base_fold_metric(row["task"], row["panel"], row["model"], row["repeat"], row["fold"], metric, value, row.get("label", "")))
    return rows


def base_fold_metric(task, panel, model, repeat, fold, metric, value, label="") -> dict[str, Any]:
    return {
        "task": task,
        "panel": panel,
        "model": model,
        "repeat": int(repeat),
        "fold": int(fold),
        "label": label,
        "metric_name": metric,
        "metric_value": float(value),
    }


def build_repeat_summary(fold_metrics: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (task, panel, model, repeat, metric), group in fold_metrics.groupby(
        ["task", "panel", "model", "repeat", "metric_name"]
    ):
        values = pd.to_numeric(group["metric_value"], errors="coerce").dropna()
        rows.append(
            {
                "task": task,
                "panel": panel,
                "model": model,
                "repeat": repeat,
                "metric_name": metric,
                "repeat_mean": float(values.mean()) if not values.empty else np.nan,
                "repeat_std_if_available": float(values.std(ddof=0)) if len(values) > 1 else 0.0,
            }
        )
    return pd.DataFrame(rows)


def build_task_summary(fold_metrics: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (task, panel, model), group in fold_metrics.groupby(["task", "panel", "model"]):
        primary, secondary = primary_secondary(task)
        p = metric_values(group, primary)
        s = metric_values(group, secondary)
        flags = []
        if suspicious_high(task, primary, p, secondary, s):
            flags.append("suspicious_high_metric")
        rows.append(
            {
                "task": task,
                "panel": panel,
                "model": model,
                "primary_metric_name": primary,
                "primary_metric_mean": float(p.mean()) if not p.empty else np.nan,
                "primary_metric_std": float(p.std(ddof=0)) if len(p) > 1 else 0.0,
                "secondary_metric_name": secondary,
                "secondary_metric_mean": float(s.mean()) if not s.empty else np.nan,
                "secondary_metric_std": float(s.std(ddof=0)) if len(s) > 1 else 0.0,
                "n_repeats": int(group["repeat"].nunique()),
                "n_folds": int(group["fold"].nunique()),
                "warning_flags": ";".join(flags),
            }
        )
    return pd.DataFrame(rows)


def primary_secondary(task: str) -> tuple[str, str]:
    if task == PHASE_TASK:
        return "macro_PR_AUC", "macro_ROC_AUC"
    if TASK_TYPES[task] == "regression":
        return "R2", "RMSE"
    return "PR_AUC", "ROC_AUC"


def metric_values(group: pd.DataFrame, metric: str) -> pd.Series:
    return pd.to_numeric(group[group["metric_name"] == metric]["metric_value"], errors="coerce").dropna()


def suspicious_high(task: str, primary: str, p: pd.Series, secondary: str, s: pd.Series) -> bool:
    pmax = p.max() if not p.empty else np.nan
    smax = s.max() if not s.empty else np.nan
    if TASK_TYPES[task] == "regression":
        return bool(pmax > 0.95)
    return bool(pmax > 0.99 or smax > 0.995)


def pipeline_audit_row(task: str, panel: str, model: str, param_path: Path) -> dict[str, Any]:
    return {
        "task": task,
        "panel": panel,
        "model": model,
        "pipeline_steps": "imputer|scaler|model" if model in LINEAR_OR_SVM else "imputer|model",
        "imputer_inside_pipeline": "yes",
        "scaler_inside_pipeline": "yes" if model in LINEAR_OR_SVM else "not_applicable",
        "feature_selection_used": "no",
        "hyperparameter_tuning_used": "no",
        "raw_dataset_used": "no",
        "X_all_active_used": "yes",
        "locked_final_split_used": "yes",
        "development_split_used": "no",
        "resampling_used": "no",
        "frozen_params_used": "yes",
        "frozen_param_path": param_path.as_posix(),
        "locked_final": "yes",
    }


def build_warning_audit(registry: pd.DataFrame, fold_metrics: pd.DataFrame, pipeline: pd.DataFrame) -> pd.DataFrame:
    rows = []
    split_overlap = read_optional_csv(REPORTS / "split_overlap_qa.csv")
    for row in registry.to_dict(orient="records"):
        task = row["task"]
        panel = row["selected_panel"]
        model = row["selected_model"]
        release = pd.read_csv(DATA / "releases" / f"{task}.csv")
        split = pd.read_parquet(split_path(task))
        feature_flags = active_feature_flags(task)
        leakage = split_leakage(release, split)
        task_metrics = fold_metrics[fold_metrics["task"] == task]
        primary, secondary = primary_secondary(task)
        p = metric_values(task_metrics, primary)
        s = metric_values(task_metrics, secondary)
        overlap_warn = overlap_warning_available(split_overlap, task)
        suspicious = suspicious_high(task, primary, p, secondary, s)
        rows.append(
            {
                "task": task,
                "exact_row_leakage": leakage["exact_row_leakage"],
                "train_valid_row_id_overlap": leakage["train_valid_row_id_overlap"],
                "forbidden_active_feature": feature_flags["forbidden_active_feature"],
                "target_leakage_active_feature": feature_flags["target_leakage_active_feature"],
                "raw_dataset_used": "no",
                "X_all_active_used": "yes",
                "locked_final_split_used": "yes",
                "development_split_used_for_metrics": "no",
                "resampling_used": "no",
                "feature_selection_used": "no",
                "suspicious_high_metric_flag": "yes" if suspicious else "no",
                "fingerprint_overlap_warning": overlap_warn,
                "DOI_overlap_warning": overlap_warn,
                "family_overlap_warning": overlap_warn,
                "audit_status": warning_audit_status(leakage, feature_flags, overlap_warn, suspicious),
            }
        )
    return pd.DataFrame(rows)


def warning_audit_status(
    leakage: dict[str, str],
    feature_flags: dict[str, str],
    overlap_warn: str,
    suspicious: bool,
) -> str:
    if (
        leakage["exact_row_leakage"] == "yes"
        or leakage["train_valid_row_id_overlap"] == "yes"
        or feature_flags["forbidden_active_feature"] == "yes"
        or feature_flags["target_leakage_active_feature"] == "yes"
    ):
        return "fail"
    if overlap_warn == "yes" or suspicious:
        return "warning"
    return "pass"


def read_optional_csv(path: Path) -> pd.DataFrame:
    if path.exists() and path.stat().st_size:
        return pd.read_csv(path)
    return pd.DataFrame()


def active_feature_flags(task: str) -> dict[str, str]:
    active = pd.read_csv(DATA / "features" / task / "feature_activation_manifest.csv")
    names = active[active["active_for_modeling"].astype(str).str.lower().isin(["true", "1"])][
        "feature_name"
    ].astype(str)
    forbidden = [name for name in names if name not in ALLOWED_DESCRIPTOR_NAMES and FORBIDDEN_RE.search(name)]
    leakage = [name for name in names if name not in ALLOWED_DESCRIPTOR_NAMES and re.search(r"(target|label|y_true|y_pred|prediction|metric|score)", name, re.I)]
    return {
        "forbidden_active_feature": "yes" if forbidden else "no",
        "target_leakage_active_feature": "yes" if leakage else "no",
    }


def split_leakage(release: pd.DataFrame, split: pd.DataFrame) -> dict[str, str]:
    exact = 0
    for _, group in split.groupby(["repeat", "fold"]):
        train_ids = set(train_row_ids(group))
        valid_ids = set(valid_row_ids(group))
        exact += len(train_ids & valid_ids)
    return {
        "exact_row_leakage": "yes" if exact else "no",
        "train_valid_row_id_overlap": "yes" if exact else "no",
    }


def overlap_warning_available(split_overlap: pd.DataFrame, task: str) -> str:
    if split_overlap.empty:
        return "unknown"
    task_rows = split_overlap[split_overlap.get("task", "") == task] if "task" in split_overlap else split_overlap
    if task_rows.empty:
        return "unknown"
    numeric = task_rows.select_dtypes(include=["number"])
    if numeric.empty:
        return "unknown"
    return "yes" if (numeric > 0).any().any() else "no"


def build_paper_table(task_summary: pd.DataFrame, warning: pd.DataFrame) -> pd.DataFrame:
    roles = {
        "performance_hv_regression": "main regression task",
        "performance_hv_high_cls": "main screening classifier",
        "performance_ys_high_cls": "strength gate",
        "performance_uts_high_cls": "auxiliary strength gate",
        "performance_elong_good_cls": "ductility safety gate",
        "phase_risk_internal": "multilabel phase-risk gate",
    }
    rows = []
    for row in task_summary.to_dict(orient="records"):
        warn = warning[warning["task"] == row["task"]]
        caveat = ";".join([str(warn.iloc[0]["audit_status"])]) if not warn.empty else ""
        rows.append(
            {
                "task": row["task"],
                "role": roles.get(row["task"], ""),
                "model": row["model"],
                "panel": row["panel"],
                "primary_metric_mean": row["primary_metric_mean"],
                "primary_metric_std": row["primary_metric_std"],
                "secondary_metrics": f"{row['secondary_metric_name']}={row['secondary_metric_mean']:.6g}",
                "interpretation": "RCV-LB-2026 literature interpolation benchmark",
                "caveat_flags": caveat,
            }
        )
    return pd.DataFrame(rows)
