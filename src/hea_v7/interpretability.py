from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.metrics import average_precision_score, r2_score

from hea_v7.contracts import DATA, REPORTS
from hea_v7.deployment_models import MODEL_DIR
from hea_v7.dev_tuning import PHASE_TASK, load_xy, positive_scores
from hea_v7.phase_labels import PHASE_LABELS
from hea_v7.refined_tuning import TASK_TYPES


OUT_ROOT = Path("outputs") / "interpretability"
SHAP_DIR = OUT_ROOT / "shap"
PERM_DIR = OUT_ROOT / "permutation"
FIG_DIR = OUT_ROOT / "figures"

GROUP_RENAME = {
    "X_comp": "X_comp",
    "X_phys_basic": "X_phys_basic",
    "X_thermo_heuristic": "X_thermo_active",
    "X_feconicralti_mechanism": "X_feconicralti_mechanism",
    "X_processing_context": "X_processing_context",
}


def run_interpretability_audit() -> dict[str, pd.DataFrame]:
    prepare_dirs()
    registry = pd.read_csv(REPORTS / "deployment_model_registry.csv")
    shap_rows: list[dict[str, Any]] = []
    permutation_rows: list[dict[str, Any]] = []
    ablation_rows: list[dict[str, Any]] = []
    for row in registry.to_dict(orient="records"):
        task = row["task"]
        panel = row["panel"]
        model = row["model"]
        release, x_by_id, cols = load_xy(task, panel)
        x = x_by_id.loc[release["row_id"].astype(str), cols]
        groups = feature_groups(task)
        artifact = joblib.load(row["model_path"])
        shap_rows.extend(compute_model_importance(task, model, artifact, x, cols, groups))
        permutation_rows.extend(compute_permutation_importance(task, model, artifact, release, x, cols, groups))
    shap_global = pd.DataFrame(shap_rows)
    shap_group = aggregate_group_importance(shap_global)
    permutation = pd.DataFrame(permutation_rows)
    ablation = build_ablation_audit()
    shap_global.to_csv(REPORTS / "shap_global_importance.csv", index=False)
    shap_group.to_csv(REPORTS / "shap_group_importance.csv", index=False)
    permutation.to_csv(REPORTS / "permutation_importance_summary.csv", index=False)
    ablation.to_csv(REPORTS / "feature_group_ablation_audit.csv", index=False)
    write_interpretability_summary(shap_global, shap_group, permutation)
    write_limitations()
    return {
        "shap_global": shap_global,
        "shap_group": shap_group,
        "permutation": permutation,
        "ablation": ablation,
    }


def prepare_dirs() -> None:
    for path in [OUT_ROOT, SHAP_DIR, PERM_DIR, FIG_DIR]:
        path.mkdir(parents=True, exist_ok=True)


def feature_groups(task: str) -> dict[str, str]:
    manifest = pd.read_csv(DATA / "features" / task / "feature_activation_manifest.csv")
    active = manifest[manifest["active_for_modeling"].astype(str).str.lower().isin(["true", "1"])]
    return {
        row["feature_name"]: GROUP_RENAME.get(row["feature_set"], row["feature_set"])
        for row in active.to_dict(orient="records")
    }


def compute_model_importance(task, model, artifact, x, cols, groups) -> list[dict[str, Any]]:
    sample = x.sample(n=min(1000, len(x)), random_state=7601) if len(x) > 1000 else x.copy()
    try:
        import shap

        rows = shap_importance(task, model, artifact, sample, cols, groups, shap)
        if rows:
            return rows
    except Exception as exc:
        shap_error = f"SHAP fallback: {type(exc).__name__}: {exc}"
    else:
        shap_error = "SHAP fallback: empty SHAP output"
    return fallback_importance(task, model, artifact, cols, groups, shap_error)


def shap_importance(task, model, artifact, x, cols, groups, shap_module) -> list[dict[str, Any]]:
    if task == PHASE_TASK and "label_pipelines" in artifact:
        all_rows = []
        for label, pipe in artifact["label_pipelines"].items():
            all_rows.extend(tree_shap_rows(task, model, f"label={label}", pipe, x, cols, groups, shap_module))
        return all_rows
    return tree_shap_rows(task, model, "", artifact["pipeline"], x, cols, groups, shap_module)


def tree_shap_rows(task, model, note, pipe, x, cols, groups, shap_module) -> list[dict[str, Any]]:
    transformed = pipe[:-1].transform(x)
    estimator = pipe.named_steps["model"]
    explainer = shap_module.TreeExplainer(estimator)
    values = explainer.shap_values(transformed)
    if isinstance(values, list):
        arr = np.asarray(values[-1])
    else:
        arr = np.asarray(values)
        if arr.ndim == 3:
            arr = arr[:, :, -1]
    mean_abs = np.nanmean(np.abs(arr), axis=0)
    out_path = SHAP_DIR / f"{task}_{note.replace('=', '_').replace(';', '_') or 'model'}_shap_values.npy"
    np.save(out_path, arr)
    order = np.argsort(-mean_abs)
    return [
        {
            "task": task,
            "model": model,
            "feature": cols[idx],
            "mean_abs_shap": float(mean_abs[idx]),
            "shap_rank": int(rank + 1),
            "feature_group": groups.get(cols[idx], "unknown"),
            "sign_summary_if_available": sign_summary(arr[:, idx]),
            "notes": note or "TreeExplainer",
        }
        for rank, idx in enumerate(order)
    ]


