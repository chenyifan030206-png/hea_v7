from __future__ import annotations

from typing import Any

from hea_v7.contracts import CONFIGS, REPORTS, load_yaml
from hea_v7.io import write_markdown


def load_model_zoo() -> dict[str, Any]:
    return load_yaml(CONFIGS / "model_zoo.yaml")


def registered_models() -> dict[str, list[str]]:
    zoo = load_model_zoo()
    regression = [model for models in zoo["regression"].values() for model in models]
    binary = [model for models in zoo["binary_classification"].values() for model in models]
    phase = list(zoo["phase_multilabel"])
    return {
        "regression": regression,
        "binary_classification": binary,
        "phase_multilabel": phase,
    }


def validate_model_zoo() -> dict[str, list[str]]:
    models = registered_models()
    for key, values in models.items():
        if not values:
            raise ValueError(f"no models registered for {key}")
    return models


def write_model_zoo_card(models: dict[str, list[str]]) -> None:
    lines = [
        "No model was trained in S4.0.",
        "Smoke test metrics are not formal performance.",
        "RCV-LB-2026 Track A is interpolation benchmark.",
        "Track B is robustness stress test only.",
        "All preprocessing/feature selection/tuning must be inside CV.",
        "No SHAP/LASSO/GA/RFECV/SFS/permutation importance has been run yet.",
        "`dataset/` was not modified.",
        "",
        "Regression models:",
        *[f"- {model}" for model in models["regression"]],
        "",
        "Binary classification models:",
        *[f"- {model}" for model in models["binary_classification"]],
        "",
        "Phase multilabel models:",
        *[f"- {model}" for model in models["phase_multilabel"]],
    ]
    write_markdown(REPORTS / "model_zoo_card.md", "Model zoo card", lines)
