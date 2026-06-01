from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.model_selection import GroupKFold

from hea_v7.contracts import DATA, REPORTS
from hea_v7.dev_tuning import (
    PHASE_TASK,
    binary_metric_row,
    load_xy,
    phase_macro_row,
    positive_scores,
    regression_metric_row,
)
from hea_v7.final_benchmark import (
    active_feature_flags,
    load_frozen_params,
    metric_values,
    primary_secondary,
    suspicious_high,
)
from hea_v7.phase_labels import PHASE_LABELS
from hea_v7.pipeline_factory import LINEAR_OR_SVM, make_pipeline
from hea_v7.refined_tuning import TASK_TYPES


OUT_ROOT = Path("outputs") / "track_b_stress_tests"
OOF_DIR = OUT_ROOT / "oof_predictions"
LOG_DIR = OUT_ROOT / "logs"
REGISTRY_PATH = REPORTS / "final_candidate_config_registry_v3.csv"

PERFORMANCE_TASKS = [
    "performance_hv_regression",
    "performance_hv_high_cls",
    "performance_ys_high_cls",
    "performance_uts_high_cls",
    "performance_elong_good_cls",
]

TRACKS = {
    "B1_DOI_REFERENCE_HELDOUT": "literature-source robustness",
    "B2_ALLOY_FAMILY_HELDOUT": "alloy-family extrapolation stress test",
    "B3_PHASE_SOURCE_HELDOUT": "phase label source robustness",
}

FORBIDDEN_RE = re.compile(
    r"(target|label|class|y_true|y_pred|prediction|score|metric|hv|hardness|ys|yield|uts|tensile|elongation|phase|source_|reference_id|doi|title|canonical_formula|raw|split_role|repeat|fold|row_id)",
    re.IGNORECASE,
)


def run_track_b_stress_tests() -> dict[str, pd.DataFrame]:
    prepare_dirs()
    registry = pd.read_csv(REGISTRY_PATH)
    require_registry(registry)
    metric_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    split_rows: list[dict[str, Any]] = []
    pipeline_rows: list[dict[str, Any]] = []
    warning_rows: list[dict[str, Any]] = []

    for task in PERFORMANCE_TASKS:
        row = registry_row(registry, task)
        for track in ["B1_DOI_REFERENCE_HELDOUT", "B2_ALLOY_FAMILY_HELDOUT"]:
            result = run_performance_track(track, row)
            metric_rows.extend(result["metrics"])
            failures.extend(result["failures"])
            split_rows.extend(result["splits"])
            warning_rows.extend(result["warnings"])
            pipeline_rows.append(pipeline_audit_row(track, row))

    phase_row = registry_row(registry, PHASE_TASK)
    result = run_phase_source_heldout(phase_row)
    metric_rows.extend(result["metrics"])
    failures.extend(result["failures"])
    split_rows.extend(result["splits"])
    warning_rows.extend(result["warnings"])
    pipeline_rows.append(pipeline_audit_row("B3_PHASE_SOURCE_HELDOUT", phase_row))

    metrics = pd.DataFrame(metric_rows)
    failures_df = pd.DataFrame(
        failures,
        columns=["track", "task", "panel", "model", "fold_or_source", "error_type", "error_message"],
    )
    split_summary = pd.DataFrame(split_rows)
    pipeline = pd.DataFrame(pipeline_rows)
    warning = pd.DataFrame(warning_rows)
    task_summary = build_task_summary(metrics, failures_df)
    comparison = build_track_a_comparison(task_summary)
    paper = build_paper_table(comparison)

    split_summary.to_csv(REPORTS / "track_b_split_summary.csv", index=False)
    metrics[metrics["track"].eq("B1_DOI_REFERENCE_HELDOUT")].to_csv(
        REPORTS / "track_b_doi_groupkfold_metrics.csv", index=False
    )
    metrics[metrics["track"].eq("B2_ALLOY_FAMILY_HELDOUT")].to_csv(
        REPORTS / "track_b_family_groupkfold_metrics.csv", index=False
    )
    metrics[metrics["track"].eq("B3_PHASE_SOURCE_HELDOUT")].to_csv(
        REPORTS / "track_b_phase_source_heldout_metrics.csv", index=False
    )
    task_summary.to_csv(REPORTS / "track_b_task_summary.csv", index=False)
    comparison.to_csv(REPORTS / "track_b_vs_track_a_comparison.csv", index=False)
    pipeline.to_csv(REPORTS / "track_b_pipeline_audit.csv", index=False)
    warning.to_csv(REPORTS / "track_b_warning_audit.csv", index=False)
    failures_df.to_csv(REPORTS / "track_b_failures.csv", index=False)
    paper.to_csv(REPORTS / "track_b_paper_table.csv", index=False)

    return {
        "metrics": metrics,
        "failures": failures_df,
        "split_summary": split_summary,
        "pipeline": pipeline,
        "warning": warning,
        "task_summary": task_summary,
        "comparison": comparison,
        "paper": paper,
    }


