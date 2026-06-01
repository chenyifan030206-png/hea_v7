from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd

from hea_v7.calibration import IdentityCalibrator
from hea_v7.contracts import REPORTS
from hea_v7.deployment_models import CALIBRATOR_DIR, INTERFACE_DIR, MODEL_DIR, OOD_DIR, REGISTRY_PATH
from hea_v7.dev_tuning import PHASE_TASK, positive_scores
from hea_v7.ood import OODReference
from hea_v7.phase_labels import PHASE_LABELS


def write_deployment_manifest() -> dict[str, Any]:
    registry = pd.read_csv(REGISTRY_PATH)
    payload = {
        "data_release": "release_v7_data_2026_pre_model",
        "feature_release": "feature_release_v7_active_2026_pre_model",
        "tasks": registry["task"].tolist(),
        "model_registry": (REPORTS / "deployment_model_registry.csv").as_posix(),
        "risk_policy": (REPORTS / "deployment_risk_policy.yaml").as_posix(),
        "notes": [
            "Interface is for future candidate screening.",
            "No candidate compositions were generated in S6.",
            "Inputs must provide active feature-compatible columns or be processed by the frozen feature bank before prediction.",
        ],
    }
    INTERFACE_DIR.mkdir(parents=True, exist_ok=True)
    (INTERFACE_DIR / "deployment_manifest.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    write_interface_card()
    return payload


def predict_from_active_features(feature_frame: pd.DataFrame) -> pd.DataFrame:
    """Predict future rows that already contain active-feature-compatible columns."""
    registry = pd.read_csv(REPORTS / "deployment_model_registry.csv")
    outputs: list[pd.DataFrame] = []
    for row in registry.to_dict(orient="records"):
        task = row["task"]
        artifact = joblib.load(row["model_path"])
        cols = artifact["features"]
        x = align_features(feature_frame, cols)
        if task == PHASE_TASK:
            scores = phase_scores(artifact, x)
            out = pd.DataFrame({"input_row_id": input_ids(feature_frame)})
            for label, values in scores.items():
                out[f"{task}__{label}_probability"] = values
            out[f"{task}__macro_phase_uncertainty"] = np.nanmean(
                [np.minimum(v, 1 - v) for v in scores.values()], axis=0
                )
        elif "regression" in task:
            pipe = artifact["pipeline"]
            pred = pipe.predict(x)
            out = pd.DataFrame({"input_row_id": input_ids(feature_frame), f"{task}__prediction": pred})
        else:
            pipe = artifact["pipeline"]
            score = positive_scores(pipe, x)
            cal = load_calibrator(task)
            calibrated = cal.predict(score)
            out = pd.DataFrame(
                {
                    "input_row_id": input_ids(feature_frame),
                    f"{task}__probability": score,
                    f"{task}__calibrated_probability": calibrated,
                }
            )
        ood = load_ood(task)
        if ood is not None:
            scores = ood.score(align_features(feature_frame, ood.feature_columns))
            out[f"{task}__knn_distance"] = scores["knn_distance"]
            out[f"{task}__ood_level"] = scores["ood_level"]
        outputs.append(out.set_index("input_row_id"))
    result = pd.concat(outputs, axis=1).reset_index()
    result["gate_flags"] = result.filter(like="ood_level").apply(
        lambda row: ";".join(sorted({f"{col}:{val}" for col, val in row.items() if val == "extreme_ood"})),
        axis=1,
    )
    result["notes"] = "deployment prediction interface; no candidate generation performed"
    return result


def align_features(frame: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    out = pd.DataFrame(index=frame.index)
    for col in cols:
        out[col] = pd.to_numeric(frame[col], errors="coerce") if col in frame.columns else np.nan
    return out


def input_ids(frame: pd.DataFrame) -> pd.Series:
    if "input_row_id" in frame.columns:
        return frame["input_row_id"].astype(str)
    return pd.Series([f"input_{idx}" for idx in range(len(frame))], index=frame.index)


def load_calibrator(task: str):
    path = CALIBRATOR_DIR / f"{task}_probability_calibrator.joblib"
    if path.exists():
        return joblib.load(path)
    return IdentityCalibrator("missing_calibrator")


def load_ood(task: str) -> OODReference | None:
    path = OOD_DIR / f"{task}_ood_reference.joblib"
    return joblib.load(path) if path.exists() else None


def phase_scores(artifact, x: pd.DataFrame) -> dict[str, np.ndarray]:
    if "label_pipelines" in artifact:
        return {label: positive_scores(pipe, x) for label, pipe in artifact["label_pipelines"].items()}
    pipe = artifact["pipeline"]
    proba = pipe.predict_proba(x)
    labels = PHASE_LABELS[: len(proba)] if isinstance(proba, list) else PHASE_LABELS[: np.asarray(proba).shape[1]]
    if isinstance(proba, list):
        return {label: np.asarray(values)[:, 1] for label, values in zip(labels, proba)}
    arr = np.asarray(proba)
    return {label: arr[:, idx] for idx, label in enumerate(labels)}


def write_interface_card() -> None:
    lines = [
        "# Deployment prediction interface card",
        "",
        "- The interface loads Track C deployment models, probability calibrators, ensemble/OOD metadata, and frozen active feature lists.",
        "- It is intended for later candidate screening only.",
        "- S6 did not generate candidate compositions.",
        "- Inputs should be produced by the frozen feature bank or provide compatible active feature columns.",
        "- Returned fields include predictions, calibrated probabilities where available, OOD scores, OOD levels, gate flags, and notes.",
        "- Results must not be interpreted as coating validation, alloy-family extrapolation proof, phase fraction prediction, or L12 mechanism validation.",
    ]
    (REPORTS / "deployment_interface_card.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
