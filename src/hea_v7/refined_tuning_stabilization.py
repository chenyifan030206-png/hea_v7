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
from hea_v7.refined_tuning import (
    DEV_SPLIT_ROOT,
    DISABLED_MODELS,
    TASK_TYPES,
    grouped_std,
    refined_parameter_trials,
)
from hea_v7.refined_tuning_adequacy import expected_min_trials
from hea_v7.tuning_utils import model_space_key


OUT_ROOT = Path("outputs") / "refined_tuning_stabilized"
OOF_DIR = OUT_ROOT / "oof_predictions"
BEST_PARAM_DIR = OUT_ROOT / "best_params"

STABILIZED_CANDIDATES = REPORTS / "stabilized_refined_tuning_candidate_selection.csv"
STABILIZED_METRICS = REPORTS / "stabilized_refined_tuning_metrics.csv"
STABILIZED_BEST = REPORTS / "stabilized_refined_tuning_best_configs.csv"
STABILIZED_SUMMARY = REPORTS / "stabilized_refined_tuning_summary.md"
STABILIZED_FAILURES = REPORTS / "stabilized_refined_tuning_failures.csv"
STABILIZED_AUDIT = REPORTS / "stabilized_refined_tuning_pipeline_audit.csv"
STABILIZED_STABILITY = REPORTS / "stabilized_refined_tuning_stability_summary.csv"
REGISTRY_V2 = REPORTS / "final_candidate_config_registry_v2.csv"

STABILIZATION_LIMITS = {
    "ridge": 6,
    "logistic_regression": 6,
    "elasticnet": 6,
    "random_forest": 6,
    "extra_trees": 6,
    "gradient_boosting": 6,
    "lightgbm": 6,
    "xgboost": 6,
    "svr_rbf": 5,
    "svc_rbf": 5,
    "phase_one_vs_rest": 6,
}


def run_stabilization() -> dict[str, pd.DataFrame]:
    prepare_output_dirs()
    candidates = select_stabilization_candidates()
    candidates.to_csv(STABILIZED_CANDIDATES, index=False)
    spaces = load_yaml(CONFIGS / "tuning_spaces.yaml")["spaces"]
    metrics_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    audit_rows: list[dict[str, Any]] = []
    best_param_rows: list[dict[str, Any]] = []

    for combo in candidates.to_dict(orient="records"):
        task, panel, model = combo["task"], combo["panel"], combo["model"]
        trials = stabilization_trials(task, panel, model, spaces)
        try:
            if task == PHASE_TASK:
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
    best = select_best_configs(metrics, audit)
    stability = stability_summary(metrics)
    registry = final_registry_v2(best, audit, failures_df, stability)

    metrics.to_csv(STABILIZED_METRICS, index=False)
    failures_df.to_csv(STABILIZED_FAILURES, index=False)
    audit.to_csv(STABILIZED_AUDIT, index=False)
    best.to_csv(STABILIZED_BEST, index=False)
    stability.to_csv(STABILIZED_STABILITY, index=False)
    registry.to_csv(REGISTRY_V2, index=False)
    write_best_param_files(best, best_param_rows)
    write_summary(candidates, metrics, failures_df, audit, best, stability, registry)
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
        if not resolved.is_relative_to((Path.cwd() / "outputs" / "refined_tuning_stabilized").resolve()):
            raise RuntimeError(f"Refusing to clean unexpected output directory: {directory}")
        for path in directory.glob(pattern):
            if path.is_file():
                path.unlink()