def prepare_dirs() -> None:
    for path in [OUT_ROOT, OOF_DIR, LOG_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    root = OUT_ROOT.resolve()
    for directory in [OOF_DIR, LOG_DIR]:
        if not directory.resolve().is_relative_to(root):
            raise RuntimeError(f"Refusing to clean unexpected output directory: {directory}")
        for path in directory.glob("*"):
            if path.is_file():
                path.unlink()


def require_registry(registry: pd.DataFrame) -> None:
    if not (registry["eligible_for_locked_final"].astype(str).str.lower() == "yes").all():
        raise ValueError("Track B requires all registry entries to be eligible for locked final.")


def registry_row(registry: pd.DataFrame, task: str) -> dict[str, Any]:
    rows = registry[registry["task"].eq(task)]
    if rows.empty:
        raise ValueError(f"Missing registry row for {task}")
    return rows.iloc[0].to_dict()


def run_performance_track(track: str, registry: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    task = registry["task"]
    panel = registry["selected_panel"]
    model = registry["selected_model"]
    task_type = TASK_TYPES[task]
    release, x_by_id, cols = load_xy(task, panel)
    params, seed = frozen_params(registry)
    group_col, groups = group_values(release, track)
    splits, split_meta, split_failures = group_splits(release, groups, task, task_type, group_col, track)
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = split_failures
    oof: list[dict[str, Any]] = []
    warning_rows: list[dict[str, Any]] = []

    spec = make_pipeline(model, task_type, params, random_state=seed)
    for fold, train_idx, valid_idx, heldout_group in splits:
        try:
            train = release.iloc[train_idx]
            valid = release.iloc[valid_idx]
            if set(train["row_id"].astype(str)) & set(valid["row_id"].astype(str)):
                raise ValueError("train/valid row_id overlap")
            y_col = "target_value" if task_type == "regression" else "label"
            y_train = pd.to_numeric(train[y_col], errors="coerce")
            y_valid = pd.to_numeric(valid[y_col], errors="coerce")
            if task_type != "regression":
                y_train = y_train.astype(int)
                y_valid = y_valid.astype(int)
                if y_train.nunique() < 2:
                    raise ValueError("training fold has one class")
            pipe = clone(spec.pipeline)
            pipe.fit(x_by_id.loc[train["row_id"].astype(str), cols], y_train)
            if task_type == "regression":
                pred = pipe.predict(x_by_id.loc[valid["row_id"].astype(str), cols])
                row = regression_metric_row(task, panel, model, 0, {}, 0, fold, y_valid, pred)
                metrics.append(track_metric_row(track, row, heldout_group, valid))
                oof.extend(
                    oof_rows(track, task, panel, model, fold, heldout_group, valid["row_id"], y_valid, pred, "y_pred")
                )
            else:
                score = positive_scores(pipe, x_by_id.loc[valid["row_id"].astype(str), cols])
                pred = (score >= 0.5).astype(int)
                row = binary_metric_row(task, panel, model, 0, {}, 0, fold, y_valid, pred, score)
                row["valid_positive_count"] = int(y_valid.sum())
                row["valid_negative_count"] = int((1 - y_valid).sum())
                metrics.append(track_metric_row(track, row, heldout_group, valid))
                oof.extend(
                    oof_rows(track, task, panel, model, fold, heldout_group, valid["row_id"], y_valid, score, "y_score")
                )
            warning_rows.append(
                warning_audit_row(track, task, panel, model, train, valid, heldout_group, group_col, metrics[-1:])
            )
        except Exception as exc:
            failures.append(failure_row(track, task, panel, model, fold, exc))
    write_oof(track, task, panel, model, oof)
    return {
        "metrics": metrics,
        "failures": failures,
        "splits": split_meta,
        "warnings": warning_rows,
    }


def run_phase_source_heldout(registry: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    task = PHASE_TASK
    panel = registry["selected_panel"]
    model = registry["selected_model"]
    release, x_by_id, cols = load_xy(task, panel)
    source_col = "source_dataset" if "source_dataset" in release.columns else "source_file"
    params, seed = frozen_params(registry)
    labels = [c for c in PHASE_LABELS if c in release.columns]
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    split_rows: list[dict[str, Any]] = []
    warning_rows: list[dict[str, Any]] = []
    oof: list[dict[str, Any]] = []
    for fold, source in enumerate(sorted(release[source_col].astype(str).unique())):
        train = release[release[source_col].astype(str).ne(source)]
        valid = release[release[source_col].astype(str).eq(source)]
        split_rows.append(
            split_summary_row("B3_PHASE_SOURCE_HELDOUT", task, fold, source_col, source, len(train), len(valid), "ok")
        )
        label_rows = []
        skipped_reasons = []
        try:
            for label in labels:
                train_l = train[train[label].notna()]
                valid_l = valid[valid[label].notna()]
                if train_l.empty or valid_l.empty:
                    skipped_reasons.append(f"{label}:missing_label_rows")
                    continue
                y_train = pd.to_numeric(train_l[label], errors="coerce").astype(int)
                y_valid = pd.to_numeric(valid_l[label], errors="coerce").astype(int)
                if y_train.nunique() < 2 or y_valid.nunique() < 2:
                    skipped_reasons.append(f"{label}:one_class")
                    continue
                pipe = clone(make_pipeline(model, "binary_classification", params, random_state=seed).pipeline)
                pipe.fit(x_by_id.loc[train_l["row_id"].astype(str), cols], y_train)
                score = positive_scores(pipe, x_by_id.loc[valid_l["row_id"].astype(str), cols])
                pred = (score >= 0.5).astype(int)
                row = binary_metric_row(task, panel, model, 0, {}, 0, fold, y_valid, pred, score)
                row["label"] = label
                label_rows.append(row)
                metrics.append(track_metric_row("B3_PHASE_SOURCE_HELDOUT", row, source, valid_l))
                oof.extend(
                    oof_rows("B3_PHASE_SOURCE_HELDOUT", task, panel, model, fold, source, valid_l["row_id"], y_valid, score, "y_score", label)
                )
            if label_rows:
                macro = phase_macro_row(task, panel, model, 0, {}, 0, fold, label_rows, len(skipped_reasons))
                macro["labels_skipped_reason"] = ";".join(skipped_reasons)
                metrics.append(track_metric_row("B3_PHASE_SOURCE_HELDOUT", macro, source, valid))
            warning_rows.append(
                warning_audit_row("B3_PHASE_SOURCE_HELDOUT", task, panel, model, train, valid, source, source_col, label_rows)
            )
        except Exception as exc:
            failures.append(failure_row("B3_PHASE_SOURCE_HELDOUT", task, panel, model, source, exc))
    write_oof("B3_PHASE_SOURCE_HELDOUT", task, panel, model, oof)
    return {"metrics": metrics, "failures": failures, "splits": split_rows, "warnings": warning_rows}


def frozen_params(registry: dict[str, Any]) -> tuple[dict[str, Any], int]:
    payload = load_frozen_params(Path(registry["selected_best_params_path"]))
    params = payload["params"]
    seed = int(params.pop("_stability_seed", 0)) + 6100
    return params, seed


def group_values(release: pd.DataFrame, track: str) -> tuple[str, pd.Series]:
    if track == "B1_DOI_REFERENCE_HELDOUT":
        for col in ["doi", "DOI", "reference_id"]:
            if col in release.columns and release[col].notna().any():
                groups = release[col].astype(str).replace({"": np.nan, "nan": np.nan})
                if groups.nunique(dropna=True) >= 2:
                    return col, groups.fillna(release["source_file"].astype(str) + "::" + release["source_row_id"].astype(str))
        return "source_file+source_row_id", release["source_file"].astype(str) + "::" + release["source_row_id"].astype(str)
    return "element_set_signature", release["element_set_signature"].astype(str)


def group_splits(
    release: pd.DataFrame,
    groups: pd.Series,
    task: str,
    task_type: str,
    group_col: str,
    track: str,
) -> tuple[list[tuple[int, np.ndarray, np.ndarray, str]], list[dict[str, Any]], list[dict[str, Any]]]:
    n_groups = int(groups.nunique(dropna=True))
    n_splits = min(5, n_groups)
    split_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    if n_splits < 2:
        failures.append(failure_row(track, task, "", "", "all", ValueError("fewer than two groups")))
        return [], split_rows, failures
    y_dummy = np.zeros(len(release))
    splitter = GroupKFold(n_splits=n_splits)
    splits = []
    for fold, (train_idx, valid_idx) in enumerate(splitter.split(y_dummy, y_dummy, groups)):
        heldout = "|".join(sorted(groups.iloc[valid_idx].astype(str).unique())[:20])
        status = "ok"
        if task_type != "regression":
            y_valid = pd.to_numeric(release.iloc[valid_idx]["label"], errors="coerce")
            y_train = pd.to_numeric(release.iloc[train_idx]["label"], errors="coerce")
            if y_train.nunique() < 2 or y_valid.nunique() < 2:
                status = "warning_one_class"
        split_rows.append(
            split_summary_row(
                track,
                task,
                fold,
                group_col,
                heldout,
                len(train_idx),
                len(valid_idx),
                status,
                n_splits,
                n_groups,
            )
        )
        splits.append((fold, train_idx, valid_idx, heldout))
    return splits, split_rows, failures


def split_summary_row(
    track: str,
    task: str,
    fold: int,
    group_column: str,
    heldout_group: str,
    train_rows: int,
    valid_rows: int,
    status: str,
    n_splits: int | None = None,
    n_groups: int | None = None,
) -> dict[str, Any]:
    return {
        "track": track,
        "task": task,
        "fold": fold,
        "group_column": group_column,
        "heldout_group_or_source": heldout_group,
        "train_rows": train_rows,
        "valid_rows": valid_rows,
        "n_splits": n_splits,
        "n_groups": n_groups,
        "status": status,
    }


def track_metric_row(track: str, row: dict[str, Any], heldout_group: str, valid: pd.DataFrame) -> dict[str, Any]:
    out = dict(row)
    out["track"] = track
    out["heldout_group_or_source"] = heldout_group
    out["valid_row_count"] = len(valid)
    out["track_b"] = "yes"
    out["development_only"] = "no"
    return out


def oof_rows(track, task, panel, model, fold, group, ids, y, values, col, label="") -> list[dict[str, Any]]:
    return [
        {
            "track": track,
            "task": task,
            "panel": panel,
            "model": model,
            "fold": int(fold),
            "heldout_group_or_source": group,
            "label": label,
            "release_row_id": rid,
            "y_true": yy,
            col: vv,
            "split_role": "valid",
            "track_b": "yes",
            "tuning_used": "no",
        }
        for rid, yy, vv in zip(ids.astype(str), y, values)
    ]


def write_oof(track: str, task: str, panel: str, model: str, rows: list[dict[str, Any]]) -> None:
    if rows:
        pd.DataFrame(rows).to_csv(OOF_DIR / f"{track}__{task}__{panel}__{model}.csv", index=False)


def failure_row(track: str, task: str, panel: str, model: str, fold, exc: Exception) -> dict[str, Any]:
    return {
        "track": track,
        "task": task,
        "panel": panel,
        "model": model,
        "fold_or_source": fold,
        "error_type": type(exc).__name__,
        "error_message": str(exc),
    }


def warning_audit_row(
    track: str,
    task: str,
    panel: str,
    model: str,
    train: pd.DataFrame,
    valid: pd.DataFrame,
    heldout: str,
    group_col: str,
    fold_metrics: list[dict[str, Any]],
) -> dict[str, Any]:
    train_ids = set(train["row_id"].astype(str))
    valid_ids = set(valid["row_id"].astype(str))
    group_overlap = bool(set(train[group_col].astype(str)) & set(valid[group_col].astype(str))) if group_col in train else False
    feature_flags = active_feature_flags(task)
    metric_df = pd.DataFrame(fold_metrics)
    primary, secondary = primary_secondary(task)
    primary_values = metric_series(metric_df, task, primary)
    secondary_values = metric_series(metric_df, task, secondary)
    suspicious = suspicious_high(task, primary, primary_values, secondary, secondary_values) if not metric_df.empty else False
    fail = bool(train_ids & valid_ids) or group_overlap or feature_flags["forbidden_active_feature"] == "yes" or feature_flags["target_leakage_active_feature"] == "yes"
    return {
        "track": track,
        "task": task,
        "panel": panel,
        "model": model,
        "heldout_group_or_source": heldout,
        "exact_row_leakage": "yes" if train_ids & valid_ids else "no",
        "train_valid_row_id_overlap": "yes" if train_ids & valid_ids else "no",
        "forbidden_active_feature": feature_flags["forbidden_active_feature"],
        "target_leakage_active_feature": feature_flags["target_leakage_active_feature"],
        "raw_dataset_used": "no",
        "X_all_active_used": "yes",
        "tuning_used": "no",
        "resampling_used": "no",
        "frozen_params_used": "yes",
        "group_overlap": "yes" if group_overlap else "no",
        "suspicious_high_metric_warning": "yes" if suspicious else "no",
        "audit_status": "fail" if fail else "pass",
    }


def metric_series(metric_df: pd.DataFrame, task: str, metric: str) -> pd.Series:
    if metric_df.empty:
        return pd.Series(dtype=float)
    if task == PHASE_TASK and metric == "macro_PR_AUC" and "PR_AUC" in metric_df:
        rows = metric_df[metric_df.get("label", "").eq("macro_valid_labels")]
        return pd.to_numeric(rows.get("PR_AUC", pd.Series(dtype=float)), errors="coerce").dropna()
    if task == PHASE_TASK and metric == "macro_ROC_AUC" and "ROC_AUC" in metric_df:
        rows = metric_df[metric_df.get("label", "").eq("macro_valid_labels")]
        return pd.to_numeric(rows.get("ROC_AUC", pd.Series(dtype=float)), errors="coerce").dropna()
    if metric in metric_df:
        return pd.to_numeric(metric_df[metric], errors="coerce").dropna()
    return pd.Series(dtype=float)


def pipeline_audit_row(track: str, row: dict[str, Any]) -> dict[str, Any]:
    model = row["selected_model"]
    return {
        "track": track,
        "task": row["task"],
        "panel": row["selected_panel"],
        "model": model,
        "pipeline_steps": "imputer|scaler|model" if model in LINEAR_OR_SVM else "imputer|model",
        "imputer_inside_pipeline": "yes",
        "scaler_inside_pipeline": "yes" if model in LINEAR_OR_SVM else "not_applicable",
        "feature_selection_used": "no",
        "hyperparameter_tuning_used": "no",
        "raw_dataset_used": "no",
        "X_all_active_used": "yes",
        "frozen_params_used": "yes",
        "resampling_used": "no",
        "track_b": "yes",
    }


def build_task_summary(metrics: pd.DataFrame, failures: pd.DataFrame) -> pd.DataFrame:
    rows = []
    if metrics.empty:
        return pd.DataFrame()
    for (track, task, panel, model), group in metrics.groupby(["track", "task", "panel", "model"]):
        primary, secondary = primary_secondary(task)
        if task == PHASE_TASK:
            macro = group[group["label"].eq("macro_valid_labels")]
            p = pd.to_numeric(macro["PR_AUC"], errors="coerce").dropna()
            s = pd.to_numeric(macro["ROC_AUC"], errors="coerce").dropna()
            primary = "macro_PR_AUC"
            secondary = "macro_ROC_AUC"
        else:
            p = pd.to_numeric(group[primary], errors="coerce").dropna()
            s = pd.to_numeric(group[secondary], errors="coerce").dropna()
        fail_count = len(failures[(failures["track"].eq(track)) & (failures["task"].eq(task))])
        flags = []
        if suspicious_high(task, primary, p, secondary, s):
            flags.append("suspicious_high_metric")
        if fail_count:
            flags.append("skipped_or_failed_folds")
        rows.append(
            {
                "track": track,
                "task": task,
                "model": model,
                "panel": panel,
                "primary_metric_name": primary,
                "primary_metric_mean": float(p.mean()) if not p.empty else np.nan,
                "primary_metric_std": float(p.std(ddof=0)) if len(p) > 1 else 0.0,
                "secondary_metric_name": secondary,
                "secondary_metric_mean": float(s.mean()) if not s.empty else np.nan,
                "n_folds_or_sources": int(group["fold"].nunique()),
                "skipped_folds": fail_count,
                "warning_flags": ";".join(flags),
            }
        )
    return pd.DataFrame(rows)


def build_track_a_comparison(track_b: pd.DataFrame) -> pd.DataFrame:
    track_a = pd.read_csv(REPORTS / "final_benchmark_task_summary.csv")
    rows = []
    for row in track_b.to_dict(orient="records"):
        a = track_a[track_a["task"].eq(row["task"])]
        if a.empty:
            continue
        arow = a.iloc[0]
        a_metric = float(arow["primary_metric_mean"])
        b_metric = float(row["primary_metric_mean"])
        drop = a_metric - b_metric if pd.notna(b_metric) else np.nan
        rel = (drop / abs(a_metric) * 100.0) if pd.notna(drop) and a_metric else np.nan
        level = robustness_level(row["task"], drop, b_metric)
        rows.append(
            {
                "track": row["track"],
                "task": row["task"],
                "track_a_primary_metric_name": arow["primary_metric_name"],
                "track_a_primary_metric_mean": a_metric,
                "track_b_primary_metric_name": row["primary_metric_name"],
                "track_b_primary_metric_mean": b_metric,
                "absolute_drop": drop,
                "relative_drop_percent": rel,
                "robustness_level": level,
                "interpretation_note": TRACKS.get(row["track"], "robustness diagnostic"),
            }
        )
    return pd.DataFrame(rows)


def robustness_level(task: str, drop: float, b_metric: float) -> str:
    if pd.isna(drop):
        return "not_applicable"
    if TASK_TYPES.get(task) == "regression" and b_metric < 0:
        return "severe_drop"
    if drop <= 0.05:
        return "stable"
    if drop <= 0.15:
        return "moderate_drop"
    return "severe_drop"


def build_paper_table(comparison: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for task, group in comparison.groupby("task"):
        values = {row["track"]: row for row in group.to_dict(orient="records")}
        interp = "; ".join(sorted(set(group["robustness_level"].astype(str))))
        rows.append(
            {
                "task": task,
                "Track A primary metric": values.get("B1_DOI_REFERENCE_HELDOUT", group.iloc[0].to_dict()).get("track_a_primary_metric_mean"),
                "B1 DOI-held-out primary metric": values.get("B1_DOI_REFERENCE_HELDOUT", {}).get("track_b_primary_metric_mean", np.nan),
                "B2 family-held-out primary metric": values.get("B2_ALLOY_FAMILY_HELDOUT", {}).get("track_b_primary_metric_mean", np.nan),
                "B3 source-held-out primary metric": values.get("B3_PHASE_SOURCE_HELDOUT", {}).get("track_b_primary_metric_mean", np.nan),
                "robustness interpretation": interp,
                "caveat": "Track B is robustness stress testing only, not the main benchmark.",
            }
        )
    return pd.DataFrame(rows)