def fallback_importance(task, model, artifact, cols, groups, note) -> list[dict[str, Any]]:
    if task == PHASE_TASK and "label_pipelines" in artifact:
        importances = []
        for label, pipe in artifact["label_pipelines"].items():
            est = pipe.named_steps["model"]
            if hasattr(est, "estimators_"):
                vals = np.nanmean([getattr(e, "feature_importances_", np.zeros(len(cols))) for e in est.estimators_], axis=0)
            else:
                vals = getattr(est, "feature_importances_", np.zeros(len(cols)))
            importances.append(vals)
        mean_abs = np.nanmean(importances, axis=0)
    else:
        est = artifact["pipeline"].named_steps["model"]
        mean_abs = getattr(est, "feature_importances_", np.zeros(len(cols)))
    order = np.argsort(-np.asarray(mean_abs))
    return [
        {
            "task": task,
            "model": model,
            "feature": cols[idx],
            "mean_abs_shap": float(mean_abs[idx]),
            "shap_rank": int(rank + 1),
            "feature_group": groups.get(cols[idx], "unknown"),
            "sign_summary_if_available": "not_available",
            "notes": note,
        }
        for rank, idx in enumerate(order)
    ]


def sign_summary(values: np.ndarray) -> str:
    mean_val = float(np.nanmean(values))
    if mean_val > 0:
        return "mean_positive"
    if mean_val < 0:
        return "mean_negative"
    return "near_zero"


def aggregate_group_importance(shap_global: pd.DataFrame) -> pd.DataFrame:
    rows = []
    if shap_global.empty:
        return pd.DataFrame()
    for (task, group), frame in shap_global.groupby(["task", "feature_group"]):
        total = float(frame["mean_abs_shap"].sum())
        task_total = float(shap_global[shap_global["task"].eq(task)]["mean_abs_shap"].sum())
        top = frame.sort_values("mean_abs_shap", ascending=False)["feature"].head(8).tolist()
        rows.append(
            {
                "task": task,
                "feature_group": group,
                "total_mean_abs_shap": total,
                "normalized_group_importance": total / task_total if task_total else np.nan,
                "top_features": ";".join(top),
                "interpretation_note": "Model-behavior importance only; not causal mechanism proof.",
            }
        )
    return pd.DataFrame(rows)


def compute_permutation_importance(task, model, artifact, release, x, cols, groups) -> list[dict[str, Any]]:
    sample_n = min(250, len(x))
    x_s = x.sample(n=sample_n, random_state=7602) if len(x) > sample_n else x.copy()
    release_by_id = release.set_index(release["row_id"].astype(str), drop=False)
    release_s = release_by_id.loc[x_s.index.astype(str)]
    rows = []
    try:
        if task == PHASE_TASK:
            return phase_permutation(task, model, artifact, release_s, x_s, cols, groups)
        y_col = "target_value" if TASK_TYPES[task] == "regression" else "label"
        y = pd.to_numeric(release_s[y_col], errors="coerce")
        scorer = "r2" if TASK_TYPES[task] == "regression" else "average_precision"
        result = permutation_importance(
            artifact["pipeline"],
            x_s,
            y.astype(int) if TASK_TYPES[task] != "regression" else y,
            scoring=scorer,
            n_repeats=3,
            random_state=7603,
        )
        order = np.argsort(-result.importances_mean)
        for rank, idx in enumerate(order[:40]):
            rows.append(
                {
                    "task": task,
                    "model": model,
                    "feature": cols[idx],
                    "feature_group": groups.get(cols[idx], "unknown"),
                    "permutation_importance_mean": float(result.importances_mean[idx]),
                    "permutation_importance_std": float(result.importances_std[idx]),
                    "rank": rank + 1,
                    "notes": "diagnostic-only; no model or feature changes",
                }
            )
    except Exception as exc:
        rows.append(
            {
                "task": task,
                "model": model,
                "feature": "",
                "feature_group": "",
                "permutation_importance_mean": np.nan,
                "permutation_importance_std": np.nan,
                "rank": np.nan,
                "notes": f"permutation failed: {type(exc).__name__}: {exc}",
            }
        )
    return rows


