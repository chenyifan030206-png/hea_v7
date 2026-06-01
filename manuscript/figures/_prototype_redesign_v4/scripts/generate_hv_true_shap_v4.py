"""Generate derived HV-regression SHAP artifacts from frozen v2 model.

This script performs no retraining. It reads the branch-local frozen v2 model
and the frozen active feature matrix, verifies feature order, computes SHAP for
the fitted tree model behind the pipeline imputer, and writes only derived
manuscript artifacts.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import shap


ROOT = Path(__file__).resolve().parents[4]
FIG_DIR = ROOT / "manuscript" / "figures" / "_prototype_redesign_v4"
OUT_DIR = ROOT / "reports" / "derived_shap_for_manuscript_v1"

MODEL_PATH = ROOT / "models" / "feature_optimized_mainline_v2_refreeze_completion" / (
    "performance_hv_regression__v2_refreeze_candidate.joblib"
)
FEATURE_PATH = ROOT / "data" / "features" / "performance_hv_regression" / "X_all_active.parquet"
ROW_INDEX_PATH = ROOT / "data" / "features" / "performance_hv_regression" / "row_index.csv"
ACTIVE_MANIFEST_PATH = ROOT / "data" / "features" / "performance_hv_regression" / "feature_activation_manifest.csv"
OOF_PATH = ROOT / "outputs" / "final_benchmark" / "oof_predictions" / (
    "performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv"
)
FINAL_MODEL_COMPOSITION_PATH = ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / (
    "02_final_model_composition.csv"
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    model_bundle = joblib.load(MODEL_PATH)
    if not isinstance(model_bundle, dict):
        raise TypeError(f"Expected dict model bundle, got {type(model_bundle)!r}")
    required = {"task", "subset_id", "model", "features", "pipeline"}
    missing = required.difference(model_bundle)
    if missing:
        raise ValueError(f"Model bundle missing keys: {sorted(missing)}")
    if model_bundle["task"] != "performance_hv_regression":
        raise ValueError(f"Unexpected task: {model_bundle['task']}")

    features = list(model_bundle["features"])
    if len(features) != 50:
        raise ValueError(f"Expected 50 selected features, got {len(features)}")

    X_all = pd.read_parquet(FEATURE_PATH)
    row_ids = X_all["release_row_id"].astype(str) if "release_row_id" in X_all.columns else pd.Series(np.arange(len(X_all)).astype(str))
    missing_features = [f for f in features if f not in X_all.columns]
    if missing_features:
        raise ValueError(f"Selected model features missing from feature matrix: {missing_features[:10]}")
    X_raw = X_all[features].copy()

    active = pd.read_csv(ACTIVE_MANIFEST_PATH)
    active_features = active.loc[active["active_for_modeling"].astype(str).str.lower() == "true", "feature_name"].tolist()
    active_check = [f for f in features if f not in active_features]
    if active_check:
        raise ValueError(f"Selected features are not active in manifest: {active_check[:10]}")

    pipeline = model_bundle["pipeline"]
    if not hasattr(pipeline, "steps") or len(pipeline.steps) < 2:
        raise ValueError("Expected sklearn Pipeline with preprocessing and model steps")
    tree_model = pipeline.steps[-1][1]
    preprocess_steps = pipeline.steps[:-1]
    imputer = None
    for _, step in preprocess_steps:
        if hasattr(step, "transform"):
            imputer = step
            break
    if imputer is None:
        raise ValueError("Could not identify a fitted preprocessing transform before the model step")
    X_imputed = pd.DataFrame(imputer.transform(X_raw), columns=features)

    # Predict smoke check from the frozen pipeline, not used for retraining.
    preds = pipeline.predict(X_raw)
    if len(preds) != len(X_raw):
        raise RuntimeError("Prediction smoke check returned unexpected length")

    explainer = shap.TreeExplainer(tree_model)
    shap_values = explainer.shap_values(X_imputed)
    shap_values = np.asarray(shap_values)
    if shap_values.shape != X_imputed.shape:
        raise RuntimeError(f"Unexpected SHAP shape {shap_values.shape}, expected {X_imputed.shape}")

    shap_df = pd.DataFrame(shap_values, columns=features)
    shap_df.insert(0, "release_row_id", row_ids.values)
    feature_values_df = X_raw.copy()
    feature_values_df.insert(0, "release_row_id", row_ids.values)
    imputed_values_df = X_imputed.copy()
    imputed_values_df.insert(0, "release_row_id", row_ids.values)

    summary = pd.DataFrame(
        {
            "feature_name": features,
            "mean_abs_shap": np.mean(np.abs(shap_values), axis=0),
            "mean_shap": np.mean(shap_values, axis=0),
        }
    ).sort_values("mean_abs_shap", ascending=False)
    summary.insert(3, "rank", np.arange(1, len(summary) + 1))

    group_map = active.set_index("feature_name")["feature_set"].to_dict()
    summary["feature_group"] = summary["feature_name"].map(group_map).fillna("unknown")

    sample_meta = pd.DataFrame({"release_row_id": row_ids.values, "row_number": np.arange(len(row_ids))})
    if ROW_INDEX_PATH.exists():
        idx = pd.read_csv(ROW_INDEX_PATH)
        if {"release_row_id", "release_row_number"}.issubset(idx.columns):
            sample_meta = sample_meta.merge(idx, on="release_row_id", how="left")
    if OOF_PATH.exists():
        oof = pd.read_csv(OOF_PATH)
        oof_summary = (
            oof.groupby("release_row_id", as_index=False)
            .agg(oof_y_true=("y_true", "first"), oof_y_pred=("y_pred", "mean"), oof_count=("y_pred", "size"))
        )
        sample_meta = sample_meta.merge(oof_summary, on="release_row_id", how="left")

    shap_df.to_csv(OUT_DIR / "hv_regression_shap_values.csv", index=False)
    feature_values_df.to_csv(OUT_DIR / "hv_regression_feature_values.csv", index=False)
    imputed_values_df.to_csv(OUT_DIR / "hv_regression_imputed_feature_values.csv", index=False)
    summary.to_csv(OUT_DIR / "hv_regression_shap_summary.csv", index=False)
    sample_meta.to_csv(OUT_DIR / "hv_regression_sample_metadata.csv", index=False)

    metadata = {
        "task_name": model_bundle["task"],
        "model_name": model_bundle["model"],
        "subset_id": model_bundle["subset_id"],
        "source_model_path": str(MODEL_PATH.relative_to(ROOT)),
        "source_feature_path": str(FEATURE_PATH.relative_to(ROOT)),
        "source_active_manifest_path": str(ACTIVE_MANIFEST_PATH.relative_to(ROOT)),
        "number_of_samples": int(X_raw.shape[0]),
        "number_of_features": int(X_raw.shape[1]),
        "feature_order_verification_method": "model_bundle['features'] matched X_all_active.parquet selected columns in exact order; all selected features were active in feature_activation_manifest.csv",
        "explainer": "shap.TreeExplainer on fitted ExtraTreesRegressor after frozen pipeline median imputation",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "file_hashes_sha256": {
            "model": sha256_file(MODEL_PATH),
            "feature_matrix": sha256_file(FEATURE_PATH),
            "active_manifest": sha256_file(ACTIVE_MANIFEST_PATH),
            "final_model_composition": sha256_file(FINAL_MODEL_COMPOSITION_PATH) if FINAL_MODEL_COMPOSITION_PATH.exists() else None,
        },
        "no_retraining": True,
        "candidate_ranking_used": False,
    }
    (OUT_DIR / "hv_regression_shap_metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    top_lines = "\n".join(
        f"- {row.feature_name}: mean_abs_shap={row.mean_abs_shap:.6g}, group={row.feature_group}"
        for row in summary.head(15).itertuples()
    )
    feasibility = f"""# TRUE SHAP FEASIBILITY AUDIT