def select_stabilization_candidates() -> pd.DataFrame:
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry.csv")
    refined_best = pd.read_csv(REPORTS / "refined_tuning_best_configs.csv")
    refined_candidates = pd.read_csv(REPORTS / "refined_tuning_candidate_selection.csv")
    clean_best = pd.read_csv(REPORTS / "dev_tuning_clean_best_configs.csv")
    rows = []
    for task in TASK_TYPES:
        selected: list[dict[str, Any]] = []
        reg = registry[registry["task"] == task]
        if not reg.empty:
            selected.append(
                {
                    "task": task,
                    "panel": reg.iloc[0]["selected_panel"],
                    "model": reg.iloc[0]["selected_model"],
                    "selection_reason": "S4.1b_selected_best",
                }
            )
        ranked = refined_best[refined_best["task"] == task].copy()
        cand = refined_candidates[refined_candidates["task"] == task].copy()
        merged = cand.merge(
            ranked[["task", "panel", "model"]],
            on=["task", "panel", "model"],
            how="left",
            indicator=True,
        )
        for record in cand.sort_values("selection_rank").to_dict(orient="records"):
            if len(selected) >= 2:
                break
            if is_duplicate(selected, record) or record["model"] in DISABLED_MODELS or "dummy" in record["model"]:
                continue
            selected.append(
                {
                    "task": task,
                    "panel": record["panel"],
                    "model": record["model"],
                    "selection_reason": "S4.1b_runner_up",
                }
            )
        coarse = clean_best[clean_best["task"] == task]
        if not coarse.empty and len(selected) < 3:
            record = {
                "task": task,
                "panel": coarse.iloc[0]["top_panel"],
                "model": coarse.iloc[0]["top_model"],
                "selection_reason": "S4.1a_clean_best",
            }
            if not is_duplicate(selected, record) and record["model"] not in DISABLED_MODELS and "dummy" not in record["model"]:
                selected.append(record)
        rows.extend(selected[:3])
    return pd.DataFrame(rows).drop_duplicates(["task", "panel", "model"])


def is_duplicate(selected: list[dict[str, Any]], record: dict[str, Any]) -> bool:
    return any(row["panel"] == record["panel"] and row["model"] == record["model"] for row in selected)


def stabilization_trials(task: str, panel: str, model: str, spaces: dict[str, Any]) -> list[dict[str, Any]]:
    trials = []
    previous = previous_best_params(task, panel, model)
    if previous is not None:
        trials.append(previous)
    key = model_space_key(model)
    if model.startswith("one_vs_rest"):
        key = "random_forest" if "random_forest" in model else "extra_trees" if "extra_trees" in model else "logistic_regression"
    space = spaces.get(key, {})
    if space:
        keys = list(space)
        combos = [dict(zip(keys, values)) for values in product(*[space[k] for k in keys])]
    else:
        combos = [{}]
    limit_key = "phase_one_vs_rest" if model.startswith("one_vs_rest") else key
    limit = STABILIZATION_LIMITS.get(limit_key, 6)
    for combo in combos:
        if combo not in trials:
            trials.append(combo)
        if len(trials) >= limit:
            break
    return trials


def previous_best_params(task: str, panel: str, model: str) -> dict[str, Any] | None:
    path = Path("outputs") / "refined_tuning" / "best_params" / f"{task}__{panel}__{model}.json"
    if not path.exists():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    return payload.get("params", {})


def run_performance_combo(
    task: str, task_type: str, panel: str, model: str, trials: list[dict[str, Any]]
) -> dict[str, Any]:
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(DEV_SPLIT_ROOT / "performance" / f"{task}.parquet")
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    best_params: list[dict[str, Any]] = []
    oof_by_trial: dict[int, list[dict[str, Any]]] = {}
    for trial_idx, params in enumerate(trials):
        oof_rows = []
        try:
            spec = make_pipeline(model, task_type, params, random_state=3100 + trial_idx)
            for (repeat, fold), group in split.groupby(["repeat", "fold"]):
                train_ids = group[group["split_role"] == "train"]["row_id"].astype(str)
                valid_ids = group[group["split_role"] == "valid"]["row_id"].astype(str)
                train = release[release["row_id"].astype(str).isin(set(train_ids))]
                valid = release[release["row_id"].astype(str).isin(set(valid_ids))]
                x_train = x_by_id.loc[train["row_id"].astype(str), cols]
                x_valid = x_by_id.loc[valid["row_id"].astype(str), cols]
                y_train = pd.to_numeric(train["target_value" if task_type == "regression" else "label"], errors="coerce")
                y_valid = pd.to_numeric(valid["target_value" if task_type == "regression" else "label"], errors="coerce")
                if task_type != "regression":
                    y_train = y_train.astype(int)
                    y_valid = y_valid.astype(int)
                    if y_train.nunique() < 2:
                        continue
                pipe = clone(spec.pipeline)
                pipe.fit(x_train, y_train)
                if task_type == "regression":
                    pred = pipe.predict(x_valid)
                    metrics.append(regression_metric_row(task, panel, model, trial_idx, params, repeat, fold, y_valid, pred))
                    oof_rows.extend(oof_rows_for(task, panel, model, repeat, fold, valid["row_id"].astype(str), y_valid, pred, "y_pred"))
                else:
                    score = positive_scores(pipe, x_valid)
                    pred = (score >= 0.5).astype(int)
                    metrics.append(binary_metric_row(task, panel, model, trial_idx, params, repeat, fold, y_valid, pred, score))
                    oof_rows.extend(oof_rows_for(task, panel, model, repeat, fold, valid["row_id"].astype(str), y_valid, score, "y_score"))
            oof_by_trial[trial_idx] = oof_rows
            best_params.append({"task": task, "panel": panel, "model": model, "trial": trial_idx, "params": params})
        except Exception as exc:
            failures.append(failure_row(task, panel, model, trial_idx, exc))
    write_best_trial_oof(task, panel, model, metrics, oof_by_trial)
    return {"metrics": metrics, "failures": failures, "best_params": best_params}


