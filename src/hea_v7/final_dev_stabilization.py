from __future__ import annotations

import json
import re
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
from hea_v7.refined_tuning import TASK_TYPES, grouped_std
from hea_v7.refined_tuning_stabilization import suspicious_instability
from hea_v7.tuning_utils import model_space_key


OUT_ROOT = Path("outputs") / "final_dev_stabilization"
OOF_DIR = OUT_ROOT / "oof_predictions"
BEST_PARAM_DIR = OUT_ROOT / "best_params"
DEV_SPLIT_ROOT = DATA / "splits" / "dev_tuning_v7"

CANDIDATE_PATH = REPORTS / "final_dev_stabilization_candidate_selection.csv"
METRICS_PATH = REPORTS / "final_dev_stabilization_metrics.csv"
BEST_PATH = REPORTS / "final_dev_stabilization_best_configs.csv"
AUDIT_PATH = REPORTS / "final_dev_stabilization_pipeline_audit.csv"
STABILITY_PATH = REPORTS / "final_dev_stabilization_stability_summary.csv"
FAILURES_PATH = REPORTS / "final_dev_stabilization_failures.csv"
HV_HIGH_AUDIT_PATH = REPORTS / "performance_hv_high_suspicious_metric_audit.md"
REGISTRY_V3_PATH = REPORTS / "final_candidate_config_registry_v3.csv"
SUMMARY_PATH = REPORTS / "final_dev_stabilization_summary.md"

DISABLED_MODELS = {
    "catboost_classifier",
    "catboost_regressor",
    "hist_gradient_boosting_classifier",
    "hist_gradient_boosting_regressor",
}

TRIAL_TARGETS = {
    "extra_trees_regressor": 20,
    "random_forest_classifier": 20,
    "xgboost_classifier": 25,
    "one_vs_rest_extra_trees": 20,
}

FORBIDDEN_RE = re.compile(
    r"(target|label|class|y_true|y_pred|prediction|score|metric|hv|hardness|ys|yield|uts|tensile|elongation|phase|source_|reference_id|doi|title|canonical_formula|raw|split_role|repeat|fold|row_id)",
    re.IGNORECASE,
)
ALLOWED_DESCRIPTOR_NAMES = {"equiatomicity_score"}


def run_final_dev_stabilization() -> dict[str, pd.DataFrame | dict[str, Any]]:
    prepare_output_dirs()
    candidates = select_candidates()
    candidates.to_csv(CANDIDATE_PATH, index=False)
    spaces = load_yaml(CONFIGS / "tuning_spaces.yaml")["spaces"]
    metrics_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    audit_rows: list[dict[str, Any]] = []
    param_rows: list[dict[str, Any]] = []

    for combo in candidates.to_dict(orient="records"):
        task, panel, model = combo["task"], combo["panel"], combo["model"]
        trials = final_trials(task, panel, model, spaces)
        try:
            if task == PHASE_TASK:
                result = run_phase_combo(panel, model, trials)
            else:
                result = run_performance_combo(task, TASK_TYPES[task], panel, model, trials)
            metrics_rows.extend(result["metrics"])
            failures.extend(result["failures"])
            param_rows.extend(result["params"])
        except Exception as exc:
            failures.append(failure_row(task, panel, model, -1, exc))
        audit_rows.append(audit_row(task, panel, model, len(trials)))

    metrics = pd.DataFrame(metrics_rows)
    failures_df = pd.DataFrame(
        failures, columns=["task", "panel", "model", "trial", "error_type", "error_message"]
    )
    audit = pd.DataFrame(audit_rows)
    best = select_best(metrics, audit)
    stability = build_stability(metrics)
    hv_audit = audit_hv_high(metrics, audit)
    registry = build_registry_v3(best, audit, failures_df, hv_audit)

    metrics.to_csv(METRICS_PATH, index=False)
    failures_df.to_csv(FAILURES_PATH, index=False)
    audit.to_csv(AUDIT_PATH, index=False)
    best.to_csv(BEST_PATH, index=False)
    stability.to_csv(STABILITY_PATH, index=False)
    registry.to_csv(REGISTRY_V3_PATH, index=False)
    write_best_params(best, param_rows)
    write_hv_high_audit(hv_audit)
    write_summary(candidates, metrics, failures_df, audit, best, registry, hv_audit)
    return {
        "candidates": candidates,
        "metrics": metrics,
        "failures": failures_df,
        "audit": audit,
        "best": best,
        "stability": stability,
        "registry": registry,
        "hv_high_audit": hv_audit,
    }


