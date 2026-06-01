from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd

from hea_v7.calibration import IdentityCalibrator
from hea_v7.contracts import CONFIGS, DATA, REPORTS, load_yaml
from hea_v7.deployment_models import CALIBRATOR_DIR, ENSEMBLE_DIR, MODEL_DIR, OOD_DIR
from hea_v7.deployment_predict import align_features
from hea_v7.dev_tuning import PHASE_TASK, positive_scores
from hea_v7.dilution import EFFECTIVE_ELEMENTS, write_dilution_grid
from hea_v7.feature_bank import (
    x_comp,
    x_feconicralti_mechanism,
    x_phys_basic,
    x_processing_context,
    x_thermo_heuristic,
)
from hea_v7.phase_labels import PHASE_LABELS


TASKS = [
    "performance_hv_regression",
    "performance_hv_high_cls",
    "performance_ys_high_cls",
    "performance_uts_high_cls",
    "performance_elong_good_cls",
    "phase_risk_internal",
]


def score_candidates() -> dict[str, pd.DataFrame]:
    dilution_grid = write_dilution_grid()
    predictions = build_candidate_predictions(dilution_grid)
    components = build_score_components(predictions)
    predictions.to_csv(REPORTS / "candidate_prediction_summary.csv", index=False)
    components.to_csv(REPORTS / "candidate_score_components.csv", index=False)
    failures = pd.DataFrame(columns=["candidate_id", "dilution_level", "stage", "error_type", "error_message"])
    failures.to_csv(REPORTS / "candidate_failures.csv", index=False)
    return {"predictions": predictions, "components": components, "failures": failures}


def build_candidate_predictions(dilution_grid: pd.DataFrame) -> pd.DataFrame:
    base = dilution_grid.copy()
    task_outputs = []
    for task in TASKS:
        chunks = []
        for start in range(0, len(base), 20000):
            part = base.iloc[start : start + 20000].reset_index(drop=True)
            features = candidate_features_for_task(task, part)
            chunks.append(predict_task(task, features, part))
        task_outputs.append(pd.concat(chunks, ignore_index=True))
    merged = base[["candidate_id", "dilution_level"]].copy()
    for out in task_outputs:
        merged = merged.merge(out, on=["candidate_id", "dilution_level"], how="left")
    merged["aggregate_OOD_level"] = merged[[c for c in merged.columns if c.endswith("_OOD_level")]].apply(worst_ood, axis=1)
    uncertainty_cols = [c for c in merged.columns if c.endswith("_uncertainty")]
    merged["aggregate_uncertainty_score"] = merged[uncertainty_cols].max(axis=1)
    return merged


def candidate_features_for_task(task: str, dilution_grid: pd.DataFrame) -> pd.DataFrame:
    active = pd.read_csv(DATA / "features" / task / "feature_activation_manifest.csv")
    active = active[active["active_for_modeling"].astype(str).str.lower().isin(["true", "1"])]
    cols = active["feature_name"].tolist()
    all_elements = sorted({name.replace("at_", "") for name in cols if name.startswith("at_")} | set(EFFECTIVE_ELEMENTS))
    release = release_like(dilution_grid)
    release_ids = release["row_id"].astype(str)
    cfg = load_yaml(CONFIGS / "feature_sets.yaml")
    frames = [
        x_comp(release, release_ids, all_elements),
        x_phys_basic(release, release_ids, all_elements),
        x_thermo_heuristic(release, release_ids, all_elements),
        x_feconicralti_mechanism(release, release_ids),
        x_processing_context(release, release_ids, cfg),
    ]
    x_all = pd.concat([frame.set_index("release_row_id") for frame in frames], axis=1).reset_index()
    for col in cols:
        if col not in x_all.columns:
            x_all[col] = np.nan
    return pd.concat([dilution_grid[["candidate_id", "dilution_level"]].reset_index(drop=True), x_all[["release_row_id", *cols]].reset_index(drop=True)], axis=1)


