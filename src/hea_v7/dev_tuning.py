from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import (
    average_precision_score,
    balanced_accuracy_score,
    brier_score_loss,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    roc_auc_score,
)

from hea_v7.contracts import CONFIGS, DATA, REPORTS, load_yaml
from hea_v7.feature_ablation import load_feature_ablation
from hea_v7.io import write_markdown
from hea_v7.metric_registry import load_metric_registry
from hea_v7.model_registry import registered_models
from hea_v7.phase_labels import PHASE_LABELS
from hea_v7.pipeline_factory import DUMMY_MODELS, make_pipeline
from hea_v7.tuning_utils import greedy_multilabel_dev_splits, parameter_trials, stratified_dev_splits


DEV_ROOT = DATA / "splits" / "dev_tuning_v7"
OUT_ROOT = Path("outputs") / "dev_tuning"
OOF_DIR = OUT_ROOT / "oof_predictions"
BEST_PARAM_DIR = OUT_ROOT / "best_params"
PANELS = ["A0_X_comp", "A1_X_comp_plus_phys", "A4_X_all_active"]
EVAL_REPEATS = [0]
EVAL_FOLDS = [0]

PERF_TASKS = {
    "performance_hv_regression": "regression",
    "performance_hv_high_cls": "binary_classification",
    "performance_ys_high_cls": "binary_classification",
    "performance_uts_high_cls": "binary_classification",
    "performance_elong_good_cls": "binary_classification",
}
PHASE_TASK = "phase_risk_internal"


def run_dev_tuning_coarse() -> dict[str, pd.DataFrame]:
    DEV_ROOT.mkdir(parents=True, exist_ok=True)
    (DEV_ROOT / "performance").mkdir(parents=True, exist_ok=True)
    (DEV_ROOT / "phase").mkdir(parents=True, exist_ok=True)
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    OOF_DIR.mkdir(parents=True, exist_ok=True)
    BEST_PARAM_DIR.mkdir(parents=True, exist_ok=True)
    clear_generated_outputs()

    split_card = build_dev_splits()
    metrics_rows: list[dict[str, Any]] = []
    audit_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    models = registered_models()
    spaces = load_yaml(CONFIGS / "tuning_spaces.yaml")["spaces"]

    for task, task_type in PERF_TASKS.items():
        model_names = models["regression"] if task_type == "regression" else models["binary_classification"]
        for panel in PANELS:
            for model_name in model_names:
                result = run_task_panel_model(task, task_type, panel, model_name, spaces)
                metrics_rows.extend(result["metrics"])
                audit_rows.append(result["audit"])
                failures.extend(result["failures"])

    for panel in PANELS:
        for model_name in ["one_vs_rest_logistic_regression", "one_vs_rest_random_forest", "one_vs_rest_extra_trees"]:
            result = run_phase_panel_model(panel, model_name, spaces)
            metrics_rows.extend(result["metrics"])
            audit_rows.append(result["audit"])
            failures.extend(result["failures"])

    metrics = pd.DataFrame(metrics_rows)
    audit = pd.DataFrame(audit_rows)
    failures_df = pd.DataFrame(failures, columns=["task", "panel", "model", "trial", "error_type", "error_message"])
    best = rank_best_configs(metrics)
    metrics.to_csv(REPORTS / "dev_tuning_metrics.csv", index=False)
    audit.to_csv(REPORTS / "dev_tuning_pipeline_audit.csv", index=False)
    failures_df.to_csv(REPORTS / "dev_tuning_failures.csv", index=False)
    best.to_csv(REPORTS / "dev_tuning_best_configs.csv", index=False)
    for row in best.to_dict(orient="records"):
        (BEST_PARAM_DIR / f"{row['task']}__best.json").write_text(json.dumps(row, indent=2, ensure_ascii=False), encoding="utf-8")
    write_summary(metrics, audit, failures_df, best)
    return {"metrics": metrics, "audit": audit, "failures": failures_df, "best": best, "splits": split_card}