def run_phase_combo(panel: str, model: str, trials: list[dict[str, Any]]) -> dict[str, Any]:
    task = PHASE_TASK
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(DEV_SPLIT_ROOT / "phase" / f"{task}.parquet")
    labels = [c for c in PHASE_LABELS if c in release.columns]
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    best_params: list[dict[str, Any]] = []
    oof_by_trial: dict[int, list[dict[str, Any]]] = {}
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
                    spec = make_pipeline(model, "binary_classification", params, random_state=3100 + trial_idx)
                    pipe = clone(spec.pipeline)
                    pipe.fit(x_by_id.loc[train["row_id"].astype(str), cols], y_train)
                    score = positive_scores(pipe, x_by_id.loc[valid["row_id"].astype(str), cols])
                    pred = (score >= 0.5).astype(int)
                    row = binary_metric_row(task, panel, model, trial_idx, params, repeat, fold, y_valid, pred, score)
                    row["label"] = label
                    label_metrics.append(row)
                    oof_rows.extend(oof_rows_for(task, panel, model, repeat, fold, valid["row_id"].astype(str), y_valid, score, "y_score", label))
                if label_metrics:
                    metrics.append(phase_macro_row(task, panel, model, trial_idx, params, repeat, fold, label_metrics, skipped))
                    metrics.extend(label_metrics)
            oof_by_trial[trial_idx] = oof_rows
            best_params.append({"task": task, "panel": panel, "model": model, "trial": trial_idx, "params": params})
        except Exception as exc:
            failures.append(failure_row(task, panel, model, trial_idx, exc))
    write_best_trial_oof(task, panel, model, metrics, oof_by_trial)
    return {"metrics": metrics, "failures": failures, "best_params": best_params}


def write_best_trial_oof(task: str, panel: str, model: str, metrics: list[dict[str, Any]], oof_by_trial: dict[int, list[dict[str, Any]]]) -> None:
    summary = summarize_combo_metrics(pd.DataFrame(metrics))
    if summary.empty:
        return
    best_trial = int(summary.iloc[0]["trial"])
    rows = oof_by_trial.get(best_trial, [])
    if rows:
        pd.DataFrame(rows).to_csv(OOF_DIR / f"{task}__{panel}__{model}.csv", index=False)


def summarize_combo_metrics(metrics: pd.DataFrame) -> pd.DataFrame:
    rows = []
    if metrics.empty:
        return pd.DataFrame()
    for (task, panel, model, trial), group in metrics.groupby(["task", "panel", "model", "trial"]):
        if task == PHASE_TASK:
            sub = group[group["metric_family"] == "phase_macro"]
            primary, secondary = "PR_AUC", "ROC_AUC"
            sort_ascending = [False, False, True, True]
        elif TASK_TYPES[task] == "regression":
            sub = group[group["metric_family"] == "regression"]
            primary, secondary = "R2", "RMSE"
            sort_ascending = [False, True, True, True]
        else:
            sub = group[group["metric_family"] == "binary"]
            primary, secondary = "PR_AUC", "ROC_AUC"
            sort_ascending = [False, False, True, True]
        values = pd.to_numeric(sub[primary], errors="coerce").dropna()
        secondary_values = pd.to_numeric(sub[secondary], errors="coerce").dropna()
        if values.empty:
            continue
        rows.append(
            {
                "task": task,
                "panel": panel,
                "model": model,
                "trial": int(trial),
                "primary_metric_mean": float(values.mean()),
                "primary_metric_std": float(values.std(ddof=0)) if len(values) > 1 else 0.0,
                "secondary_metric_mean": float(secondary_values.mean()) if not secondary_values.empty else np.nan,
                "repeat_std": grouped_std(sub, primary, "repeat"),
                "fold_std": grouped_std(sub, primary, "fold"),
                "skipped_label_count": float(sub.get("skipped_label_count", pd.Series([0])).mean()),
                "min_metric": float(values.min()),
                "max_metric": float(values.max()),
            }
        )
    out = pd.DataFrame(rows)
    if out.empty:
        return out
    return out.sort_values(
        ["primary_metric_mean", "secondary_metric_mean", "skipped_label_count", "repeat_std"],
        ascending=sort_ascending,
        na_position="last",
    )


