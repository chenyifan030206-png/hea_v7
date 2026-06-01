from __future__ import annotations

from typing import Any

from hea_v7.contracts import CONFIGS, REPORTS, load_yaml
from hea_v7.io import write_markdown


def load_metric_registry() -> dict[str, Any]:
    return load_yaml(CONFIGS / "metrics.yaml")


def validate_metric_registry() -> dict[str, Any]:
    metrics = load_metric_registry()
    required = ["regression", "binary_classification", "multilabel_classification"]
    missing = [key for key in required if key not in metrics]
    if missing:
        raise ValueError(f"missing metric groups: {missing}")
    return metrics


def write_metric_registry_card(metrics: dict[str, Any]) -> None:
    lines = [
        "No model was trained in S4.0.",
        "Smoke test metrics are not formal performance.",
        "RCV-LB-2026 Track A is interpolation benchmark.",
        "Track B is robustness stress test only.",
        "All preprocessing/feature selection/tuning must be inside CV.",
        "No SHAP/LASSO/GA/RFECV/SFS/permutation importance has been run yet.",
        "`dataset/` was not modified.",
    ]
    for group in ["regression", "binary_classification", "multilabel_classification"]:
        lines.append("")
        lines.append(f"{group}:")
        lines.extend(f"- primary: {metric}" for metric in metrics[group]["primary"])
        lines.extend(f"- secondary: {metric}" for metric in metrics[group]["secondary"])
    write_markdown(REPORTS / "metric_registry_card.md", "Metric registry card", lines)
