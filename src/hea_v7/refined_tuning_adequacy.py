from __future__ import annotations

import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.io import write_markdown
from hea_v7.refined_tuning import TASK_TYPES


ADEQUACY_PATH = REPORTS / "refined_tuning_adequacy_audit.csv"
ADEQUACY_MD = REPORTS / "refined_tuning_adequacy_audit.md"
WARNING_LOGIC_PATH = REPORTS / "refined_tuning_warning_logic_audit.csv"


def expected_min_trials(model: str) -> int:
    if model in {"ridge", "logistic_regression"} or "elasticnet" in model:
        return 10
    if model.startswith("one_vs_rest"):
        return 20
    if any(key in model for key in ["random_forest", "extra_trees", "gradient_boosting"]):
        return 20
    if any(key in model for key in ["lightgbm", "xgboost"]):
        return 25
    if model in {"svr_rbf", "svc_rbf"}:
        return 20
    return 10


def run_adequacy_audit() -> dict[str, pd.DataFrame]:
    metrics = pd.read_csv(REPORTS / "refined_tuning_metrics.csv")
    pipeline = pd.read_csv(REPORTS / "refined_tuning_pipeline_audit.csv")
    previous_stability = pd.read_csv(REPORTS / "refined_tuning_stability_summary.csv")

    adequacy = build_adequacy(metrics)
    warning_logic = build_warning_logic(metrics, previous_stability)
    pipeline_ok = pipeline_consistency_ok(pipeline)

    adequacy.to_csv(ADEQUACY_PATH, index=False)
    warning_logic.to_csv(WARNING_LOGIC_PATH, index=False)
    write_adequacy_report(adequacy, warning_logic, pipeline_ok)
    return {"adequacy": adequacy, "warning_logic": warning_logic, "pipeline": pipeline}


def build_adequacy(metrics: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (task, panel, model), group in metrics.groupby(["task", "panel", "model"]):
        actual = int(group["trial"].nunique())
        expected = expected_min_trials(model)
        rows.append(
            {
                "task": task,
                "panel": panel,
                "model": model,
                "actual_trial_count": actual,
                "expected_min_trial_count": expected,
                "under_tuned_flag": str(actual < expected).lower(),
            }
        )
    return pd.DataFrame(rows)


def build_warning_logic(metrics: pd.DataFrame, previous_stability: pd.DataFrame) -> pd.DataFrame:
    previous = {
        (row.task, row.panel, row.model): row.suspicious_high_metric_flag
        for row in previous_stability.itertuples()
    }
    rows = []
    for (task, panel, model), group in metrics.groupby(["task", "panel", "model"]):
        if TASK_TYPES[task] == "regression":
            add_metric_warning(rows, task, panel, model, "R2", group["R2"].max(), 0.95, previous)
        elif task == "phase_risk_internal":
            macro = group[group["metric_family"] == "phase_macro"]
            add_metric_warning(rows, task, panel, model, "macro_PR_AUC", macro["PR_AUC"].max(), 0.99, previous)
            add_metric_warning(rows, task, panel, model, "macro_ROC_AUC", macro["ROC_AUC"].max(), 0.995, previous)
        else:
            add_metric_warning(rows, task, panel, model, "PR_AUC", group["PR_AUC"].max(), 0.99, previous)
            add_metric_warning(rows, task, panel, model, "ROC_AUC", group["ROC_AUC"].max(), 0.995, previous)
    return pd.DataFrame(rows)


def add_metric_warning(
    rows: list[dict[str, object]],
    task: str,
    panel: str,
    model: str,
    metric_name: str,
    metric_value: float,
    threshold: float,
    previous: dict[tuple[str, str, str], str],
) -> None:
    should = bool(pd.notna(metric_value) and metric_value > threshold)
    prev = str(previous.get((task, panel, model), "unknown"))
    rows.append(
        {
            "task": task,
            "panel": panel,
            "model": model,
            "metric_name": metric_name,
            "metric_value": metric_value,
            "threshold": threshold,
            "should_flag": str(should).lower(),
            "previous_flag_if_available": prev,
            "mismatch_flag": str((prev == "no" and should) or (prev == "yes" and not should)).lower(),
        }
    )


def pipeline_consistency_ok(pipeline: pd.DataFrame) -> bool:
    checks = {
        "imputer_inside_pipeline": {"yes"},
        "feature_selection_used": {"no"},
        "raw_dataset_used": {"no"},
        "X_all_active_used": {"yes"},
        "locked_final_split_used": {"no"},
        "resampling_used": {"no"},
        "development_only": {"yes"},
    }
    return all(set(pipeline[col].astype(str)) <= expected for col, expected in checks.items())


def write_adequacy_report(adequacy: pd.DataFrame, warning_logic: pd.DataFrame, pipeline_ok: bool) -> None:
    under_count = int((adequacy["under_tuned_flag"] == "true").sum())
    mismatch_count = int((warning_logic["mismatch_flag"] == "true").sum())
    suspicious_count = int((warning_logic["should_flag"] == "true").sum())
    lines = [
        "This is an S4.1c development-stage adequacy audit.",
        "Locked RCV-LB-2026 final evaluation was not run.",
        "Development metrics are not formal benchmark performance.",
        "`dataset/` was not modified.",
        "",
        f"Under-tuned combinations: {under_count} / {len(adequacy)}.",
        f"Suspicious high metric warnings that should be flagged: {suspicious_count}.",
        f"Warning logic mismatches against S4.1b stability summary: {mismatch_count}.",
        f"Pipeline consistency checks passed: {'yes' if pipeline_ok else 'no'}.",
        "",
        "Suspicious high metric thresholds:",
        "- Regression R2 > 0.95.",
        "- Binary PR_AUC > 0.99.",
        "- Binary ROC_AUC > 0.995.",
        "- Phase macro_PR_AUC > 0.99.",
        "- Phase macro_ROC_AUC > 0.995.",
    ]
    write_markdown(ADEQUACY_MD, "Refined tuning adequacy audit", lines)


if __name__ == "__main__":
    run_adequacy_audit()