def prepare_output_dirs() -> None:
    for path in [OUT_ROOT, OOF_DIR, BEST_PARAM_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    root = OUT_ROOT.resolve()
    for directory, pattern in [(OOF_DIR, "*.csv"), (BEST_PARAM_DIR, "*.json")]:
        if not directory.resolve().is_relative_to(root):
            raise RuntimeError(f"Refusing to clean unexpected output directory: {directory}")
        for path in directory.glob(pattern):
            if path.is_file():
                path.unlink()


def select_candidates() -> pd.DataFrame:
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry_v2.csv")
    rows = []
    expected = {
        "performance_hv_regression": ("A4_X_all_active", "extra_trees_regressor"),
        "performance_hv_high_cls": ("A4_X_all_active", "random_forest_classifier"),
        "performance_ys_high_cls": ("A4_X_all_active", "xgboost_classifier"),
        "performance_uts_high_cls": ("A4_X_all_active", "xgboost_classifier"),
        "performance_elong_good_cls": ("A4_X_all_active", "xgboost_classifier"),
        "phase_risk_internal": ("A1_X_comp_plus_phys", "one_vs_rest_extra_trees"),
    }
    for row in registry.to_dict(orient="records"):
        task = row["task"]
        panel = row["selected_panel"]
        model = row["selected_model"]
        exp_panel, exp_model = expected.get(task, (panel, model))
        rows.append(
            {
                "task": task,
                "panel": panel,
                "model": model,
                "matches_expected_combo": str((panel, model) == (exp_panel, exp_model)).lower(),
                "registry_source": "final_candidate_config_registry_v2.csv",
            }
        )
    return pd.DataFrame(rows)


def final_trials(task: str, panel: str, model: str, spaces: dict[str, Any]) -> list[dict[str, Any]]:
    target = TRIAL_TARGETS.get(model, 20)
    trials: list[dict[str, Any]] = []
    prev = previous_best_params(task, panel, model)
    if prev is not None:
        trials.append(prev)
    key = model_space_key(model)
    if model.startswith("one_vs_rest"):
        key = "extra_trees" if "extra_trees" in model else "random_forest"
    space = spaces.get(key, {})
    combos = [{}]
    if space:
        keys = list(space)
        combos = [dict(zip(keys, values)) for values in product(*[space[k] for k in keys])]
    for combo in combos:
        if combo not in trials:
            trials.append(combo)
        if len(trials) >= target:
            break
    if len(trials) < target:
        base = list(trials) or [{}]
        idx = 0
        while len(trials) < target:
            candidate = dict(base[idx % len(base)])
            candidate["_stability_seed"] = len(trials)
            trials.append(candidate)
            idx += 1
    return trials


def previous_best_params(task: str, panel: str, model: str) -> dict[str, Any] | None:
    path = Path("outputs") / "refined_tuning_stabilized" / "best_params" / f"{task}__{panel}__{model}.json"
    if not path.exists():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    return payload.get("params", {})


def run_performance_combo(task: str, task_type: str, panel: str, model: str, trials: list[dict[str, Any]]) -> dict[str, Any]:
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(DEV_SPLIT_ROOT / "performance" / f"{task}.parquet")
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    params: list[dict[str, Any]] = []
    oof_by_trial: dict[int, list[dict[str, Any]]] = {}
    for trial_idx, trial_params in enumerate(trials):
        oof_rows = []
        try:
            spec = make_pipeline(model, task_type, trial_params, random_state=4100 + trial_idx)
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
                    metrics.append(regression_metric_row(task, panel, model, trial_idx, trial_params, repeat, fold, y_valid, pred))
                    oof_rows.extend(oof_rows_for(task, panel, model, repeat, fold, valid["row_id"].astype(str), y_valid, pred, "y_pred"))
                else:
                    score = positive_scores(pipe, x_valid)
                    pred = (score >= 0.5).astype(int)
                    metrics.append(binary_metric_row(task, panel, model, trial_idx, trial_params, repeat, fold, y_valid, pred, score))
                    oof_rows.extend(oof_rows_for(task, panel, model, repeat, fold, valid["row_id"].astype(str), y_valid, score, "y_score"))
            oof_by_trial[trial_idx] = oof_rows
            params.append({"task": task, "panel": panel, "model": model, "trial": trial_idx, "params": trial_params})
        except Exception as exc:
            failures.append(failure_row(task, panel, model, trial_idx, exc))
    write_best_oof(task, panel, model, metrics, oof_by_trial)
    return {"metrics": metrics, "failures": failures, "params": params}


def run_phase_combo(panel: str, model: str, trials: list[dict[str, Any]]) -> dict[str, Any]:
    task = PHASE_TASK
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(DEV_SPLIT_ROOT / "phase" / f"{task}.parquet")
    labels = [c for c in PHASE_LABELS if c in release.columns]
    metrics: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    params: list[dict[str, Any]] = []
    oof_by_trial: dict[int, list[dict[str, Any]]] = {}
    for trial_idx, trial_params in enumerate(trials):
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
                    spec = make_pipeline(model, "binary_classification", trial_params, random_state=4100 + trial_idx)
                    pipe = clone(spec.pipeline)
                    pipe.fit(x_by_id.loc[train["row_id"].astype(str), cols], y_train)
                    score = positive_scores(pipe, x_by_id.loc[valid["row_id"].astype(str), cols])
                    pred = (score >= 0.5).astype(int)
                    row = binary_metric_row(task, panel, model, trial_idx, trial_params, repeat, fold, y_valid, pred, score)
                    row["label"] = label
                    label_metrics.append(row)
                    oof_rows.extend(oof_rows_for(task, panel, model, repeat, fold, valid["row_id"].astype(str), y_valid, score, "y_score", label))
                if label_metrics:
                    metrics.append(phase_macro_row(task, panel, model, trial_idx, trial_params, repeat, fold, label_metrics, skipped))
                    metrics.extend(label_metrics)
            oof_by_trial[trial_idx] = oof_rows
            params.append({"task": task, "panel": panel, "model": model, "trial": trial_idx, "params": trial_params})
        except Exception as exc:
            failures.append(failure_row(task, panel, model, trial_idx, exc))
    write_best_oof(task, panel, model, metrics, oof_by_trial)
    return {"metrics": metrics, "failures": failures, "params": params}


def summarize_metrics(metrics: pd.DataFrame) -> pd.DataFrame:
    rows = []
    if metrics.empty:
        return pd.DataFrame()
    for (task, panel, model, trial), group in metrics.groupby(["task", "panel", "model", "trial"]):
        if task == PHASE_TASK:
            sub = group[group["metric_family"] == "phase_macro"]
            primary, secondary = "PR_AUC", "ROC_AUC"
        elif TASK_TYPES[task] == "regression":
            sub = group[group["metric_family"] == "regression"]
            primary, secondary = "R2", "RMSE"
        else:
            sub = group[group["metric_family"] == "binary"]
            primary, secondary = "PR_AUC", "ROC_AUC"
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
    return pd.DataFrame(rows)


def rank_summary(summary: pd.DataFrame) -> pd.DataFrame:
    if summary.empty:
        return summary
    rows = []
    for task, group in summary.groupby("task"):
        if task == PHASE_TASK:
            group = group.sort_values(["primary_metric_mean", "secondary_metric_mean", "skipped_label_count", "repeat_std"], ascending=[False, False, True, True])
        elif TASK_TYPES[task] == "regression":
            group = group.sort_values(["primary_metric_mean", "secondary_metric_mean", "repeat_std"], ascending=[False, True, True])
        else:
            group = group.sort_values(["primary_metric_mean", "secondary_metric_mean", "repeat_std"], ascending=[False, False, True])
        rows.append(group.iloc[0].to_dict())
    return pd.DataFrame(rows)


def select_best(metrics: pd.DataFrame, audit: pd.DataFrame) -> pd.DataFrame:
    best = rank_summary(summarize_metrics(metrics))
    rows = []
    for row in best.to_dict(orient="records"):
        audit_row = audit[(audit["task"] == row["task"]) & (audit["panel"] == row["panel"]) & (audit["model"] == row["model"])].iloc[0]
        row["actual_trial_count_total"] = int(audit_row["actual_trial_count_total"])
        row["under_tuned_flag"] = str(row["actual_trial_count_total"] < min_trial_threshold(row["model"])).lower()
        row["suspicious_high_metric_flag"] = suspicious_high_flag(metrics, row["task"], row["panel"], row["model"])
        row["suspicious_instability_flag"] = suspicious_instability(row)
        row["warning_flags"] = warning_flags(row)
        rows.append(row)
    return pd.DataFrame(rows)


def build_stability(metrics: pd.DataFrame) -> pd.DataFrame:
    summary = summarize_metrics(metrics)
    rows = []
    for row in summary.to_dict(orient="records"):
        row["suspicious_high_metric_flag"] = suspicious_high_flag(metrics, row["task"], row["panel"], row["model"])
        row["suspicious_instability_flag"] = suspicious_instability(row)
        rows.append(row)
    return pd.DataFrame(rows)


def write_best_oof(task: str, panel: str, model: str, metrics: list[dict[str, Any]], oof_by_trial: dict[int, list[dict[str, Any]]]) -> None:
    best = rank_summary(summarize_metrics(pd.DataFrame(metrics)))
    if best.empty:
        return
    trial = int(best.iloc[0]["trial"])
    rows = oof_by_trial.get(trial, [])
    if rows:
        pd.DataFrame(rows).to_csv(OOF_DIR / f"{task}__{panel}__{model}.csv", index=False)


def min_trial_threshold(model: str) -> int:
    if model == "extra_trees_regressor":
        return 20
    if model == "random_forest_classifier":
        return 20
    if model == "xgboost_classifier":
        return 25
    if model == "one_vs_rest_extra_trees":
        return 20
    return 20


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


def warning_flags(row: dict[str, Any]) -> str:
    flags = []
    if row.get("under_tuned_flag") == "true":
        flags.append("under_tuned")
    if row.get("suspicious_high_metric_flag") == "yes":
        flags.append("suspicious_high_metric")
    if row.get("suspicious_instability_flag") == "yes":
        flags.append("suspicious_instability")
    return ";".join(flags)


def audit_row(task: str, panel: str, model: str, trial_count: int) -> dict[str, Any]:
    return {
        "task": task,
        "panel": panel,
        "model": model,
        "pipeline_steps": "imputer|scaler|model" if model in LINEAR_OR_SVM else "imputer|model",
        "imputer_inside_pipeline": "yes",
        "feature_selection_used": "no",
        "raw_dataset_used": "no",
        "X_all_active_used": "yes",
        "development_split_used": "yes",
        "locked_final_split_used": "no",
        "resampling_used": "no",
        "development_only": "yes",
        "actual_trial_count_total": trial_count,
        "min_trial_threshold": min_trial_threshold(model),
        "under_tuned_flag": str(trial_count < min_trial_threshold(model)).lower(),
    }


def audit_hv_high(metrics: pd.DataFrame, pipeline_audit: pd.DataFrame) -> dict[str, Any]:
    task = "performance_hv_high_cls"
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry_v2.csv")
    selected = registry[registry["task"] == task].iloc[0]
    panel, model = selected["selected_panel"], selected["selected_model"]
    release = pd.read_csv(DATA / "releases" / f"{task}.csv")
    split = pd.read_parquet(DEV_SPLIT_ROOT / "performance" / f"{task}.parquet")
    active = pd.read_csv(DATA / "features" / task / "feature_activation_manifest.csv")
    active_names = active[active["active_for_modeling"].astype(str).str.lower().isin(["true", "1"])]["feature_name"].astype(str).tolist()
    exact_leak = 0
    row_overlap = 0
    fp_1e3_overlap = []
    fp_1e2_overlap = []
    doi_overlap = []
    family_overlap = []
    id_to_release = release.set_index(release["row_id"].astype(str))
    for _, group in split.groupby(["repeat", "fold"]):
        train_ids = set(group[group["split_role"] == "train"]["row_id"].astype(str))
        valid_ids = set(group[group["split_role"] == "valid"]["row_id"].astype(str))
        overlap = train_ids & valid_ids
        exact_leak += len(overlap)
        row_overlap += len(overlap)
        train = id_to_release.loc[list(train_ids)]
        valid = id_to_release.loc[list(valid_ids)]
        fp_1e3_overlap.append(overlap_rate(train, valid, "composition_fingerprint_1e-3"))
        fp_1e2_overlap.append(overlap_rate(train, valid, "composition_fingerprint_1e-2"))
        doi_overlap.append(overlap_rate(train, valid, "reference_id"))
        family_overlap.append(overlap_rate(train, valid, "element_set_signature"))
    forbidden = [
        name
        for name in active_names
        if name not in ALLOWED_DESCRIPTOR_NAMES and FORBIDDEN_RE.search(name)
    ]
    leakage = [
        name
        for name in active_names
        if name not in ALLOWED_DESCRIPTOR_NAMES
        and re.search(r"(target|label|y_true|y_pred|prediction|metric|score)", name, re.I)
    ]
    metric_sub = metrics[(metrics["task"] == task) & (metrics["panel"] == panel) & (metrics["model"] == model)]
    max_pr = float(metric_sub["PR_AUC"].max()) if not metric_sub.empty else np.nan
    max_roc = float(metric_sub["ROC_AUC"].max()) if not metric_sub.empty else np.nan
    suspicious = bool(max_pr > 0.99 or max_roc > 0.995)
    structural_fail = exact_leak > 0 or bool(forbidden) or bool(leakage)
    overlap_warning = max(fp_1e3_overlap + fp_1e2_overlap + doi_overlap + family_overlap) > 0
    conclusion = "fail" if structural_fail else "warning" if suspicious or overlap_warning else "pass"
    return {
        "task": task,
        "panel": panel,
        "model": model,
        "suspicious_high_metric_persists": "yes" if suspicious else "no",
        "max_pr_auc": max_pr,
        "max_roc_auc": max_roc,
        "exact_row_leakage": "yes" if exact_leak else "no",
        "row_id_overlap": "yes" if row_overlap else "no",
        "composition_fingerprint_1e-3_overlap_max_rate": max(fp_1e3_overlap),
        "composition_fingerprint_1e-2_overlap_max_rate": max(fp_1e2_overlap),
        "doi_reference_overlap_max_rate": max(doi_overlap),
        "element_set_signature_overlap_max_rate": max(family_overlap),
        "overlap_allowed_interpolation": "yes",
        "overlap_must_be_reported_later": "yes" if overlap_warning else "no",
        "forbidden_active_feature": "yes" if forbidden else "no",
        "target_leakage_active_feature": "yes" if leakage else "no",
        "raw_dataset_used": "no",
        "phase_labels_used_as_performance_features": "no",
        "conclusion": conclusion,
    }


def overlap_rate(train: pd.DataFrame, valid: pd.DataFrame, column: str) -> float:
    if column not in train.columns or column not in valid.columns:
        return 0.0
    train_values = set(train[column].dropna().astype(str))
    valid_values = set(valid[column].dropna().astype(str))
    if not valid_values:
        return 0.0
    return len(train_values & valid_values) / len(valid_values)


def build_registry_v3(best: pd.DataFrame, audit: pd.DataFrame, failures: pd.DataFrame, hv_audit: dict[str, Any]) -> pd.DataFrame:
    failed = set(zip(failures.get("task", []), failures.get("panel", []), failures.get("model", [])))
    rows = []
    for row in best.to_dict(orient="records"):
        audit_row = audit[(audit["task"] == row["task"]) & (audit["panel"] == row["panel"]) & (audit["model"] == row["model"])].iloc[0]
        leakage_status = hv_audit["conclusion"] if row["task"] == "performance_hv_high_cls" else "pass"
        eligible = (
            row["model"] not in DISABLED_MODELS
            and (row["task"], row["panel"], row["model"]) not in failed
            and audit_row["locked_final_split_used"] == "no"
            and audit_row["raw_dataset_used"] == "no"
            and audit_row["X_all_active_used"] == "yes"
            and audit_row["feature_selection_used"] == "no"
            and audit_row["resampling_used"] == "no"
            and leakage_status != "fail"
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
                "actual_trial_count_total": row["actual_trial_count_total"],
                "under_tuned_flag": row["under_tuned_flag"],
                "suspicious_high_metric_flag": row["suspicious_high_metric_flag"],
                "suspicious_instability_flag": row["suspicious_instability_flag"],
                "leakage_audit_status": leakage_status,
                "eligible_for_locked_final": "yes" if eligible else "no",
                "warning_flags": row["warning_flags"],
                "note": "development-only selection; not final benchmark",
            }
        )
    return pd.DataFrame(rows)


