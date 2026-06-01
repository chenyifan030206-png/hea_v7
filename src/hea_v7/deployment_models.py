from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.base import clone

from hea_v7.contracts import DATA, REPORTS
from hea_v7.dev_tuning import PHASE_TASK, load_xy
from hea_v7.final_benchmark import load_frozen_params
from hea_v7.phase_labels import PHASE_LABELS
from hea_v7.pipeline_factory import LINEAR_OR_SVM, make_pipeline
from hea_v7.refined_tuning import TASK_TYPES


OUT_ROOT = Path("outputs") / "deployment"
MODEL_DIR = OUT_ROOT / "models"
ENSEMBLE_DIR = OUT_ROOT / "ensembles"
CALIBRATOR_DIR = OUT_ROOT / "calibrators"
OOD_DIR = OUT_ROOT / "ood"
INTERFACE_DIR = OUT_ROOT / "prediction_interface"
LOG_DIR = OUT_ROOT / "logs"
REGISTRY_PATH = REPORTS / "final_candidate_config_registry_v3.csv"


def prepare_deployment_dirs() -> None:
    for path in [OUT_ROOT, MODEL_DIR, ENSEMBLE_DIR, CALIBRATOR_DIR, OOD_DIR, INTERFACE_DIR, LOG_DIR]:
        path.mkdir(parents=True, exist_ok=True)


def train_deployment_models() -> dict[str, pd.DataFrame]:
    prepare_deployment_dirs()
    registry = pd.read_csv(REGISTRY_PATH)
    rows: list[dict[str, Any]] = []
    audit_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    model_cards: list[str] = ["# Deployment model cards", ""]
    for reg in registry.to_dict(orient="records"):
        task = reg["task"]
        panel = reg["selected_panel"]
        model_name = reg["selected_model"]
        params, seed = frozen_params(reg)
        try:
            release, x_by_id, cols = load_xy(task, panel)
            y_col = "target_value" if TASK_TYPES.get(task) == "regression" else "label"
            x = x_by_id.loc[release["row_id"].astype(str), cols]
            if task == PHASE_TASK:
                label_pipelines = train_phase_label_pipelines(model_name, params, seed, release, x_by_id, cols)
                model_path = MODEL_DIR / f"{task}__{panel}__{model_name}.joblib"
                joblib.dump(
                    {
                        "label_pipelines": label_pipelines,
                        "task": task,
                        "panel": panel,
                        "model": model_name,
                        "features": cols,
                    },
                    model_path,
                )
            else:
                y = pd.to_numeric(release[y_col], errors="coerce")
                if TASK_TYPES[task] != "regression":
                    y = y.astype(int)
                task_type = TASK_TYPES[task]
                pipe = make_pipeline(model_name, task_type, params, random_state=seed).pipeline
                pipe.fit(x, y)
                model_path = MODEL_DIR / f"{task}__{panel}__{model_name}.joblib"
                joblib.dump(
                    {"pipeline": pipe, "task": task, "panel": panel, "model": model_name, "features": cols},
                    model_path,
                )
            ensemble_size, ensemble_path, ensemble_failures = train_ensemble(task, panel, model_name, params, seed, release, x_by_id, cols)
            failures.extend(ensemble_failures)
            rows.append(
                {
                    "task": task,
                    "panel": panel,
                    "model": model_name,
                    "model_path": model_path.as_posix(),
                    "ensemble_path": ensemble_path.as_posix(),
                    "ensemble_size": ensemble_size,
                    "release_rows": len(release),
                    "feature_count": len(cols),
                    "frozen_params_path": reg["selected_best_params_path"],
                    "deployment_only": "yes",
                }
            )
            audit_rows.append(pipeline_audit(task, panel, model_name, full="yes", ensemble="yes"))
            model_cards.extend(model_card_lines(task, panel, model_name, reg, len(release), len(cols), ensemble_size))
        except Exception as exc:
            failures.append(failure_row(task, panel, model_name, "full_model", exc))
            audit_rows.append(pipeline_audit(task, panel, model_name, full="no", ensemble="no"))
    registry_df = pd.DataFrame(rows)
    failures_df = pd.DataFrame(failures, columns=["task", "panel", "model", "stage", "error_type", "error_message"])
    audit = pd.DataFrame(audit_rows)
    registry_df.to_csv(REPORTS / "deployment_model_registry.csv", index=False)
    failures_df.to_csv(REPORTS / "deployment_failures.csv", index=False)
    audit.to_csv(REPORTS / "deployment_pipeline_audit.csv", index=False)
    write_training_summary(registry_df, failures_df)
    (REPORTS / "deployment_model_cards.md").write_text("\n".join(model_cards) + "\n", encoding="utf-8")
    return {"registry": registry_df, "failures": failures_df, "audit": audit}