def select_best_configs(metrics: pd.DataFrame, audit: pd.DataFrame) -> pd.DataFrame:
    summary = summarize_combo_metrics(metrics)
    if summary.empty:
        return pd.DataFrame()
    rows = []
    for task, group in summary.groupby("task"):
        if task == PHASE_TASK:
            group = group.sort_values(["primary_metric_mean", "secondary_metric_mean", "skipped_label_count", "repeat_std"], ascending=[False, False, True, True])
        elif TASK_TYPES[task] == "regression":
            group = group.sort_values(["primary_metric_mean", "secondary_metric_mean", "repeat_std"], ascending=[False, True, True])
        else:
            group = group.sort_values(["primary_metric_mean", "secondary_metric_mean", "repeat_std"], ascending=[False, False, True])
        best = group.iloc[0].to_dict()
        best["actual_trial_count"] = int(audit[(audit["task"] == best["task"]) & (audit["panel"] == best["panel"]) & (audit["model"] == best["model"])]["actual_trial_count"].iloc[0])
        best["expected_min_trial_count"] = expected_min_trials(best["model"])
        best["under_tuned_flag"] = str(best["actual_trial_count"] < best["expected_min_trial_count"]).lower()
        best["suspicious_high_metric_flag"] = suspicious_high_flag(metrics, best["task"], best["panel"], best["model"])
        best["suspicious_instability_flag"] = suspicious_instability(best)
        best["warning_flags"] = warning_flags(best)
        rows.append(best)
    return pd.DataFrame(rows)


def stability_summary(metrics: pd.DataFrame) -> pd.DataFrame:
    summary = summarize_combo_metrics(metrics)
    if summary.empty:
        return pd.DataFrame()
    rows = []
    for record in summary.to_dict(orient="records"):
        record["suspicious_high_metric_flag"] = suspicious_high_flag(metrics, record["task"], record["panel"], record["model"])
        record["suspicious_instability_flag"] = suspicious_instability(record)
        rows.append(record)
    return pd.DataFrame(rows)


def suspicious_high_flag(metrics: pd.DataFrame, task: str, panel: str, model: str) -> str:
    sub = metrics[(metrics["task"] == task) & (metrics["panel"] == panel) & (metrics["model"] == model)]
    if task == PHASE_TASK:
        macro = sub[sub["metric_family"] == "phase_macro"]
        flag = (macro["PR_AUC"].max() > 0.99) or (macro["ROC_AUC"].max() > 0.995)
    elif TASK_TYPES[task] == "regression":
        flag = sub["R2"].max() > 0.95
    else:
        flag = (sub["PR_AUC"].max() > 0.99) or (sub["ROC_AUC"].max() > 0.995)
    return "yes" if bool(flag) else "no"


def suspicious_instability(record: dict[str, Any]) -> str:
    spread = float(record["max_metric"] - record["min_metric"])
    flag = float(record["repeat_std"]) > max(0.2, abs(float(record["primary_metric_mean"])) * 0.5) or spread > 0.5
    return "yes" if flag else "no"


def warning_flags(record: dict[str, Any]) -> str:
    flags = []
    if record.get("under_tuned_flag") == "true":
        flags.append("under_tuned")
    if record.get("suspicious_high_metric_flag") == "yes":
        flags.append("suspicious_high_metric")
    if record.get("suspicious_instability_flag") == "yes":
        flags.append("suspicious_instability")
    return ";".join(flags)


