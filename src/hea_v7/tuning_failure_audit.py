from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from hea_v7.contracts import CONFIGS, REPORTS, load_yaml
from hea_v7.io import write_markdown


FAILURES_PATH = REPORTS / "dev_tuning_failures.csv"
METRICS_PATH = REPORTS / "dev_tuning_metrics.csv"
BEST_CONFIGS_PATH = REPORTS / "dev_tuning_best_configs.csv"
PIPELINE_AUDIT_PATH = REPORTS / "dev_tuning_pipeline_audit.csv"
RETRY_METRICS_PATH = REPORTS / "dev_tuning_retry_metrics.csv"
RETRY_FAILURES_PATH = REPORTS / "dev_tuning_retry_failures.csv"
FAILURE_DIAGNOSIS_PATH = REPORTS / "dev_tuning_failure_diagnosis.csv"
MODEL_STATUS_PATH = REPORTS / "dev_tuning_model_family_status.csv"
CLEAN_BEST_PATH = REPORTS / "dev_tuning_clean_best_configs.csv"
STABILITY_PATH = REPORTS / "dev_tuning_stability_summary.csv"
FAILURE_AUDIT_MD = REPORTS / "dev_tuning_failure_audit.md"

DISABLED_FAMILIES = {
    "catboost": "Disabled for S4.1b: CatBoost sklearn tag API compatibility failure persisted in S4.1a; no package downgrade was performed.",
    "hist_gradient_boosting": "Disabled for S4.1b: HistGradientBoosting hit a systematic Windows PermissionError during estimator execution; no safe local retry knob was available.",
}


@dataclass(frozen=True)
class RuntimeVersions:
    sklearn_version: str
    catboost_version: str


def run_failure_audit() -> dict[str, pd.DataFrame]:
    REPORTS.mkdir(parents=True, exist_ok=True)
    failures = read_csv_or_empty(FAILURES_PATH)
    metrics = read_csv_or_empty(METRICS_PATH)
    audit = read_csv_or_empty(PIPELINE_AUDIT_PATH)

    versions = runtime_versions()
    diagnosis = classify_failures(failures, versions)
    status = build_model_family_status(metrics, failures, audit)
    clean_best = build_clean_best_configs(metrics, status)
    stability = build_stability_summary(metrics, status)
    retry_metrics, retry_failures = empty_retry_outputs()

    diagnosis.to_csv(FAILURE_DIAGNOSIS_PATH, index=False)
    status.to_csv(MODEL_STATUS_PATH, index=False)
    clean_best.to_csv(CLEAN_BEST_PATH, index=False)
    stability.to_csv(STABILITY_PATH, index=False)
    retry_metrics.to_csv(RETRY_METRICS_PATH, index=False)
    retry_failures.to_csv(RETRY_FAILURES_PATH, index=False)
    write_failure_audit_report(diagnosis, status, clean_best, stability, versions)

    return {
        "diagnosis": diagnosis,
        "status": status,
        "clean_best": clean_best,
        "stability": stability,
        "retry_metrics": retry_metrics,
        "retry_failures": retry_failures,
    }


def read_csv_or_empty(path: Path) -> pd.DataFrame:
    if not path.exists() or path.stat().st_size == 0:
        return pd.DataFrame()
    return pd.read_csv(path)


def runtime_versions() -> RuntimeVersions:
    import sklearn

    try:
        import catboost

        catboost_version = getattr(catboost, "__version__", "unknown")
    except Exception as exc:  # pragma: no cover - defensive environment report
        catboost_version = f"import_failed: {exc}"
    return RuntimeVersions(sklearn_version=sklearn.__version__, catboost_version=catboost_version)


def model_family(model: str) -> str:
    if "catboost" in model:
        return "catboost"
    if "hist_gradient_boosting" in model:
        return "hist_gradient_boosting"
    if "lightgbm" in model:
        return "lightgbm"
    if "xgboost" in model:
        return "xgboost"
    if "random_forest" in model:
        return "random_forest"
    if "extra_trees" in model:
        return "extra_trees"
    if "gradient_boosting" in model:
        return "gradient_boosting"
    if model in {"ridge", "logistic_regression", "one_vs_rest_logistic_regression"}:
        return "linear"
    if "elasticnet" in model:
        return "elasticnet"
    if "svr" in model or "svc" in model:
        return "svm"
    if "dummy" in model:
        return "dummy"
    return model


def task_type(task: str, model: str = "") -> str:
    if task == "phase_risk_internal" or model.startswith("one_vs_rest"):
        return "phase_multilabel"
    if task.endswith("_regression") or model.endswith("_regressor") or model in {"ridge", "elasticnet_predictor", "svr_rbf", "dummy_regressor_mean"}:
        return "regression"
    return "binary_classification"