def clear_generated_outputs() -> None:
    """Remove stale S4.1a-generated files before rewriting this stage's outputs."""
    for directory, pattern in [(OOF_DIR, "*.csv"), (BEST_PARAM_DIR, "*.json")]:
        resolved = directory.resolve()
        if not resolved.is_relative_to((Path.cwd() / "outputs" / "dev_tuning").resolve()):
            raise RuntimeError(f"Refusing to clean unexpected output directory: {directory}")
        for path in directory.glob(pattern):
            if path.is_file():
                path.unlink()


def build_dev_splits() -> pd.DataFrame:
    rows = []
    for task, task_type in PERF_TASKS.items():
        release = pd.read_csv(DATA / "releases" / f"{task}.csv")
        y = pd.to_numeric(release["target_value" if task_type == "regression" else "label"], errors="coerce")
        splits = stratified_dev_splits(y, list(range(1000, 1005)), 5, regression=task_type == "regression")
        splits["row_id"] = splits["row_number"].map(release["row_id"].astype(str))
        splits["task"] = task
        splits["source_dataset"] = release["source_dataset"].iloc[0]
        out = splits[["task", "repeat", "fold", "split_role", "row_id", "source_dataset", "random_seed"]]
        out.to_parquet(DEV_ROOT / "performance" / f"{task}.parquet", index=False)
        rows.append({"task": task, "path": str((DEV_ROOT / "performance" / f"{task}.parquet").as_posix()), "folds": 5, "repeats": 5})
    phase = pd.read_csv(DATA / "releases" / f"{PHASE_TASK}.csv")
    label_frame = phase[[c for c in PHASE_LABELS if c in phase.columns]]
    splits = greedy_multilabel_dev_splits(label_frame, list(range(1000, 1003)), 5)
    splits["row_id"] = splits["row_number"].map(phase["row_id"].astype(str))
    splits["task"] = PHASE_TASK
    splits["source_dataset"] = "phase_risk_internal"
    out = splits[["task", "repeat", "fold", "split_role", "row_id", "source_dataset", "random_seed"]]
    out.to_parquet(DEV_ROOT / "phase" / f"{PHASE_TASK}.parquet", index=False)
    rows.append({"task": PHASE_TASK, "path": str((DEV_ROOT / "phase" / f"{PHASE_TASK}.parquet").as_posix()), "folds": 5, "repeats": 3})
    split_df = pd.DataFrame(rows)
    write_markdown(
        REPORTS / "dev_tuning_split_card.md",
        "Development tuning split card",
        [
            "- Split directory: `data/splits/dev_tuning_v7/`.",
            "- Locked final `data/splits/rcv_lb_2026/` files were not modified.",
            "- Performance tasks: 5 folds x 5 repeats, seeds 1000-1004.",
            "- Phase task: 5 folds x 3 repeats, seeds 1000-1002.",
            "- S4.1a coarse model race evaluates a bounded subset of development folds only.",
        ],
    )
    return split_df


def feature_columns_for_panel(task: str, panel: str) -> list[str]:
    active = pd.read_csv(DATA / "features" / task / "feature_activation_manifest.csv")
    active = active[active["active_for_modeling"].astype(str).str.lower().eq("true")]
    if panel == "A4_X_all_active":
        return active["feature_name"].tolist()
    panel_cfg = load_feature_ablation()["panels"][panel]
    return active[active["feature_set"].isin(panel_cfg["include_feature_sets"])]["feature_name"].tolist()


def load_xy(task: str, panel: str):
    release = pd.read_csv(DATA / "releases" / f"{task}.csv")
    x = pd.read_parquet(DATA / "features" / task / "X_all_active.parquet")
    if release["row_id"].astype(str).tolist() != x["release_row_id"].astype(str).tolist():
        raise ValueError(f"{task}: release/features row order mismatch")
    cols = feature_columns_for_panel(task, panel)
    return release, x.set_index("release_row_id"), cols