def train_ensemble(task, panel, model_name, params, seed, release, x_by_id, cols):
    task_dir = ENSEMBLE_DIR / task
    task_dir.mkdir(parents=True, exist_ok=True)
    n = 20 if task == PHASE_TASK else 30
    min_n = 10
    failures = []
    members = []
    rng = np.random.default_rng(seed)
    if task == PHASE_TASK:
        y = None
        task_type = "binary_classification"
    else:
        y_col = "target_value" if TASK_TYPES[task] == "regression" else "label"
        y = pd.to_numeric(release[y_col], errors="coerce")
        if TASK_TYPES[task] != "regression":
            y = y.astype(int)
        task_type = TASK_TYPES[task]
    x_full = x_by_id.loc[release["row_id"].astype(str), cols]
    for idx in range(n):
        try:
            boot_idx = rng.integers(0, len(release), size=len(release))
            if task == PHASE_TASK:
                # Phase labels contain unknown/NaN entries. Use seed perturbation only for phase
                # ensembles so label-wise known-row masks remain well defined.
                label_pipelines = train_phase_label_pipelines(
                    model_name,
                    params,
                    seed + idx + 1,
                    release,
                    x_by_id,
                    cols,
                )
                artifact = {"label_pipelines": label_pipelines, "features": cols, "member": idx}
            else:
                pipe = make_pipeline(model_name, task_type, params, random_state=seed + idx + 1).pipeline
                pipe.fit(x_full.iloc[boot_idx], y.iloc[boot_idx])
                artifact = {"pipeline": pipe, "features": cols, "member": idx}
            path = task_dir / f"member_{idx:02d}.joblib"
            joblib.dump(artifact, path)
            members.append(path.as_posix())
        except Exception as exc:
            failures.append(failure_row(task, panel, model_name, f"ensemble_{idx}", exc))
    if len(members) < min_n:
        failures.append(failure_row(task, panel, model_name, "ensemble", RuntimeError("fewer than minimum ensemble members")))
    (task_dir / "ensemble_manifest.json").write_text(
        json.dumps({"task": task, "panel": panel, "model": model_name, "members": members}, indent=2),
        encoding="utf-8",
    )
    return len(members), task_dir, failures


def train_phase_label_pipelines(
    model_name: str,
    params: dict[str, Any],
    seed: int,
    release: pd.DataFrame,
    x_by_id: pd.DataFrame,
    cols: list[str],
) -> dict[str, Any]:
    label_pipelines: dict[str, Any] = {}
    for label in [c for c in PHASE_LABELS if c in release.columns]:
        known = release[release[label].notna()]
        if known.empty:
            continue
        y = pd.to_numeric(known[label], errors="coerce").astype(int)
        if y.nunique() < 2:
            continue
        x_label = x_by_id.loc[known["row_id"].astype(str), cols]
        pipe = make_pipeline(model_name, "binary_classification", params, random_state=seed).pipeline
        pipe.fit(x_label, y)
        label_pipelines[label] = pipe
    if not label_pipelines:
        raise ValueError("No phase labels had sufficient known positive/negative support.")
    return label_pipelines


def frozen_params(reg: dict[str, Any]) -> tuple[dict[str, Any], int]:
    payload = load_frozen_params(Path(reg["selected_best_params_path"]))
    params = payload["params"]
    seed = int(params.pop("_stability_seed", 0)) + 8100
    return params, seed


def pipeline_audit(task: str, panel: str, model: str, full: str, ensemble: str) -> dict[str, Any]:
    return {
        "task": task,
        "model": model,
        "panel": panel,
        "full_data_model_trained": full,
        "ensemble_trained": ensemble,
        "calibrator_built": "pending",
        "ood_reference_built": "pending",
        "imputer_inside_pipeline": "yes",
        "scaler_inside_pipeline": "yes" if model in LINEAR_OR_SVM else "not_applicable",
        "feature_selection_used": "no",
        "hyperparameter_tuning_used": "no",
        "raw_dataset_used": "no",
        "X_all_active_used": "yes",
        "frozen_params_used": "yes",
        "resampling_used": "no",
        "deployment_only": "yes",
    }


def failure_row(task, panel, model, stage, exc) -> dict[str, str]:
    return {
        "task": task,
        "panel": panel,
        "model": model,
        "stage": stage,
        "error_type": type(exc).__name__,
        "error_message": str(exc),
    }


def write_training_summary(registry: pd.DataFrame, failures: pd.DataFrame) -> None:
    lines = [
        "# Deployment training summary",
        "",
        "- Track C deployment models were trained on all trusted release rows.",
        "- Frozen configs from `final_candidate_config_registry_v3.csv` were used.",
        "- No tuning or model selection occurred.",
        "- Deployment training metrics are not benchmark metrics.",
        "- Uncertainty and OOD artifacts are for candidate screening risk control.",
        "- Candidate screening has not yet been performed.",
        "- `dataset/` was not modified.",
        "",
        f"- Models trained: {len(registry)}.",
        f"- Failure rows: {len(failures)}.",
    ]
    (REPORTS / "deployment_training_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def model_card_lines(task, panel, model_name, reg, rows, feature_count, ensemble_size):
    return [
        f"## {task}",
        "",
        f"- Feature panel: `{panel}`.",
        f"- Model: `{model_name}`.",
        f"- Frozen params path: `{reg['selected_best_params_path']}`.",
        f"- Release rows used: {rows}.",
        f"- Active features: {feature_count}.",
        f"- Ensemble size: {ensemble_size}.",
        "- Calibrator status: built in S6 calibration stage.",
        "- OOD reference status: built in S6 calibration stage.",
        "- Caveat: deployment model, not benchmark performance.",
        "",
    ]