def classify_failures(failures: pd.DataFrame, versions: RuntimeVersions) -> pd.DataFrame:
    columns = [
        "task",
        "panel",
        "model",
        "trial",
        "model_family",
        "task_type",
        "error_type",
        "error_message",
        "likely_cause",
        "safe_to_retry",
        "recommended_action",
    ]
    rows: list[dict[str, Any]] = []
    for row in failures.to_dict(orient="records"):
        model = str(row.get("model", ""))
        family = model_family(model)
        error_type = str(row.get("error_type", ""))
        error_message = str(row.get("error_message", ""))
        likely_cause = "unknown"
        safe_to_retry = "no"
        action = "unknown"

        if family == "catboost" and "__sklearn_tags__" in error_message:
            likely_cause = (
                "CatBoost/sklearn estimator tag API compatibility issue "
                f"(sklearn={versions.sklearn_version}, catboost={versions.catboost_version})."
            )
            action = "disable_optional_model"
        elif family == "hist_gradient_boosting" and error_type == "PermissionError":
            likely_cause = (
                "Systematic Windows PermissionError during HistGradientBoosting execution. "
                "Existing S4.1a output cleanup showed the failure is not caused by stale OOF files; "
                "the estimator exposes no n_jobs/single-thread retry control."
            )
            action = "disable_optional_model"
        elif error_type == "PermissionError":
            likely_cause = "PermissionError with insufficient evidence for a safe targeted retry."
            action = "unknown"
        rows.append(
            {
                "task": row.get("task", ""),
                "panel": row.get("panel", ""),
                "model": model,
                "trial": row.get("trial", ""),
                "model_family": family,
                "task_type": task_type(str(row.get("task", "")), model),
                "error_type": error_type,
                "error_message": error_message,
                "likely_cause": likely_cause,
                "safe_to_retry": safe_to_retry,
                "recommended_action": action,
            }
        )
    return pd.DataFrame(rows, columns=columns)


def build_model_family_status(metrics: pd.DataFrame, failures: pd.DataFrame, audit: pd.DataFrame) -> pd.DataFrame:
    models = registered_model_labels()
    metric_keys = set()
    if not metrics.empty:
        metric_keys = set(zip(metrics["task"], metrics["panel"], metrics["model"]))
    failure_counts = failures.groupby("model").size().to_dict() if not failures.empty else {}
    attempted_counts = audit.groupby("model").size().to_dict() if not audit.empty else {}
    rows = []
    for task_kind, labels in models.items():
        for label in labels:
            family = model_family(label)
            attempted = int(attempted_counts.get(label, 0))
            success = 0
            if not audit.empty:
                subset = audit[audit["model"] == label]
                for record in subset.to_dict(orient="records"):
                    if (record["task"], record["panel"], record["model"]) in metric_keys:
                        success += 1
            failure = int(failure_counts.get(label, 0))
            denominator = success + failure
            failure_rate = float(failure / denominator) if denominator else 0.0
            eligible = "yes"
            disabled_reason = ""
            notes = "Eligible development-stage model family."
            if family in DISABLED_FAMILIES:
                eligible = "no"
                disabled_reason = DISABLED_FAMILIES[family]
                notes = disabled_reason
            elif attempted == 0:
                eligible = "no"
                disabled_reason = "Not attempted in S4.1a coarse race; not promoted by this failure audit."
                notes = disabled_reason
            elif family == "dummy":
                eligible = "no"
                disabled_reason = "Dummy baseline; not eligible as a final best model unless all non-dummy models fail."
                notes = disabled_reason
            rows.append(
                {
                    "model_family": family,
                    "model_label": label,
                    "task_type": task_kind,
                    "attempted_count": attempted,
                    "success_count": success,
                    "failure_count": failure,
                    "failure_rate": failure_rate,
                    "eligible_for_s4_1b_refined_tuning": eligible,
                    "disabled_reason": disabled_reason,
                    "notes": notes,
                }
            )
    return pd.DataFrame(rows)


def registered_model_labels() -> dict[str, list[str]]:
    zoo = load_yaml(CONFIGS / "model_zoo.yaml")
    regression = [model for models in zoo["regression"].values() for model in models]
    binary = [model for models in zoo["binary_classification"].values() for model in models]
    phase = list(zoo["phase_multilabel"])
    return {"regression": regression, "binary_classification": binary, "phase_multilabel": phase}


