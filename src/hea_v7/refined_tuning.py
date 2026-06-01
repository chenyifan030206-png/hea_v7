from __future__ import annotations

import json
from itertools import product
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import clone

from hea_v7.contracts import CONFIGS, DATA, REPORTS, load_yaml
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
from hea_v7.io import write_markdown
from hea_v7.phase_labels import PHASE_LABELS
from hea_v7.pipeline_factory import LINEAR_OR_SVM, make_pipeline
from hea_v7.tuning_failure_audit import model_family
from hea_v7.tuning_utils import model_space_key


OUT_ROOT = Path("outputs") / "refined_tuning"
OOF_DIR = OUT_ROOT / "oof_predictions"
BEST_PARAM_DIR = OUT_ROOT / "best_params"
DEV_SPLIT_ROOT = DATA / "splits" / "dev_tuning_v7"

DISABLED_MODELS = {
    "catboost_classifier",
    "catboost_regressor",
    "hist_gradient_boosting_classifier",
    "hist_gradient_boosting_regressor",
}

TASK_TYPES = {
    "performance_hv_regression": "regression",
    "performance_hv_high_cls": "binary_classification",
    "performance_ys_high_cls": "binary_classification",
    "performance_uts_high_cls": "binary_classification",
    "performance_elong_good_cls": "binary_classification",
    "phase_risk_internal": "phase_multilabel",
}

TRIAL_LIMITS = {
    "ridge": 6,
    "logistic_regression": 4,
    "elasticnet": 6,
    "random_forest": 4,
    "extra_trees": 4,
    "gradient_boosting": 4,
    "lightgbm": 4,
    "xgboost": 4,
    "svr_rbf": 4,
    "svc_rbf": 4,
    "phase_one_vs_rest": 3,
}


def run_refined_tuning() -> dict[str, pd.DataFrame]:
    prepare_output_dirs()
    spaces = load_yaml(CONFIGS / "tuning_spaces.yaml")["spaces"]
    candidates = select_refined_candidates()
    candidates.to_csv(REPORTS / "refined_tuning_candidate_selection.csv", index=False)

    metrics_rows: list[dict[str, Any]] = []
    audit_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    best_param_rows: list[dict[str, Any]] = []

    for combo in candidates.to_dict(orient="records"):
        task = combo["task"]
        panel = combo["panel"]
        model = combo["model"]
        trials = refined_parameter_trials(model, spaces)
        try:
            if TASK_TYPES[task] == "phase_multilabel":
                result = run_phase_combo(panel, model, trials)
            else:
                result = run_performance_combo(task, TASK_TYPES[task], panel, model, trials)
            metrics_rows.extend(result["metrics"])
            failures.extend(result["failures"])
            best_param_rows.extend(result["best_params"])
        except Exception as exc:
            failures.append(failure_row(task, panel, model, -1, exc))
        audit_rows.append(audit_row(task, panel, model, len(trials)))

    metrics = pd.DataFrame(metrics_rows)
    failures_df = pd.DataFrame(
        failures, columns=["task", "panel", "model", "trial", "error_type", "error_message"]
    )
    audit = pd.DataFrame(audit_rows)
    best = select_best_configs(metrics)
    stability = stability_summary(metrics)
    registry = final_candidate_registry(best)

    metrics.to_csv(REPORTS / "refined_tuning_metrics.csv", index=False)
    failures_df.to_csv(REPORTS / "refined_tuning_failures.csv", index=False)
    audit.to_csv(REPORTS / "refined_tuning_pipeline_audit.csv", index=False)
    best.to_csv(REPORTS / "refined_tuning_best_configs.csv", index=False)
    stability.to_csv(REPORTS / "refined_tuning_stability_summary.csv", index=False)
    registry.to_csv(REPORTS / "final_candidate_config_registry.csv", index=False)

    write_best_param_files(best, best_param_rows)
    write_summary(candidates, metrics, failures_df, audit, best, stability)
    return {
        "candidates": candidates,
        "metrics": metrics,
        "failures": failures_df,
        "audit": audit,
        "best": best,
        "stability": stability,
        "registry": registry,
    }