def run_task_panel_model(task: str, task_type: str, panel: str, model_name: str, spaces: dict[str, Any]) -> dict[str, Any]:
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(DEV_ROOT / "performance" / f"{task}.parquet")
    split = split[split["repeat"].isin(EVAL_REPEATS) & split["fold"].isin(EVAL_FOLDS)]
    trials = parameter_trials(model_name, spaces, 20)
    metrics = []
    failures = []
    oof_rows = []
    for trial_idx, params in enumerate(trials):
        try:
            pipeline_spec = make_pipeline(model_name, task_type, params, random_state=1000 + trial_idx)
            for (repeat, fold), group in split.groupby(["repeat", "fold"]):
                train_ids = group[group["split_role"] == "train"]["row_id"].astype(str)
                valid_ids = group[group["split_role"] == "valid"]["row_id"].astype(str)
                train = release[release["row_id"].astype(str).isin(set(train_ids))]
                valid = release[release["row_id"].astype(str).isin(set(valid_ids))]
                X_train = x_by_id.loc[train["row_id"].astype(str), cols]
                X_valid = x_by_id.loc[valid["row_id"].astype(str), cols]
                y_train = pd.to_numeric(train["target_value" if task_type == "regression" else "label"], errors="coerce")
                y_valid = pd.to_numeric(valid["target_value" if task_type == "regression" else "label"], errors="coerce")
                if task_type != "regression":
                    y_train = y_train.astype(int)
                    y_valid = y_valid.astype(int)
                    if y_train.nunique() < 2:
                        continue
                pipe = clone(pipeline_spec.pipeline)
                pipe.fit(X_train, y_train)
                if task_type == "regression":
                    pred = pipe.predict(X_valid)
                    metrics.append(regression_metric_row(task, panel, model_name, trial_idx, params, repeat, fold, y_valid, pred))
                    oof_rows.extend(oof_rows_for(task, panel, model_name, repeat, fold, valid["row_id"].astype(str), y_valid, pred, "y_pred"))
                else:
                    score = positive_scores(pipe, X_valid)
                    pred = (score >= 0.5).astype(int)
                    metrics.append(binary_metric_row(task, panel, model_name, trial_idx, params, repeat, fold, y_valid, pred, score))
                    oof_rows.extend(oof_rows_for(task, panel, model_name, repeat, fold, valid["row_id"].astype(str), y_valid, score, "y_score"))
        except Exception as exc:
            failures.append(failure_row(task, panel, model_name, trial_idx, exc))
    write_oof(task, panel, model_name, oof_rows)
    return {"metrics": metrics, "failures": failures, "audit": audit_row(task, panel, model_name, len(trials))}


def run_phase_panel_model(panel: str, model_name: str, spaces: dict[str, Any]) -> dict[str, Any]:
    task = PHASE_TASK
    release, x_by_id, cols = load_xy(task, panel)
    split = pd.read_parquet(DEV_ROOT / "phase" / f"{task}.parquet")
    split = split[split["repeat"].isin(EVAL_REPEATS) & split["fold"].isin(EVAL_FOLDS)]
    trials = parameter_trials(model_name, spaces, 20)
    metrics = []
    failures = []
    oof_rows = []
    labels = [c for c in PHASE_LABELS if c in release.columns]
    for trial_idx, params in enumerate(trials):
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
                    spec = make_pipeline(model_name, "binary_classification", params, random_state=1000 + trial_idx)
                    pipe = clone(spec.pipeline)
                    pipe.fit(x_by_id.loc[train["row_id"].astype(str), cols], y_train)
                    score = positive_scores(pipe, x_by_id.loc[valid["row_id"].astype(str), cols])
                    pred = (score >= 0.5).astype(int)
                    row = binary_metric_row(task, panel, model_name, trial_idx, params, repeat, fold, y_valid, pred, score)
                    row["label"] = label
                    label_metrics.append(row)
                    oof_rows.extend(oof_rows_for(task, panel, model_name, repeat, fold, valid["row_id"].astype(str), y_valid, score, "y_score", label))
                if label_metrics:
                    metrics.append(phase_macro_row(task, panel, model_name, trial_idx, params, repeat, fold, label_metrics, skipped))
                    metrics.extend(label_metrics)
        except Exception as exc:
            failures.append(failure_row(task, panel, model_name, trial_idx, exc))
    write_oof(task, panel, model_name, oof_rows)
    return {"metrics": metrics, "failures": failures, "audit": audit_row(task, panel, model_name, len(trials))}