def phase_permutation(task, model, artifact, release, x, cols, groups) -> list[dict[str, Any]]:
    rows = []
    label = next((c for c in PHASE_LABELS if c in artifact["label_pipelines"] and release[c].notna().sum() > 10), None)
    if label is None:
        return rows
    known = release[release[label].notna()]
    x_known = x.loc[known.index]
    y = pd.to_numeric(known[label], errors="coerce").astype(int)
    if y.nunique() < 2:
        return rows
    pipe = artifact["label_pipelines"][label]
    baseline = average_precision_score(y, positive_scores(pipe, x_known))
    rng = np.random.default_rng(7604)
    for idx, col in enumerate(cols[: min(80, len(cols))]):
        values = []
        for _ in range(3):
            xp = x_known.copy()
            xp[col] = rng.permutation(xp[col].to_numpy())
            values.append(baseline - average_precision_score(y, positive_scores(pipe, xp)))
        rows.append(
            {
                "task": task,
                "model": model,
                "feature": col,
                "feature_group": groups.get(col, "unknown"),
                "permutation_importance_mean": float(np.mean(values)),
                "permutation_importance_std": float(np.std(values)),
                "rank": np.nan,
                "notes": f"phase diagnostic label={label}",
            }
        )
    out = pd.DataFrame(rows).sort_values("permutation_importance_mean", ascending=False)
    out["rank"] = np.arange(1, len(out) + 1)
    return out.to_dict(orient="records")


def build_ablation_audit() -> pd.DataFrame:
    metrics = []
    for path in [REPORTS / "dev_tuning_metrics.csv", REPORTS / "refined_tuning_metrics.csv", REPORTS / "stabilized_refined_tuning_metrics.csv"]:
        if path.exists() and path.stat().st_size:
            metrics.append(pd.read_csv(path))
    if not metrics:
        return pd.DataFrame()
    df = pd.concat(metrics, ignore_index=True)
    panels = ["A0_X_comp", "A1_X_comp_plus_phys", "A4_X_all_active"]
    rows = []
    for (task, panel), frame in df[df["panel"].isin(panels)].groupby(["task", "panel"]):
        metric = "R2" if TASK_TYPES.get(task) == "regression" else "PR_AUC"
        if task == PHASE_TASK:
            frame = frame[frame.get("label", "").eq("macro_valid_labels")]
            metric = "PR_AUC"
        value = pd.to_numeric(frame.get(metric), errors="coerce").mean()
        rows.append({"task": task, "panel": panel, "metric": metric, "metric_value": value})
    out = pd.DataFrame(rows)
    final_rows = []
    for task, frame in out.groupby("task"):
        a0 = metric_for_panel(frame, "A0_X_comp")
        a4 = metric_for_panel(frame, "A4_X_all_active")
        for row in frame.to_dict(orient="records"):
            final_rows.append(
                {
                    **row,
                    "delta_vs_A0": row["metric_value"] - a0 if pd.notna(a0) else np.nan,
                    "delta_vs_A4": row["metric_value"] - a4 if pd.notna(a4) else np.nan,
                    "interpretation": "diagnostic-only historical panel comparison; not model selection",
                }
            )
    return pd.DataFrame(final_rows)


def metric_for_panel(frame: pd.DataFrame, panel: str) -> float:
    rows = frame[frame["panel"].eq(panel)]
    return float(rows["metric_value"].iloc[0]) if not rows.empty else np.nan


def write_interpretability_summary(shap_global, shap_group, permutation) -> None:
    tasks = sorted(shap_global["task"].unique()) if not shap_global.empty else []
    fallback = shap_global[shap_global["notes"].astype(str).str.contains("fallback", case=False, na=False)] if not shap_global.empty else pd.DataFrame()
    lines = [
        "# Interpretability summary",
        "",
        "- This is post-hoc interpretation only.",
        "- Frozen deployment models and frozen active features were used.",
        "- SHAP/permutation diagnostics were not used to modify models, features, hyperparameters, splits, or candidate policy.",
        "- No candidate compositions were generated.",
        "- `dataset/` was not modified.",
        "",
        f"- Tasks analyzed: {', '.join(tasks)}.",
        f"- Fallback rows recorded: {len(fallback)}.",
    ]
    if not shap_group.empty:
        lines.extend(["", "## Top feature groups", ""])
        for task, frame in shap_group.groupby("task"):
            top = frame.sort_values("normalized_group_importance", ascending=False).iloc[0]
            lines.append(f"- `{task}`: `{top.feature_group}` ({top.normalized_group_importance:.3f}).")
    (REPORTS / "interpretability_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_limitations() -> None:
    lines = [
        "# Interpretability limitations",
        "",
        "- SHAP explains model behavior, not causal physics.",
        "- Feature correlations can redistribute importance among related descriptors.",
        "- Track A is an interpolation benchmark.",
        "- Track B drops imply limited extrapolation.",
        "- Experimental validation remains mandatory.",
        "- No candidate selection was performed in this stage.",
        "- No coating validation, alloy-family extrapolation proof, or L12 mechanism validation is claimed.",
    ]
    (REPORTS / "interpretability_limitations.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