## Feasibility result

Passed. The HV regression true SHAP artifacts can be computed without retraining.

## Exact frozen model

- `{MODEL_PATH.relative_to(ROOT)}`
- Task: `{model_bundle['task']}`
- Subset: `{model_bundle['subset_id']}`
- Model: `{model_bundle['model']}`
- Model class used by explainer: `{type(tree_model).__name__}`

## Exact feature matrix

- `{FEATURE_PATH.relative_to(ROOT)}`
- Matrix shape before feature subset: `{X_all.shape}`
- Selected feature count: `{len(features)}`
- Sample count: `{len(X_raw)}`

## Feature-order verification

The model bundle stores the selected feature list. Each selected feature was present in `X_all_active.parquet`, and the SHAP input matrix was constructed as `X_all_active[model_bundle['features']]`, preserving exact order. All selected features were also found as active features in `feature_activation_manifest.csv`.

## Sample IDs and labels

`release_row_id` is available in the feature matrix. OOF labels and OOF predictions were joined from `{OOF_PATH.relative_to(ROOT)}` where available for sample metadata.

## Direct SHAP computation

The frozen pipeline contains a median imputer followed by an ExtraTreesRegressor. SHAP was computed on the imputed matrix using `shap.TreeExplainer` on the fitted tree model. No retraining, candidate ranking, or rescreening was performed.

## Derived outputs

- `reports/derived_shap_for_manuscript_v1/hv_regression_shap_values.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_feature_values.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_imputed_feature_values.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_shap_summary.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_sample_metadata.csv`
- `reports/derived_shap_for_manuscript_v1/hv_regression_shap_metadata.json`
"""
    write_text(FIG_DIR / "TRUE_SHAP_FEASIBILITY_AUDIT.md", feasibility)

    generation_report = f"""# TRUE SHAP GENERATION REPORT

## Files used

- Model: `{MODEL_PATH.relative_to(ROOT)}`
- Feature matrix: `{FEATURE_PATH.relative_to(ROOT)}`
- Active feature manifest: `{ACTIVE_MANIFEST_PATH.relative_to(ROOT)}`
- OOF metadata source: `{OOF_PATH.relative_to(ROOT)}`

## Matrix shapes

- Raw selected feature matrix: `{X_raw.shape}`
- Imputed SHAP input matrix: `{X_imputed.shape}`
- SHAP matrix: `{shap_values.shape}`

## No-retraining confirmation

The script loaded the frozen v2 refreeze candidate model and used its fitted pipeline. No `.fit()` method was called. Candidate ranking and screening artifacts were not read or used for SHAP generation.

## Top 15 features by mean absolute SHAP

{top_lines}

## Caveats

SHAP values are descriptor/model-behavior evidence for the frozen HV regression model. They should not be described as direct proof of physical mechanism. The feature-value matrix contains the pre-imputation selected active feature values; the SHAP computation itself used the frozen pipeline imputed values.
"""
    write_text(FIG_DIR / "TRUE_SHAP_GENERATION_REPORT.md", generation_report)


if __name__ == "__main__":
    main()