def final_registry_v2(best: pd.DataFrame, audit: pd.DataFrame, failures: pd.DataFrame, stability: pd.DataFrame) -> pd.DataFrame:
    rows = []
    failed = set(zip(failures.get("task", []), failures.get("panel", []), failures.get("model", [])))
    for row in best.to_dict(orient="records"):
        key = (row["task"], row["panel"], row["model"])
        audit_row = audit[(audit["task"] == row["task"]) & (audit["panel"] == row["panel"]) & (audit["model"] == row["model"])]
        eligible = (
            key not in failed
            and row["model"] not in DISABLED_MODELS
            and not audit_row.empty
            and audit_row.iloc[0]["locked_final_split_used"] == "no"
            and audit_row.iloc[0]["raw_dataset_used"] == "no"
            and audit_row.iloc[0]["X_all_active_used"] == "yes"
            and audit_row.iloc[0]["feature_selection_used"] == "no"
        )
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
                "actual_trial_count": row["actual_trial_count"],
                "under_tuned_flag": row["under_tuned_flag"],
                "suspicious_high_metric_flag": row["suspicious_high_metric_flag"],
                "suspicious_instability_flag": row["suspicious_instability_flag"],
                "eligible_for_locked_final": "yes" if eligible else "no",
                "warning_flags": row["warning_flags"],
                "note": "development-only selection; not final benchmark",
            }
        )
    return pd.DataFrame(rows)


def write_best_param_files(best: pd.DataFrame, best_param_rows: list[dict[str, Any]]) -> None:
    by_key = {(row["task"], row["panel"], row["model"], int(row["trial"])): row["params"] for row in best_param_rows}
    for row in best.to_dict(orient="records"):
        payload = {
            "task": row["task"],
            "panel": row["panel"],
            "model": row["model"],
            "trial": int(row["trial"]),
            "params": by_key.get((row["task"], row["panel"], row["model"], int(row["trial"])), {}),
            "development_only": "yes",
        }
        (BEST_PARAM_DIR / f"{row['task']}__{row['panel']}__{row['model']}.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def audit_row(task: str, panel: str, model: str, actual_trial_count: int) -> dict[str, Any]:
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
        "actual_trial_count": actual_trial_count,
        "expected_min_trial_count": expected_min_trials(model),
        "under_tuned_flag": str(actual_trial_count < expected_min_trials(model)).lower(),
    }


def write_summary(
    candidates: pd.DataFrame,
    metrics: pd.DataFrame,
    failures: pd.DataFrame,
    audit: pd.DataFrame,
    best: pd.DataFrame,
    stability: pd.DataFrame,
    registry: pd.DataFrame,
) -> None:
    lines = [
        "This is S4.1c development-only tuning stabilization.",
        "Metrics are not formal benchmark performance.",
        "Locked RCV-LB-2026 final evaluation has not been run.",
        "Suspicious high metric warnings are warning flags only.",
        "Under-tuned combos are flagged.",
        "CatBoost and HistGradientBoosting remain disabled due to S4.1a systematic API/permission failures.",
        "No SHAP, permutation importance, RFECV, SFS, GA, or final interpretation was performed.",
        "No feature selection outside CV was performed.",
        "No resampling was used.",
        "`dataset/` was not modified.",
        "The next stage is S4.2 locked final benchmark using `final_candidate_config_registry_v2.csv` without changing hyperparameters.",
        "",
        f"Candidate combos: {len(candidates)}.",
        f"Metric rows: {len(metrics)}.",
        f"Failure rows: {len(failures)}.",
        f"Under-tuned audited combos: {int((audit['under_tuned_flag'] == 'true').sum())}.",
        f"Registry entries eligible for locked final: {int((registry['eligible_for_locked_final'] == 'yes').sum())} / {len(registry)}.",
        f"Suspicious high metric rows: {int((stability['suspicious_high_metric_flag'] == 'yes').sum())}.",
        f"Suspicious instability rows: {int((stability['suspicious_instability_flag'] == 'yes').sum())}.",
        "",
        "Best stabilized configs:",
        *[f"- {row.task}: {row.panel} / {row.model} / warnings={row.warning_flags or 'none'}" for row in best.itertuples()],
    ]
    write_markdown(STABILIZED_SUMMARY, "Stabilized refined tuning summary", lines)


if __name__ == "__main__":
    run_stabilization()
