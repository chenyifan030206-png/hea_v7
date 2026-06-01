from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd

from hea_v7.calibration import brier_safe, calibration_bins, fit_probability_calibrator, IdentityCalibrator
from hea_v7.contracts import DATA, REPORTS
from hea_v7.deployment_models import CALIBRATOR_DIR, OOD_DIR, REGISTRY_PATH, prepare_deployment_dirs
from hea_v7.deployment_predict import write_deployment_manifest
from hea_v7.dev_tuning import PHASE_TASK, load_xy
from hea_v7.ood import fit_ood_reference
from hea_v7.phase_labels import PHASE_LABELS


OOF_ROOT = Path("outputs") / "final_benchmark" / "oof_predictions"


def build_uncertainty_ood_calibration() -> dict[str, pd.DataFrame]:
    prepare_deployment_dirs()
    registry = pd.read_csv(REGISTRY_PATH)
    uncertainty_rows: list[dict[str, Any]] = []
    probability_rows: list[dict[str, Any]] = []
    ood_rows: list[dict[str, Any]] = []
    threshold_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    audit_updates: dict[str, dict[str, str]] = {}

    for reg in registry.to_dict(orient="records"):
        task = reg["task"]
        panel = reg["selected_panel"]
        model = reg["selected_model"]
        try:
            oof = read_oof(task, panel, model)
            if task == "performance_hv_regression":
                uncertainty_rows.append(build_regression_residual_calibrator(task, oof))
                audit_updates[task] = {"calibrator_built": "yes"}
            elif task == PHASE_TASK:
                probability_rows.extend(build_phase_calibrators(task, oof))
                audit_updates[task] = {"calibrator_built": "yes"}
            else:
                probability_rows.append(build_binary_calibrator(task, oof))
                audit_updates[task] = {"calibrator_built": "yes"}
        except Exception as exc:
            failures.append(failure_row(task, "calibration", exc))
            audit_updates.setdefault(task, {})["calibrator_built"] = "failed"
        try:
            release, x_by_id, cols = load_xy(task, panel)
            x = x_by_id.loc[release["row_id"].astype(str), cols]
            ref, summary = fit_ood_reference(task, x, release, cols)
            joblib.dump(ref, OOD_DIR / f"{task}_ood_reference.joblib")
            ood_rows.append(
                {
                    "task": task,
                    "panel": panel,
                    "n_rows": len(release),
                    "n_features": len(cols),
                    "notes": ref.notes,
                    **summary,
                }
            )
            threshold_rows.append({"task": task, **ref.thresholds})
            audit_updates.setdefault(task, {})["ood_reference_built"] = "yes"
        except Exception as exc:
            failures.append(failure_row(task, "ood", exc))
            audit_updates.setdefault(task, {})["ood_reference_built"] = "failed"

    uncertainty = pd.DataFrame(uncertainty_rows)
    probability = pd.DataFrame(probability_rows)
    ood_summary = pd.DataFrame(ood_rows)
    thresholds = pd.DataFrame(threshold_rows)
    failures_df = pd.DataFrame(failures, columns=["task", "stage", "error_type", "error_message"])

    uncertainty.to_csv(REPORTS / "deployment_uncertainty_calibration.csv", index=False)
    probability.to_csv(REPORTS / "deployment_probability_calibration.csv", index=False)
    ood_summary.to_csv(REPORTS / "deployment_ood_reference_summary.csv", index=False)
    thresholds.to_csv(REPORTS / "deployment_ood_thresholds.csv", index=False)
    append_failures(failures_df)
    update_pipeline_audit(audit_updates)
    write_deployment_manifest()
    return {
        "uncertainty": uncertainty,
        "probability": probability,
        "ood_summary": ood_summary,
        "thresholds": thresholds,
        "failures": failures_df,
    }


def read_oof(task: str, panel: str, model: str) -> pd.DataFrame:
    return pd.read_csv(OOF_ROOT / f"{task}__{panel}__{model}.csv")


def build_regression_residual_calibrator(task: str, oof: pd.DataFrame) -> dict[str, Any]:
    residual = (pd.to_numeric(oof["y_true"], errors="coerce") - pd.to_numeric(oof["y_pred"], errors="coerce")).abs()
    payload = {
        "task": task,
        "q80": float(residual.quantile(0.80)),
        "q90": float(residual.quantile(0.90)),
        "q95": float(residual.quantile(0.95)),
        "n_oof": int(residual.notna().sum()),
    }
    (CALIBRATOR_DIR / f"{task}_conformal_residuals.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


def build_binary_calibrator(task: str, oof: pd.DataFrame) -> dict[str, Any]:
    y = pd.to_numeric(oof["y_true"], errors="coerce")
    score = pd.to_numeric(oof["y_score"], errors="coerce")
    calibrator, method, status = fit_probability_calibrator(y, score)
    joblib.dump(calibrator, CALIBRATOR_DIR / f"{task}_probability_calibrator.joblib")
    bins = calibration_bins(y, score)
    if not bins.empty:
        bins.to_csv(CALIBRATOR_DIR / f"{task}_calibration_bins.csv", index=False)
    return {
        "task": task,
        "label": "",
        "calibrator_method": method,
        "status": status,
        "brier_score": brier_safe(y, score),
        "n_oof": int(y.notna().sum()),
        "positive_count": int(y.sum()),
        "negative_count": int((1 - y).sum()),
    }


def build_phase_calibrators(task: str, oof: pd.DataFrame) -> list[dict[str, Any]]:
    calibrators = {}
    rows = []
    for label, group in oof.groupby("label"):
        y = pd.to_numeric(group["y_true"], errors="coerce")
        score = pd.to_numeric(group["y_score"], errors="coerce")
        calibrator, method, status = fit_probability_calibrator(y, score)
        calibrators[label] = calibrator
        rows.append(
            {
                "task": task,
                "label": label,
                "calibrator_method": method,
                "status": status,
                "brier_score": brier_safe(y, score),
                "n_oof": int(y.notna().sum()),
                "positive_count": int(y.sum()),
                "negative_count": int((1 - y).sum()),
            }
        )
    if not calibrators:
        calibrators = {label: IdentityCalibrator("missing_oof") for label in PHASE_LABELS}
    joblib.dump(calibrators, CALIBRATOR_DIR / "phase_risk_internal_label_calibrators.joblib")
    return rows


def append_failures(new_failures: pd.DataFrame) -> None:
    path = REPORTS / "deployment_failures.csv"
    old = pd.read_csv(path) if path.exists() and path.stat().st_size else pd.DataFrame()
    combined = pd.concat([old, new_failures], ignore_index=True)
    combined.to_csv(path, index=False)


def update_pipeline_audit(updates: dict[str, dict[str, str]]) -> None:
    path = REPORTS / "deployment_pipeline_audit.csv"
    audit = pd.read_csv(path)
    for task, values in updates.items():
        for col, value in values.items():
            audit.loc[audit["task"].eq(task), col] = value
    audit.to_csv(path, index=False)


def failure_row(task, stage, exc):
    return {
        "task": task,
        "stage": stage,
        "error_type": type(exc).__name__,
        "error_message": str(exc),
    }