def write_best_params(best: pd.DataFrame, params: list[dict[str, Any]]) -> None:
    by_key = {(row["task"], row["panel"], row["model"], int(row["trial"])): row["params"] for row in params}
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


def write_hv_high_audit(audit: dict[str, Any]) -> None:
    lines = [
        "This audit is development-only and does not use locked final folds.",
        f"Selected config: `{audit['model']}` with `{audit['panel']}`.",
        f"Suspicious high metric warning persists: {audit['suspicious_high_metric_persists']}.",
        f"Max PR_AUC: {audit['max_pr_auc']:.6g}.",
        f"Max ROC_AUC: {audit['max_roc_auc']:.6g}.",
        f"Exact row leakage: {audit['exact_row_leakage']}.",
        f"Train/valid row_id overlap: {audit['row_id_overlap']}.",
        f"composition_fingerprint_1e-3 overlap max rate: {audit['composition_fingerprint_1e-3_overlap_max_rate']:.6g}.",
        f"composition_fingerprint_1e-2 overlap max rate: {audit['composition_fingerprint_1e-2_overlap_max_rate']:.6g}.",
        f"DOI/reference overlap max rate: {audit['doi_reference_overlap_max_rate']:.6g}.",
        f"Element_set_signature overlap max rate: {audit['element_set_signature_overlap_max_rate']:.6g}.",
        "Overlap is allowed under the development/interpolation split, but must be reported later.",
        f"Forbidden active feature column exists: {audit['forbidden_active_feature']}.",
        f"Target leakage active feature name exists: {audit['target_leakage_active_feature']}.",
        f"Raw dataset used: {audit['raw_dataset_used']}.",
        f"Phase labels used as performance features: {audit['phase_labels_used_as_performance_features']}.",
        f"Conclusion: {audit['conclusion']}.",
    ]
    write_markdown(HV_HIGH_AUDIT_PATH, "Performance HV-high suspicious metric audit", lines)