def positive_scores(pipe, X):
    if hasattr(pipe, "predict_proba"):
        proba = pipe.predict_proba(X)
        if isinstance(proba, list):
            return np.asarray(proba[0])[:, 1]
        return np.asarray(proba)[:, 1]
    if hasattr(pipe, "decision_function"):
        raw = pipe.decision_function(X)
        return 1.0 / (1.0 + np.exp(-raw))
    return np.asarray(pipe.predict(X), dtype=float)


def regression_metric_row(task, panel, model, trial, params, repeat, fold, y, pred):
    from scipy.stats import spearmanr

    return {"task": task, "panel": panel, "model": model, "trial": trial, "params": json.dumps(params), "repeat": int(repeat), "fold": int(fold), "label": "", "metric_family": "regression", "R2": float(r2_score(y, pred)), "RMSE": float(np.sqrt(mean_squared_error(y, pred))), "MAE": float(mean_absolute_error(y, pred)), "Spearman": float(spearmanr(y, pred, nan_policy="omit").statistic), "PR_AUC": np.nan, "ROC_AUC": np.nan, "F1": np.nan, "balanced_accuracy": np.nan, "Brier_score": np.nan, "positive_rate": np.nan, "skipped_label_count": 0, "development_only": "yes"}


def binary_metric_row(task, panel, model, trial, params, repeat, fold, y, pred, score):
    both = pd.Series(y).nunique() == 2
    return {"task": task, "panel": panel, "model": model, "trial": trial, "params": json.dumps(params), "repeat": int(repeat), "fold": int(fold), "label": "", "metric_family": "binary", "R2": np.nan, "RMSE": np.nan, "MAE": np.nan, "Spearman": np.nan, "PR_AUC": float(average_precision_score(y, score)) if both else np.nan, "ROC_AUC": float(roc_auc_score(y, score)) if both else np.nan, "F1": float(f1_score(y, pred, zero_division=0)), "balanced_accuracy": float(balanced_accuracy_score(y, pred)), "Brier_score": float(brier_score_loss(y, score)) if both else np.nan, "positive_rate": float(pd.Series(y).mean()), "skipped_label_count": 0, "development_only": "yes"}


def phase_macro_row(task, panel, model, trial, params, repeat, fold, rows, skipped):
    df = pd.DataFrame(rows)
    return {"task": task, "panel": panel, "model": model, "trial": trial, "params": json.dumps(params), "repeat": int(repeat), "fold": int(fold), "label": "macro_valid_labels", "metric_family": "phase_macro", "R2": np.nan, "RMSE": np.nan, "MAE": np.nan, "Spearman": np.nan, "PR_AUC": float(df["PR_AUC"].mean()), "ROC_AUC": float(df["ROC_AUC"].mean()), "F1": float(df["F1"].mean()), "balanced_accuracy": float(df["balanced_accuracy"].mean()), "Brier_score": float(df["Brier_score"].mean()), "positive_rate": float(df["positive_rate"].mean()), "skipped_label_count": skipped, "development_only": "yes"}


def oof_rows_for(task, panel, model, repeat, fold, ids, y, value, col, label=""):
    return [{"task": task, "panel": panel, "model": model, "repeat": int(repeat), "fold": int(fold), "label": label, "release_row_id": rid, "y_true": yy, col: vv, "split_role": "valid", "development_only": "yes"} for rid, yy, vv in zip(ids, y, value)]


def write_oof(task, panel, model, rows):
    if not rows:
        return
    pd.DataFrame(rows).to_csv(OOF_DIR / f"{task}__{panel}__{model}.csv", index=False)