def prepare_output_dirs() -> None:
    for path in [OUT_ROOT, OOF_DIR, BEST_PARAM_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    for directory, pattern in [(OOF_DIR, "*.csv"), (BEST_PARAM_DIR, "*.json")]:
        resolved = directory.resolve()
        if not resolved.is_relative_to((Path.cwd() / "outputs" / "refined_tuning").resolve()):
            raise RuntimeError(f"Refusing to clean unexpected output directory: {directory}")
        for path in directory.glob(pattern):
            if path.is_file():
                path.unlink()


def select_refined_candidates() -> pd.DataFrame:
    metrics = pd.read_csv(REPORTS / "dev_tuning_metrics.csv")
    clean_best = pd.read_csv(REPORTS / "dev_tuning_clean_best_configs.csv")
    status = pd.read_csv(REPORTS / "dev_tuning_model_family_status.csv")
    eligible = set(
        status.loc[status["eligible_for_s4_1b_refined_tuning"] == "yes", "model_label"].astype(str)
    )
    rows = []
    for task in TASK_TYPES:
        ranked = rank_dev_combos(task, metrics[metrics["task"] == task], eligible)
        if ranked.empty:
            continue
        selected: list[dict[str, Any]] = []
        best_row = clean_best[clean_best["task"] == task]
        if not best_row.empty:
            selected.extend(
                ranked[
                    (ranked["panel"] == best_row.iloc[0]["top_panel"])
                    & (ranked["model"] == best_row.iloc[0]["top_model"])
                ].head(1).to_dict(orient="records")
            )
        for record in ranked.to_dict(orient="records"):
            if len({r["model"] for r in selected}) >= 3 and len({r["panel"] for r in selected}) >= 2:
                break
            if record["model"] in {r["model"] for r in selected} and record["panel"] in {
                r["panel"] for r in selected
            }:
                continue
            selected.append(record)
            if len(selected) >= 4:
                break
        if any(r["panel"] == "A4_X_all_active" for r in selected) and not any(
            r["panel"] in {"A0_X_comp", "A1_X_comp_plus_phys"} for r in selected
        ):
            contrast = ranked[ranked["panel"].isin(["A0_X_comp", "A1_X_comp_plus_phys"])].head(1)
            if not contrast.empty:
                selected.append(contrast.iloc[0].to_dict())
        for idx, record in enumerate(selected[:4], start=1):
            rows.append(
                {
                    "task": task,
                    "panel": record["panel"],
                    "model": record["model"],
                    "selection_rank": idx,
                    "primary_metric_mean": record["primary_metric_mean"],
                    "secondary_metric_mean": record["secondary_metric_mean"],
                    "source": "S4.1a_clean_metrics",
                    "disabled_models_excluded": "yes",
                }
            )
    out = pd.DataFrame(rows).drop_duplicates(["task", "panel", "model"])
    return out


def rank_dev_combos(task: str, df: pd.DataFrame, eligible: set[str]) -> pd.DataFrame:
    df = df[df["model"].isin(eligible)].copy()
    df = df[~df["model"].isin(DISABLED_MODELS)]
    if task == PHASE_TASK:
        metric_df = df[df["metric_family"] == "phase_macro"].copy()
        primary, secondary = "PR_AUC", "ROC_AUC"
        ascending = [False, False, True]
    elif TASK_TYPES[task] == "regression":
        metric_df = df[df["metric_family"] == "regression"].copy()
        primary, secondary = "R2", "RMSE"
        ascending = [False, True, True]
    else:
        metric_df = df[df["metric_family"] == "binary"].copy()
        primary, secondary = "PR_AUC", "ROC_AUC"
        ascending = [False, False, True]
    rows = []
    for (panel, model), group in metric_df.groupby(["panel", "model"]):
        p = pd.to_numeric(group[primary], errors="coerce").dropna()
        s = pd.to_numeric(group[secondary], errors="coerce").dropna()
        if p.empty:
            continue
        rows.append(
            {
                "panel": panel,
                "model": model,
                "primary_metric_mean": float(p.mean()),
                "primary_metric_std": float(p.std(ddof=0)) if len(p) > 1 else 0.0,
                "secondary_metric_mean": float(s.mean()) if not s.empty else np.nan,
            }
        )
    out = pd.DataFrame(rows)
    if out.empty:
        return out
    return out.sort_values(
        ["primary_metric_mean", "secondary_metric_mean", "primary_metric_std"],
        ascending=ascending,
        na_position="last",
    )


def refined_parameter_trials(model: str, spaces: dict[str, Any]) -> list[dict[str, Any]]:
    key = model_space_key(model)
    if model.startswith("one_vs_rest"):
        if "random_forest" in model:
            key = "random_forest"
        elif "extra_trees" in model:
            key = "extra_trees"
        else:
            key = "logistic_regression"
    space = spaces.get(key, {})
    if not space:
        return [{}]
    keys = list(space)
    values = [space[k] for k in keys]
    combos = [dict(zip(keys, combo)) for combo in product(*values)]
    limit_key = "phase_one_vs_rest" if model.startswith("one_vs_rest") else key
    limit = TRIAL_LIMITS.get(limit_key, 4)
    return combos[:limit]


def run_performance_combo(
    task: str, task_type: str, panel: str, model: str, trials: list[dict[str, Any]]
) -> dict[str, Any]:
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(DEV_SPLIT_ROOT / "performance" / f"{task}.parquet")
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    best_params: list[dict[str, Any]] = []
    all_oof_by_trial: dict[int, list[dict[str, Any]]] = {}
    for trial_idx, params in enumerate(trials):
        oof_rows = []
        try:
            spec = make_pipeline(model, task_type, params, random_state=2100 + trial_idx)
            for (repeat, fold), group in split.groupby(["repeat", "fold"]):
                train_ids = group[group["split_role"] == "train"]["row_id"].astype(str)
                valid_ids = group[group["split_role"] == "valid"]["row_id"].astype(str)
                train = release[release["row_id"].astype(str).isin(set(train_ids))]
                valid = release[release["row_id"].astype(str).isin(set(valid_ids))]
                x_train = x_by_id.loc[train["row_id"].astype(str), cols]
                x_valid = x_by_id.loc[valid["row_id"].astype(str), cols]
                y_train = pd.to_numeric(
                    train["target_value" if task_type == "regression" else "label"], errors="coerce"
                )
                y_valid = pd.to_numeric(
                    valid["target_value" if task_type == "regression" else "label"], errors="coerce"
                )
                if task_type != "regression":
                    y_train = y_train.astype(int)
                    y_valid = y_valid.astype(int)
                    if y_train.nunique() < 2:
                        continue
                pipe = clone(spec.pipeline)
                pipe.fit(x_train, y_train)
                if task_type == "regression":
                    pred = pipe.predict(x_valid)
                    metrics.append(
                        regression_metric_row(
                            task, panel, model, trial_idx, params, repeat, fold, y_valid, pred
                        )
                    )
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
                    metrics.append(
                        binary_metric_row(
                            task, panel, model, trial_idx, params, repeat, fold, y_valid, pred, score
                        )
                    )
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
            all_oof_by_trial[trial_idx] = oof_rows
            best_params.append({"task": task, "panel": panel, "model": model, "trial": trial_idx, "params": params})
        except Exception as exc:
            failures.append(failure_row(task, panel, model, trial_idx, exc))
    write_best_trial_oof(task, panel, model, metrics, all_oof_by_trial)
    return {"metrics": metrics, "failures": failures, "best_params": best_params}


def run_phase_combo(panel: str, model: str, trials: list[dict[str, Any]]) -> dict[str, Any]:
    task = PHASE_TASK
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(DEV_SPLIT_ROOT / "phase" / f"{task}.parquet")
    labels = [c for c in PHASE_LABELS if c in release.columns]
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    best_params: list[dict[str, Any]] = []
    all_oof_by_trial: dict[int, list[dict[str, Any]]] = {}
    for trial_idx, params in enumerate(trials):
        oof_rows = []
        try:
            for (repeat, fold), group in split.groupby(["repeat", "fold"]):
                train_ids = group[group["split_role"] == "train"]["row_id"].astype(str)
                valid_ids = group[group["split_role"] == "valid"]["row_id"].astype(str)
                label_metrics = []
                skipped = 0
                for label in labels:
                    train = release[release["row_id"].astype(str).isin(set(train_ids)) & release[label].notna()]
                    valid = release[release["row_id"].astype(str).isin(set(valid_ids)) & release[label].notna()]
                    if train.empty or valid.empty:
                        skipped += 1
                        continue
                    y_train = pd.to_numeric(train[label], errors="coerce").astype(int)
                    y_valid = pd.to_numeric(valid[label], errors="coerce").astype(int)
                    if y_train.nunique() < 2 or y_valid.nunique() < 2:
                        skipped += 1
                        continue
                    spec = make_pipeline(model, "binary_classification", params, random_state=2100 + trial_idx)
                    pipe = clone(spec.pipeline)
                    pipe.fit(x_by_id.loc[train["row_id"].astype(str), cols], y_train)
                    score = positive_scores(pipe, x_by_id.loc[valid["row_id"].astype(str), cols])
                    pred = (score >= 0.5).astype(int)
                    row = binary_metric_row(task, panel, model, trial_idx, params, repeat, fold, y_valid, pred, score)
                    row["label"] = label
                    label_metrics.append(row)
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
                if label_metrics:
                    metrics.append(
                        phase_macro_row(task, panel, model, trial_idx, params, repeat, fold, label_metrics, skipped)
                    )
                    metrics.extend(label_metrics)
            all_oof_by_trial[trial_idx] = oof_rows
            best_params.append({"task": task, "panel": panel, "model": model, "trial": trial_idx, "params": params})
        except Exception as exc:
            failures.append(failure_row(task, panel, model, trial_idx, exc))
    write_best_trial_oof(task, panel, model, metrics, all_oof_by_trial)
    return {"metrics": metrics, "failures": failures, "best_params": best_params}


def write_best_trial_oof(
    task: str, panel: str, model: str, metrics: list[dict[str, Any]], all_oof_by_trial: dict[int, list[dict[str, Any]]]
) -> None:
    if not metrics:
        return
    summary = summarize_combo_metrics(pd.DataFrame(metrics))
    if summary.empty:
        return
    best_trial = int(summary.iloc[0]["trial"])
    rows = all_oof_by_trial.get(best_trial, [])
    if rows:
        pd.DataFrame(rows).to_csv(OOF_DIR / f"{task}__{panel}__{model}.csv", index=False)


def summarize_combo_metrics(metrics: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (task, panel, model, trial), group in metrics.groupby(["task", "panel", "model", "trial"]):
        if task == PHASE_TASK:
            sub = group[group["metric_family"] == "phase_macro"]
            primary, secondary = "PR_AUC", "ROC_AUC"
            ascending = [False, False, True]
        elif TASK_TYPES[task] == "regression":
            sub = group[group["metric_family"] == "regression"]
            primary, secondary = "R2", "RMSE"
            ascending = [False, True, True]
        else:
            sub = group[group["metric_family"] == "binary"]
            primary, secondary = "PR_AUC", "ROC_AUC"
            ascending = [False, False, True]
        values = pd.to_numeric(sub[primary], errors="coerce").dropna()
        secondary_values = pd.to_numeric(sub[secondary], errors="coerce").dropna()
        if values.empty:
            continue
        rows.append(
            {
                "task": task,
                "panel": panel,
                "model": model,
                "trial": trial,
                "primary_metric_mean": float(values.mean()),
                "primary_metric_std": float(values.std(ddof=0)) if len(values) > 1 else 0.0,
                "secondary_metric_mean": float(secondary_values.mean()) if not secondary_values.empty else np.nan,
                "repeat_std": grouped_std(sub, primary, "repeat"),
                "fold_std": grouped_std(sub, primary, "fold"),
                "skipped_label_count": float(sub.get("skipped_label_count", pd.Series([0])).mean()),
            }
        )
    out = pd.DataFrame(rows)
    if out.empty:
        return out
    first_task = out["task"].iloc[0]
    if first_task == PHASE_TASK:
        ascending = [False, False, True, True]
        sort_cols = ["primary_metric_mean", "secondary_metric_mean", "skipped_label_count", "repeat_std"]
    elif TASK_TYPES[first_task] == "regression":
        ascending = [False, True, True]
        sort_cols = ["primary_metric_mean", "secondary_metric_mean", "repeat_std"]
    else:
        ascending = [False, False, True]
        sort_cols = ["primary_metric_mean", "secondary_metric_mean", "repeat_std"]
    return out.sort_values(sort_cols, ascending=ascending, na_position="last")


def select_best_configs(metrics: pd.DataFrame) -> pd.DataFrame:
    summary = summarize_combo_metrics(metrics)
    if summary.empty:
        return pd.DataFrame()
    rows = []
    for task, group in summary.groupby("task"):
        ranked = group.copy()
        if task == PHASE_TASK:
            ranked = ranked.sort_values(
                ["primary_metric_mean", "secondary_metric_mean", "skipped_label_count", "repeat_std"],
                ascending=[False, False, True, True],
            )
        elif TASK_TYPES[task] == "regression":
            ranked = ranked.sort_values(
                ["primary_metric_mean", "secondary_metric_mean", "repeat_std"],
                ascending=[False, True, True],
            )
        else:
            ranked = ranked.sort_values(
                ["primary_metric_mean", "secondary_metric_mean", "repeat_std"],
                ascending=[False, False, True],
            )
        best = ranked.iloc[0].to_dict()
        best["warning_flags"] = warning_flags(task, best["primary_metric_mean"], best["secondary_metric_mean"], best["repeat_std"])
        rows.append(best)
    return pd.DataFrame(rows)


def stability_summary(metrics: pd.DataFrame) -> pd.DataFrame:
    summary = summarize_combo_metrics(metrics)
    if summary.empty:
        return pd.DataFrame()
    rows = []
    for record in summary.to_dict(orient="records"):
        task = record["task"]
        sub = metrics[
            (metrics["task"] == task)
            & (metrics["panel"] == record["panel"])
            & (metrics["model"] == record["model"])
            & (metrics["trial"] == record["trial"])
        ]
        metric = "R2" if TASK_TYPES[task] == "regression" else "PR_AUC"
        if task == PHASE_TASK:
            sub = sub[sub["metric_family"] == "phase_macro"]
        values = pd.to_numeric(sub[metric], errors="coerce").dropna()
        if values.empty:
            continue
        high = suspicious_high(task, metric, float(values.mean()), record["secondary_metric_mean"])
        spread = float(values.max() - values.min()) if len(values) else 0.0
        unstable = record["repeat_std"] > max(0.2, abs(record["primary_metric_mean"]) * 0.5) or spread > 0.5
        rows.append(
            {
                "task": task,
                "panel": record["panel"],
                "model": record["model"],
                "primary_metric_mean": record["primary_metric_mean"],
                "primary_metric_std": record["primary_metric_std"],
                "repeat_std": record["repeat_std"],
                "fold_std": record["fold_std"],
                "min_metric": float(values.min()),
                "max_metric": float(values.max()),
                "suspicious_high_metric_flag": "yes" if high else "no",
                "suspicious_instability_flag": "yes" if unstable else "no",
            }
        )
    return pd.DataFrame(rows)


def grouped_std(group: pd.DataFrame, metric_col: str, key: str) -> float:
    if key not in group.columns:
        return 0.0
    values = group.groupby(key)[metric_col].mean(numeric_only=True).dropna()
    return float(values.std(ddof=0)) if len(values) > 1 else 0.0


def suspicious_high(task: str, metric: str, primary: float, secondary: float) -> bool:
    if TASK_TYPES[task] == "regression":
        return metric == "R2" and primary > 0.95
    if task == PHASE_TASK:
        return primary > 0.99 or secondary > 0.995
    return primary > 0.99 or secondary > 0.995


def warning_flags(task: str, primary: float, secondary: float, repeat_std: float) -> str:
    flags = []
    if suspicious_high(task, "R2" if TASK_TYPES[task] == "regression" else "PR_AUC", primary, secondary):
        flags.append("suspicious_high_metric")
    if repeat_std > max(0.2, abs(primary) * 0.5):
        flags.append("suspicious_instability")
    return ";".join(flags)


def final_candidate_registry(best: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for row in best.to_dict(orient="records"):
        path = BEST_PARAM_DIR / f"{row['task']}__{row['panel']}__{row['model']}.json"
        rows.append(
            {
                "task": row["task"],
                "selected_panel": row["panel"],
                "selected_model": row["model"],
                "selected_best_params_path": path.as_posix(),
                "selected_primary_metric_dev_mean": row["primary_metric_mean"],
                "selected_primary_metric_dev_std": row["primary_metric_std"],
                "selected_secondary_metric_dev_mean": row["secondary_metric_mean"],
                "eligible_for_locked_final": "yes",
                "warning_flags": row.get("warning_flags", ""),
                "note": "development-only selection; not final benchmark",
            }
        )
    return pd.DataFrame(rows)


def write_best_param_files(best: pd.DataFrame, best_param_rows: list[dict[str, Any]]) -> None:
    by_key = {
        (row["task"], row["panel"], row["model"], int(row["trial"])): row["params"]
        for row in best_param_rows
    }
    for row in best.to_dict(orient="records"):
        key = (row["task"], row["panel"], row["model"], int(row["trial"]))
        payload = {
            "task": row["task"],
            "panel": row["panel"],
            "model": row["model"],
            "trial": int(row["trial"]),
            "params": by_key.get(key, {}),
            "development_only": "yes",
        }
        path = BEST_PARAM_DIR / f"{row['task']}__{row['panel']}__{row['model']}.json"
        path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def audit_row(task: str, panel: str, model: str, trial_count: int) -> dict[str, Any]:
    return {
        "task": task,
        "panel": panel,
        "model": model,
        "pipeline_steps": "imputer|scaler|model" if model in LINEAR_OR_SVM else "imputer|model",
        "imputer_inside_pipeline": "yes",
        "scaler_inside_pipeline": "yes" if model in LINEAR_OR_SVM else "not_applicable",
        "feature_selection_used": "no",
        "hyperparameter_tuning_used": "yes",
        "raw_dataset_used": "no",
        "X_all_active_used": "yes",
        "development_split_used": "yes",
        "locked_final_split_used": "no",
        "resampling_used": "no",
        "development_only": "yes",
        "trial_count": trial_count,
        "model_family": model_family(model),
    }


def write_summary(
    candidates: pd.DataFrame,
    metrics: pd.DataFrame,
    failures: pd.DataFrame,
    audit: pd.DataFrame,
    best: pd.DataFrame,
    stability: pd.DataFrame,
) -> None:
    metric_ranges = []
    for col in ["R2", "RMSE", "MAE", "Spearman", "PR_AUC", "ROC_AUC", "F1", "balanced_accuracy", "Brier_score"]:
        if col in metrics.columns and metrics[col].notna().any():
            metric_ranges.append(
                f"- {col}: min={metrics[col].min():.6g}, max={metrics[col].max():.6g}"
            )
    disabled_text = (
        "CatBoost and HistGradientBoosting are disabled because S4.1a failure audit found systematic "
        "sklearn tag compatibility and Windows PermissionError failures, respectively."
    )
    lines = [
        "This is S4.1b development-only refined tuning.",
        "These metrics are not formal benchmark performance.",
        "Locked RCV-LB-2026 final evaluation has not been run.",
        disabled_text,
        "No SHAP, permutation importance, RFECV, SFS, GA, or final interpretation was performed.",
        "No feature selection outside CV was performed.",
        "No resampling was used.",
        "`dataset/` was not modified.",
        "The next stage is S4.2 locked final benchmark using `final_candidate_config_registry.csv` without changing hyperparameters.",
        "",
        f"Candidate combos: {len(candidates)}",
        f"Metric rows: {len(metrics)}",
        f"Pipeline audit rows: {len(audit)}",
        f"Failure rows: {len(failures)}",
        "",
        "Metric ranges:",
        *metric_ranges,
        "",
        "Best configs:",
        *[
            f"- {row.task}: {row.panel} / {row.model} / primary_mean={row.primary_metric_mean:.6g}"
            for row in best.itertuples()
        ],
        "",
        "Warning flags:",
        f"- Suspicious high metric rows: {int((stability.get('suspicious_high_metric_flag', pd.Series(dtype=str)) == 'yes').sum())}",
        f"- Suspicious instability rows: {int((stability.get('suspicious_instability_flag', pd.Series(dtype=str)) == 'yes').sum())}",
    ]
    write_markdown(REPORTS / "refined_tuning_summary.md", "Refined development tuning summary", lines)


if __name__ == "__main__":
    run_refined_tuning()