def release_like(dilution_grid: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for idx, row in dilution_grid.iterrows():
        item = {
            "row_id": f"{row.candidate_id}__d{float(row.dilution_level):.2f}",
            "processing_method": "UNKNOWN",
            "test_temperature": np.nan,
            "element_set_signature": "-".join([el for el in EFFECTIVE_ELEMENTS if float(row.get(el, 0.0)) > 0]),
        }
        for el in EFFECTIVE_ELEMENTS:
            item[f"at_frac_{el}"] = float(row.get(el, 0.0)) / 100.0
        rows.append(item)
    return pd.DataFrame(rows)


def predict_task(task: str, features: pd.DataFrame, dilution_grid: pd.DataFrame) -> pd.DataFrame:
    model_path = next(MODEL_DIR.glob(f"{task}__*.joblib"))
    artifact = joblib.load(model_path)
    cols = artifact["features"]
    x = align_features(features, cols)
    out = features[["candidate_id", "dilution_level"]].copy()
    if task == "performance_hv_regression":
        pred = artifact["pipeline"].predict(x)
        ens = ensemble_predictions(task, x, regression=True)
        residual = load_residual_interval()
        out["HV_pred"] = pred
        out["HV_interval_q90"] = residual.get("q90", np.nan)
        out["performance_hv_regression_uncertainty"] = np.nanstd(ens, axis=0) if ens.size else np.nan
    elif task == PHASE_TASK:
        phase = phase_predictions(artifact, x)
        for label, values in phase.items():
            out[f"{label}_probability"] = values
        ens_unc = phase_ensemble_uncertainty(task, x)
        out["phase_risk_internal_uncertainty"] = ens_unc
    else:
        score = positive_scores(artifact["pipeline"], x)
        cal = load_probability_calibrator(task)
        calibrated = np.clip(cal.predict(score), 0.0, 1.0)
        name = task.replace("performance_", "").replace("_cls", "")
        out[f"{name}_probability"] = calibrated
        ens = ensemble_predictions(task, x, regression=False)
        out[f"{task}_uncertainty"] = np.nanstd(ens, axis=0) if ens.size else np.nan
    ood = joblib.load(OOD_DIR / f"{task}_ood_reference.joblib")
    ood_scores = ood.score(align_features(features, ood.feature_columns))
    out[f"{task}_OOD_score"] = ood_scores["knn_distance"]
    out[f"{task}_OOD_level"] = ood_scores["ood_level"]
    return out


def ensemble_predictions(task: str, x: pd.DataFrame, regression: bool) -> np.ndarray:
    task_dir = ENSEMBLE_DIR / task
    preds = []
    for path in sorted(task_dir.glob("member_*.joblib")):
        artifact = joblib.load(path)
        if "pipeline" not in artifact:
            continue
        preds.append(artifact["pipeline"].predict(x) if regression else positive_scores(artifact["pipeline"], x))
    return np.asarray(preds, dtype=float)


def phase_predictions(artifact: dict[str, Any], x: pd.DataFrame) -> dict[str, np.ndarray]:
    return {label: positive_scores(pipe, x) for label, pipe in artifact["label_pipelines"].items()}


def phase_ensemble_uncertainty(task: str, x: pd.DataFrame) -> np.ndarray:
    label_member_means = []
    for path in sorted((ENSEMBLE_DIR / task).glob("member_*.joblib")):
        artifact = joblib.load(path)
        if "label_pipelines" not in artifact:
            continue
        label_scores = [positive_scores(pipe, x) for pipe in artifact["label_pipelines"].values()]
        if label_scores:
            label_member_means.append(np.nanmean(label_scores, axis=0))
    arr = np.asarray(label_member_means, dtype=float)
    return np.nanstd(arr, axis=0) if arr.size else np.full(len(x), np.nan)


def load_residual_interval() -> dict[str, float]:
    path = CALIBRATOR_DIR / "performance_hv_regression_conformal_residuals.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def load_probability_calibrator(task: str):
    path = CALIBRATOR_DIR / f"{task}_probability_calibrator.joblib"
    return joblib.load(path) if path.exists() else IdentityCalibrator("missing")


def worst_ood(row: pd.Series) -> str:
    order = {"in_domain": 0, "near_domain": 1, "out_of_domain": 2, "extreme_ood": 3}
    values = [str(v) for v in row.dropna().tolist()]
    return max(values, key=lambda v: order.get(v, -1)) if values else "unknown"


def build_score_components(pred: pd.DataFrame) -> pd.DataFrame:
    cfg = load_yaml(CONFIGS / "candidate_scoring.yaml")
    out = pred.copy()
    out["hv_regression_score"] = normalize(out["HV_pred"])
    out["hv_high_probability"] = out["hv_high_probability"]
    out["ys_high_probability"] = out["ys_high_probability"]
    out["uts_high_probability"] = out["uts_high_probability"]
    out["elong_good_probability"] = out["elong_good_probability"]
    phase_weights = cfg["phase_risk_components"]
    out["phase_risk_penalty_raw"] = sum(
        phase_weights[name] * out.get(f"{name}_probability", 0.0) for name in phase_weights
    )
    out["phase_risk_penalty"] = out["phase_risk_penalty_raw"].clip(0, 1)
    out["ood_penalty"] = out["aggregate_OOD_level"].map(cfg["ood_penalty_levels"]).fillna(1.0)
    out["uncertainty_penalty"] = normalize(out["aggregate_uncertainty_score"])
    prop = cfg["property_score_components"]
    risk = cfg["risk_penalty_components"]
    out["property_score"] = (
        prop["hv_regression_score"]["weight"] * out["hv_regression_score"]
        + prop["hv_high_probability"]["weight"] * out["hv_high_probability"]
        + prop["ys_high_probability"]["weight"] * out["ys_high_probability"]
        + prop["uts_high_probability"]["weight"] * out["uts_high_probability"]
        + prop["elong_good_probability"]["weight"] * out["elong_good_probability"]
    )
    out["risk_penalty_no_dilution"] = (
        risk["phase_risk_penalty"]["weight"] * out["phase_risk_penalty"]
        + risk["ood_penalty"]["weight"] * out["ood_penalty"]
        + risk["uncertainty_penalty"]["weight"] * out["uncertainty_penalty"]
    )
    out["total_score_pre_dilution"] = out["property_score"] - out["risk_penalty_no_dilution"]
    out = add_dilution_penalty(out, risk["dilution_instability_penalty"]["weight"])
    return out


def add_dilution_penalty(df: pd.DataFrame, weight: float) -> pd.DataFrame:
    rows = []
    drops = {}
    for cid, group in df.groupby("candidate_id"):
        d0 = float(group[group["dilution_level"].eq(0.0)]["total_score_pre_dilution"].iloc[0])
        worst = float(group["total_score_pre_dilution"].min())
        drops[cid] = max(0.0, d0 - worst)
    drop_series = pd.Series(drops)
    norm_drop = normalize(drop_series)
    for row in df.to_dict(orient="records"):
        row["dilution_instability_raw"] = drops[row["candidate_id"]]
        row["dilution_instability_penalty"] = float(norm_drop.loc[row["candidate_id"]])
        row["risk_penalty"] = row["risk_penalty_no_dilution"] + weight * row["dilution_instability_penalty"]
        row["total_score"] = row["property_score"] - row["risk_penalty"]
        rows.append(row)
    return pd.DataFrame(rows)


def normalize(values) -> pd.Series:
    s = pd.Series(values, dtype=float)
    lo, hi = float(s.min()), float(s.max())
    if not np.isfinite(lo) or not np.isfinite(hi) or hi == lo:
        return pd.Series(np.zeros(len(s)), index=s.index)
    return (s - lo) / (hi - lo)