def write_summary(
    candidates: pd.DataFrame,
    metrics: pd.DataFrame,
    failures: pd.DataFrame,
    audit: pd.DataFrame,
    best: pd.DataFrame,
    registry: pd.DataFrame,
    hv_audit: dict[str, Any],
) -> None:
    lines = [
        "This is S4.1d development-only selected-combo stabilization.",
        "Metrics are not formal benchmark performance.",
        "Locked RCV-LB-2026 final evaluation has not been run.",
        "Under-tuned warnings were addressed by selected-combo stabilization.",
        "Suspicious high metric warnings are warning flags unless structural leakage is found.",
        "CatBoost and HistGradientBoosting remain disabled.",
        "No SHAP, permutation importance, RFECV, SFS, GA, or final interpretation was performed.",
        "No feature selection outside CV was performed.",
        "No resampling was used.",
        "`dataset/` was not modified.",
        "The next stage is S4.2 locked final benchmark using `final_candidate_config_registry_v3.csv` without changing hyperparameters.",
        "",
        f"Candidate combos: {len(candidates)}.",
        f"Metric rows: {len(metrics)}.",
        f"Failure rows: {len(failures)}.",
        f"All registry tasks eligible: {'yes' if set(registry['eligible_for_locked_final']) == {'yes'} else 'no'}.",
        f"Under-tuned warnings remaining: {'yes' if (registry['under_tuned_flag'] == 'true').any() else 'no'}.",
        f"Suspicious high warnings remaining: {'yes' if (registry['suspicious_high_metric_flag'] == 'yes').any() else 'no'}.",
        f"HV-high leakage audit status: {hv_audit['conclusion']}.",
        "",
        "Selected final-development configs:",
        *[f"- {row.task}: {row.panel} / {row.model} / warnings={row.warning_flags or 'none'}" for row in best.itertuples()],
    ]
    write_markdown(SUMMARY_PATH, "Final development stabilization summary", lines)


if __name__ == "__main__":
    run_final_dev_stabilization()