def audit_row(task, panel, model, trial_count):
    from hea_v7.pipeline_factory import LINEAR_OR_SVM

    return {"task": task, "panel": panel, "model": model, "pipeline_steps": "imputer|scaler|model" if model in LINEAR_OR_SVM else "imputer|model", "imputer_inside_pipeline": "yes", "scaler_inside_pipeline": "yes" if model in LINEAR_OR_SVM else "not_applicable", "feature_selection_used": "no", "hyperparameter_tuning_used": "no" if model in DUMMY_MODELS else "yes", "raw_dataset_used": "no", "X_all_active_used": "yes", "development_split_used": "yes", "locked_final_split_used": "no", "resampling_used": "no", "smoke_only": "no", "development_only": "yes", "trial_count": trial_count}


def failure_row(task, panel, model, trial, exc):
    return {"task": task, "panel": panel, "model": model, "trial": trial, "error_type": type(exc).__name__, "error_message": str(exc)}


def rank_best_configs(metrics: pd.DataFrame) -> pd.DataFrame:
    if metrics.empty:
        return pd.DataFrame()
    primary = []
    for (task, panel, model, trial), group in metrics.groupby(["task", "panel", "model", "trial"], dropna=False):
        fam = group["metric_family"].iloc[0]
        if fam == "regression":
            score = group["R2"].mean()
            aux = -group["RMSE"].mean()
            metric = "R2"
        elif task == PHASE_TASK:
            macro = group[group["label"].eq("macro_valid_labels")]
            score = macro["PR_AUC"].mean()
            aux = macro["ROC_AUC"].mean()
            metric = "macro_PR_AUC"
        else:
            score = group["PR_AUC"].mean()
            aux = group["ROC_AUC"].mean()
            metric = "PR_AUC"
        primary.append({"task": task, "panel": panel, "model": model, "trial": trial, "primary_metric": metric, "primary_score": score, "secondary_score": aux, "is_dummy": model in DUMMY_MODELS, "params": group["params"].iloc[0]})
    df = pd.DataFrame(primary)
    rows = []
    for task, g in df.groupby("task"):
        non_dummy = g[~g["is_dummy"]]
        pool = non_dummy if not non_dummy.empty and non_dummy["primary_score"].notna().any() else g
        rows.append(pool.sort_values(["primary_score", "secondary_score"], ascending=[False, False]).iloc[0].to_dict())
    return pd.DataFrame(rows)


def write_summary(metrics, audit, failures, best):
    ranges = []
    for metric in ["R2", "RMSE", "MAE", "Spearman", "PR_AUC", "ROC_AUC", "F1", "balanced_accuracy", "Brier_score"]:
        vals = pd.to_numeric(metrics.get(metric), errors="coerce").dropna() if metric in metrics else pd.Series(dtype=float)
        if not vals.empty:
            ranges.append(f"- {metric}: min={vals.min():.6g}, max={vals.max():.6g}")
    best_lines = (
        [
            f"- {r.task}: {r.panel} / {r.model} / {r.primary_metric}={r.primary_score:.6g}"
            for r in best.itertuples(index=False)
        ]
        if not best.empty
        else ["- none"]
    )
    write_markdown(
        REPORTS / "dev_tuning_summary.md",
        "Development tuning summary",
        [
            "This is development-only tuning.",
            "These metrics are not formal benchmark performance.",
            "Locked RCV-LB-2026 final evaluation has not been run.",
            "No SHAP, permutation importance, RFECV, SFS, GA, or final interpretation was performed.",
            "No feature selection outside CV was performed.",
            "No resampling was used.",
            "`dataset/` was not modified.",
            "",
            f"- Metrics rows: {len(metrics)}",
            f"- Pipeline audit rows: {len(audit)}",
            f"- Failure rows: {len(failures)}",
            "- Coarse race evaluated a bounded subset of development folds: repeat 0, fold 0.",
            "",
            "Metric ranges:",
            *ranges,
            "",
            "Best configs by development-only ranking:",
            *best_lines,
        ],
    )