def build_clean_best_configs(metrics: pd.DataFrame, status: pd.DataFrame) -> pd.DataFrame:
    if metrics.empty:
        return pd.DataFrame(
            columns=[
                "task",
                "top_panel",
                "top_model",
                "primary_metric_mean",
                "primary_metric_std",
                "secondary_metric_mean",
                "eligible_for_s4_1b",
                "warning_flags",
            ]
        )
    eligible_models = set(
        status.loc[status["eligible_for_s4_1b_refined_tuning"] == "yes", "model_label"].astype(str)
    )
    clean = metrics[metrics["model"].isin(eligible_models)].copy()
    clean = clean[clean["development_only"] == "yes"]
    rows = []
    for task, task_df in clean.groupby("task"):
        ranking = summarize_for_ranking(task, task_df)
        if ranking.empty:
            continue
        best = ranking.iloc[0]
        rows.append(
            {
                "task": task,
                "top_panel": best["panel"],
                "top_model": best["model"],
                "primary_metric_mean": best["primary_metric_mean"],
                "primary_metric_std": best["primary_metric_std"],
                "secondary_metric_mean": best["secondary_metric_mean"],
                "eligible_for_s4_1b": "yes",
                "warning_flags": best["warning_flags"],
            }
        )
    return pd.DataFrame(rows)


def summarize_for_ranking(task: str, df: pd.DataFrame) -> pd.DataFrame:
    if task == "phase_risk_internal":
        metric_df = df[df["metric_family"] == "phase_macro"].copy()
        primary = "PR_AUC"
        secondary = "ROC_AUC"
        ascending = [False, False, True]
    elif task.endswith("_regression"):
        metric_df = df[df["metric_family"] == "regression"].copy()
        primary = "R2"
        secondary = "RMSE"
        ascending = [False, True, True]
    else:
        metric_df = df[df["metric_family"] == "binary"].copy()
        primary = "PR_AUC"
        secondary = "ROC_AUC"
        ascending = [False, False, True]
    rows = []
    for (panel, model), group in metric_df.groupby(["panel", "model"]):
        values = pd.to_numeric(group[primary], errors="coerce").dropna()
        secondary_values = pd.to_numeric(group[secondary], errors="coerce").dropna()
        if values.empty:
            continue
        warning_flags = []
        if suspicious_high(task, primary, float(values.mean())):
            warning_flags.append("suspicious_high_metric")
        rows.append(
            {
                "panel": panel,
                "model": model,
                "primary_metric_mean": float(values.mean()),
                "primary_metric_std": float(values.std(ddof=0)) if len(values) > 1 else 0.0,
                "secondary_metric_mean": float(secondary_values.mean()) if not secondary_values.empty else np.nan,
                "warning_flags": ";".join(warning_flags),
            }
        )
    out = pd.DataFrame(rows)
    if out.empty:
        return out
    out = out.sort_values(
        by=["primary_metric_mean", "secondary_metric_mean", "primary_metric_std"],
        ascending=ascending,
        na_position="last",
    )
    return out


def build_stability_summary(metrics: pd.DataFrame, status: pd.DataFrame) -> pd.DataFrame:
    if metrics.empty:
        return pd.DataFrame()
    eligible_or_reported = set(status["model_label"].astype(str))
    rows = []
    for (task, panel, model), group in metrics[metrics["model"].isin(eligible_or_reported)].groupby(
        ["task", "panel", "model"]
    ):
        metric_col = primary_metric_column(task, group)
        values = pd.to_numeric(group[metric_col], errors="coerce").dropna()
        if values.empty:
            continue
        repeat_std = grouped_std(group, metric_col, "repeat")
        fold_std = grouped_std(group, metric_col, "fold")
        primary_mean = float(values.mean())
        suspicious_high_flag = "yes" if suspicious_high(task, metric_col, primary_mean) else "no"
        suspicious_instability_flag = "yes" if repeat_std > 0.2 or fold_std > 0.2 else "no"
        rows.append(
            {
                "task": task,
                "panel": panel,
                "model": model,
                "primary_metric_mean": primary_mean,
                "primary_metric_std": float(values.std(ddof=0)) if len(values) > 1 else 0.0,
                "repeat_std": repeat_std,
                "fold_std": fold_std,
                "min_metric": float(values.min()),
                "max_metric": float(values.max()),
                "suspicious_high_metric_flag": suspicious_high_flag,
                "suspicious_instability_flag": suspicious_instability_flag,
            }
        )
    return pd.DataFrame(rows)


def primary_metric_column(task: str, group: pd.DataFrame) -> str:
    if task == "phase_risk_internal":
        return "PR_AUC"
    if task.endswith("_regression"):
        return "R2"
    return "PR_AUC"


def grouped_std(group: pd.DataFrame, metric_col: str, key: str) -> float:
    if key not in group.columns:
        return 0.0
    grouped = group.groupby(key)[metric_col].mean(numeric_only=True).dropna()
    return float(grouped.std(ddof=0)) if len(grouped) > 1 else 0.0


def suspicious_high(task: str, metric_col: str, value: float) -> bool:
    if task.endswith("_regression") and metric_col == "R2":
        return value > 0.95
    if task == "phase_risk_internal":
        return value > 0.99
    return value > 0.99


def empty_retry_outputs() -> tuple[pd.DataFrame, pd.DataFrame]:
    metrics_columns = list(read_csv_or_empty(METRICS_PATH).columns)
    failures_columns = list(read_csv_or_empty(FAILURES_PATH).columns)
    if not metrics_columns:
        metrics_columns = ["task", "panel", "model", "trial", "development_only"]
    if not failures_columns:
        failures_columns = ["task", "panel", "model", "trial", "error_type", "error_message"]
    return pd.DataFrame(columns=metrics_columns), pd.DataFrame(columns=failures_columns)


def write_failure_audit_report(
    diagnosis: pd.DataFrame,
    status: pd.DataFrame,
    clean_best: pd.DataFrame,
    stability: pd.DataFrame,
    versions: RuntimeVersions,
) -> None:
    disabled = status[status["eligible_for_s4_1b_refined_tuning"] == "no"]
    eligible = status[status["eligible_for_s4_1b_refined_tuning"] == "yes"]
    failure_summary = (
        diagnosis.groupby(["model_family", "error_type"]).size().reset_index(name="count")
        if not diagnosis.empty
        else pd.DataFrame(columns=["model_family", "error_type", "count"])
    )
    high_flags = int((stability.get("suspicious_high_metric_flag", pd.Series(dtype=str)) == "yes").sum())
    unstable_flags = int((stability.get("suspicious_instability_flag", pd.Series(dtype=str)) == "yes").sum())
    lines = [
        "S4.1a was development-only tuning.",
        "Locked RCV-LB-2026 final evaluation was not run.",
        "Development metrics are not formal benchmark results.",
        "No SHAP/LASSO-feature-selection/GA/RFECV/SFS was run.",
        "`dataset/` was not modified.",
        "",
        f"Runtime versions: sklearn `{versions.sklearn_version}`, catboost `{versions.catboost_version}`.",
        "",
        "Failure diagnosis:",
        *[f"- {row.model_family} / {row.error_type}: {row.count}" for row in failure_summary.itertuples()],
        "",
        "HistGradientBoosting status:",
        "- Systematic PermissionError was observed across all HistGradientBoosting S4.1a attempts.",
        "- The failure was not classified as safe to retry automatically because it was not an output-file collision and HistGradientBoosting exposes no local single-thread retry setting.",
        "- Disabled for S4.1b unless the Windows permission cause is fixed outside the benchmark path.",
        "",
        "CatBoost status:",
        "- Systematic sklearn `__sklearn_tags__` AttributeError was observed.",
        "- No package downgrade or environment change was performed.",
        "- Disabled for S4.1b unless a compatible CatBoost/sklearn combination or safe adapter is approved later.",
        "",
        "Targeted retries:",
        "- No safe targeted retry was run.",
        "- `reports/dev_tuning_retry_metrics.csv` and `reports/dev_tuning_retry_failures.csv` were created with headers only.",
        "",
        "Eligible model labels for S4.1b refined tuning:",
        *[f"- {label}" for label in sorted(eligible["model_label"].unique())],
        "",
        "Disabled model labels:",
        *[f"- {row.model_label}: {row.disabled_reason}" for row in disabled.itertuples()],
        "",
        "Clean best configs:",
        *[
            f"- {row.task}: {row.top_panel} / {row.top_model} / primary_mean={row.primary_metric_mean:.6g}"
            for row in clean_best.itertuples()
        ],
        "",
        "Stability warnings:",
        f"- Suspicious high metric rows: {high_flags}",
        f"- Suspicious instability rows: {unstable_flags}",
        "- RCV/development random splits are interpolation splits and may contain DOI/family overlap.",
    ]
    write_markdown(FAILURE_AUDIT_MD, "Development tuning failure audit", lines)


def artifact_summary() -> str:
    payload = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "reports": [
            FAILURE_AUDIT_MD.as_posix(),
            MODEL_STATUS_PATH.as_posix(),
            CLEAN_BEST_PATH.as_posix(),
            STABILITY_PATH.as_posix(),
            RETRY_METRICS_PATH.as_posix(),
            RETRY_FAILURES_PATH.as_posix(),
        ],
    }
    return json.dumps(payload, indent=2)


if __name__ == "__main__":
    run_failure_audit()
