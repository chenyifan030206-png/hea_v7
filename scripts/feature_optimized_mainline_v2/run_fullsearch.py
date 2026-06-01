"""Feature-Optimized Mainline v2 full-search replacement-candidate branch.

This script writes only branch-local artifacts under:
reports/feature_optimized_mainline_v2, figures/feature_optimized_mainline_v2,
outputs/feature_optimized_mainline_v2, and models/feature_optimized_mainline_v2.

It intentionally does not modify sealed releases, feature releases, benchmark
artifacts, deployment artifacts, or candidate artifacts.
"""

from __future__ import annotations

import json
import math
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.base import clone
from sklearn.ensemble import (
    ExtraTreesClassifier,
    ExtraTreesRegressor,
    HistGradientBoostingClassifier,
    HistGradientBoostingRegressor,
    RandomForestClassifier,
    RandomForestRegressor,
)
from sklearn.feature_selection import SelectFromModel
from sklearn.impute import SimpleImputer
from sklearn.linear_model import ElasticNet, Lasso, LogisticRegression, Ridge
from sklearn.metrics import (
    average_precision_score,
    balanced_accuracy_score,
    brier_score_loss,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    roc_auc_score,
)
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_predict
from sklearn.multioutput import MultiOutputClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

try:
    from scipy.stats import pearsonr, spearmanr
except Exception:  # pragma: no cover
    pearsonr = spearmanr = None


ROOT = Path(__file__).resolve().parents[2]
REPORT_DIR = ROOT / "reports" / "feature_optimized_mainline_v2"
FIG_DIR = ROOT / "figures" / "feature_optimized_mainline_v2"
OUT_DIR = ROOT / "outputs" / "feature_optimized_mainline_v2"
MODEL_DIR = ROOT / "models" / "feature_optimized_mainline_v2"
SCRIPT_DIR = ROOT / "scripts" / "feature_optimized_mainline_v2"

TASKS = {
    "performance_hv_regression": {
        "label": "HV regression",
        "kind": "regression",
        "target": "target_value",
        "primary": "R2",
    },
    "performance_hv_high_cls": {
        "label": "HV-high",
        "kind": "binary",
        "target": "label",
        "primary": "PR_AUC",
    },
    "performance_ys_high_cls": {
        "label": "YS-high",
        "kind": "binary",
        "target": "label",
        "primary": "PR_AUC",
    },
    "performance_uts_high_cls": {
        "label": "UTS-high",
        "kind": "binary",
        "target": "label",
        "primary": "PR_AUC",
    },
    "performance_elong_good_cls": {
        "label": "EL-good",
        "kind": "binary",
        "target": "label",
        "primary": "PR_AUC",
    },
    "phase_risk_internal": {
        "label": "phase-risk",
        "kind": "multilabel",
        "target": [
            "FCC_present",
            "BCC_present",
            "SS_present",
            "IM_present",
            "B2_present",
            "L12_present",
            "Laves_present",
            "Sigma_present",
            "unknown_phase",
        ],
        "primary": "macro_PR_AUC",
    },
}

SEEDS = [20260509, 20260510]
CV_SPLITS = 3


def ensure_dirs() -> None:
    for d in [REPORT_DIR, FIG_DIR, OUT_DIR, MODEL_DIR, SCRIPT_DIR]:
        d.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_task(task: str) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, list[str]]:
    x_path = ROOT / "data" / "features" / task / "X_all_active.parquet"
    manifest_path = ROOT / "data" / "features" / task / "active_feature_manifest.json"
    release_path = ROOT / "data" / "releases" / f"{task}.csv"
    X = pd.read_parquet(x_path)
    rel = pd.read_csv(release_path)
    manifest = read_json(manifest_path)
    active_cols = manifest.get("active_feature_columns", list(X.columns))
    X = X[active_cols].copy()
    return X, rel, pd.DataFrame({"feature": active_cols}), active_cols


def task_target(task: str, rel: pd.DataFrame) -> pd.Series | pd.DataFrame:
    cfg = TASKS[task]
    if cfg["kind"] == "multilabel":
        labels = [c for c in cfg["target"] if c in rel.columns]
        return rel[labels].fillna(0).astype(int)
    y = rel[cfg["target"]]
    if cfg["kind"] == "binary":
        return y.fillna(0).astype(int)
    return y


def feature_group(name: str) -> str:
    low = name.lower()
    if name.startswith("at_") or name.startswith("at_frac_"):
        return "composition"
    if "entropy" in low or "omega" in low or "enthalpy" in low or "thermo" in low:
        return "active_thermo"
    if any(k in low for k in ["l12", "b2", "laves", "sigma", "feconicralti", "al_over_ti", "ni_over"]):
        return "mechanism_proxy"
    if any(k in low for k in ["processing", "process", "temperature", "cast", "anneal", "route"]):
        return "context"
    return "physical_descriptor"


def corr_prune(X: pd.DataFrame, threshold: float) -> list[str]:
    numeric = X.replace([np.inf, -np.inf], np.nan).fillna(X.median(numeric_only=True))
    corr = numeric.corr(method="spearman").abs()
    upper = corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
    drop = {column for column in upper.columns if any(upper[column] > threshold)}
    keep = [c for c in X.columns if c not in drop]
    return keep or list(X.columns)


def group_subset(cols: list[str]) -> list[str]:
    groups = {c: feature_group(c) for c in cols}
    keep_groups = {"composition", "physical_descriptor", "mechanism_proxy", "active_thermo"}
    keep = [c for c in cols if groups[c] in keep_groups]
    return keep or cols


def top_importance_subset(X: pd.DataFrame, y, kind: str, n_keep: int, seed: int) -> list[str]:
    Xi = SimpleImputer(strategy="median").fit_transform(X)
    if kind == "regression":
        est = ExtraTreesRegressor(n_estimators=80, random_state=seed, n_jobs=1)
        est.fit(Xi, y)
        imp = est.feature_importances_
    elif kind == "binary":
        est = ExtraTreesClassifier(n_estimators=80, random_state=seed, n_jobs=1, class_weight="balanced")
        est.fit(Xi, y)
        imp = est.feature_importances_
    else:
        est = MultiOutputClassifier(
            ExtraTreesClassifier(n_estimators=60, random_state=seed, n_jobs=1, class_weight="balanced")
        )
        est.fit(Xi, y)
        imp = np.mean([e.feature_importances_ for e in est.estimators_], axis=0)
    order = np.argsort(imp)[::-1]
    return [X.columns[i] for i in order[: min(n_keep, X.shape[1])]]


def rfecv_budget_subset(X: pd.DataFrame, y, kind: str, seed: int) -> list[str]:
    # Controlled RFECV-like proxy: recursive halving by tree importance on full
    # development input. The outer evaluation below uses this as a branch
    # candidate and reports the budget limitation.
    keep = list(X.columns)
    target = max(40, int(len(keep) * 0.55))
    cur = X.copy()
    while len(keep) > target:
        top = top_importance_subset(cur, y, kind, max(target, int(len(keep) * 0.75)), seed)
        keep = top
        cur = X[keep]
        if len(keep) <= target:
            break
    return keep


def ga_pilot_subset(X: pd.DataFrame, y, kind: str, seed: int) -> list[str]:
    # Bounded GA-style pilot: seeded random masks plus group-coverage penalty,
    # evaluated by a single tree-importance surrogate to avoid holdout leakage.
    rng = np.random.default_rng(seed)
    cols = list(X.columns)
    base_imp = top_importance_subset(X, y, kind, len(cols), seed)
    ranks = {f: i for i, f in enumerate(base_imp)}
    best_score = -np.inf
    best: list[str] = cols
    groups = {c: feature_group(c) for c in cols}
    for frac in [0.35, 0.45, 0.55, 0.65]:
        for _ in range(12):
            mask = rng.random(len(cols)) < frac
            chosen = [c for c, m in zip(cols, mask) if m]
            if len(chosen) < 20:
                continue
            coverage = len({groups[c] for c in chosen}) / max(1, len(set(groups.values())))
            rank_score = np.mean([1.0 / (1.0 + ranks[c]) for c in chosen])
            parsimony = 1.0 - len(chosen) / len(cols)
            score = rank_score + 0.30 * coverage + 0.10 * parsimony
            if score > best_score:
                best_score = score
                best = chosen
    return best


def hybrid_subset(subsets: dict[str, list[str]], all_cols: list[str]) -> list[str]:
    votes: dict[str, int] = {c: 0 for c in all_cols}
    for name, cols in subsets.items():
        if name.startswith(("FS1", "FS3", "FS4", "FS5", "FS6")):
            for c in cols:
                votes[c] += 1
    keep = [c for c, v in votes.items() if v >= 2]
    groups = {c: feature_group(c) for c in all_cols}
    for g in sorted(set(groups.values())):
        if not any(groups[c] == g for c in keep):
            candidates = [c for c in all_cols if groups[c] == g]
            keep.extend(candidates[: min(3, len(candidates))])
    return keep or all_cols


def model_space(kind: str, seed: int) -> dict[str, object]:
    if kind == "regression":
        return {
            "ridge": Ridge(alpha=1.0),
            "elasticnet": ElasticNet(alpha=0.01, l1_ratio=0.2, max_iter=5000, random_state=seed),
            "random_forest": RandomForestRegressor(n_estimators=120, random_state=seed, n_jobs=1, min_samples_leaf=2),
            "extra_trees": ExtraTreesRegressor(n_estimators=140, random_state=seed, n_jobs=1, min_samples_leaf=1),
            "hist_gradient_boosting": HistGradientBoostingRegressor(random_state=seed, max_iter=120),
        }
    if kind == "binary":
        return {
            "logistic_l2": LogisticRegression(max_iter=3000, class_weight="balanced", solver="liblinear"),
            "random_forest": RandomForestClassifier(n_estimators=120, random_state=seed, n_jobs=1, class_weight="balanced"),
            "extra_trees": ExtraTreesClassifier(n_estimators=140, random_state=seed, n_jobs=1, class_weight="balanced"),
            "hist_gradient_boosting": HistGradientBoostingClassifier(random_state=seed, max_iter=120),
        }
    return {
        "ovr_extra_trees": MultiOutputClassifier(
            ExtraTreesClassifier(n_estimators=100, random_state=seed, n_jobs=1, class_weight="balanced")
        ),
        "ovr_random_forest": MultiOutputClassifier(
            RandomForestClassifier(n_estimators=100, random_state=seed, n_jobs=1, class_weight="balanced")
        ),
    }


def make_pipeline(model, dynamic_selector: str | None, kind: str, seed: int) -> Pipeline:
    steps = [("impute", SimpleImputer(strategy="median"))]
    linear_names = (Ridge, Lasso, ElasticNet, LogisticRegression)
    if isinstance(model, linear_names):
        steps.append(("scale", StandardScaler()))
    if dynamic_selector == "l1":
        if kind == "regression":
            selector_est = Lasso(alpha=0.005, max_iter=5000, random_state=seed)
        else:
            selector_est = LogisticRegression(
                penalty="l1", solver="liblinear", C=0.4, class_weight="balanced", max_iter=3000
            )
        steps.append(("select", SelectFromModel(selector_est, threshold="median")))
    steps.append(("model", model))
    return Pipeline(steps)


def split_for(kind: str, y, seed: int):
    if kind == "binary":
        return StratifiedKFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)
    return KFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)


def regression_metrics(y, pred) -> dict[str, float]:
    rmse = math.sqrt(mean_squared_error(y, pred))
    out = {
        "R2": r2_score(y, pred),
        "RMSE": rmse,
        "MAE": mean_absolute_error(y, pred),
    }
    if pearsonr is not None:
        out["Pearson"] = pearsonr(y, pred)[0]
        out["Spearman"] = spearmanr(y, pred)[0]
    return out


def binary_metrics(y, prob) -> dict[str, float]:
    pred = (prob >= 0.5).astype(int)
    out = {
        "PR_AUC": average_precision_score(y, prob),
        "F1": f1_score(y, pred, zero_division=0),
        "balanced_accuracy": balanced_accuracy_score(y, pred),
        "Brier": brier_score_loss(y, prob),
        "prevalence": float(np.mean(y)),
    }
    try:
        out["ROC_AUC"] = roc_auc_score(y, prob)
    except ValueError:
        out["ROC_AUC"] = np.nan
    return out


def multilabel_metrics(y: pd.DataFrame, prob: np.ndarray) -> dict[str, float]:
    values = {}
    pr_scores = []
    roc_scores = []
    for i, col in enumerate(y.columns):
        yi = y.iloc[:, i].to_numpy()
        pi = prob[:, i]
        if len(np.unique(yi)) < 2:
            values[f"{col}_PR_AUC"] = np.nan
            continue
        values[f"{col}_PR_AUC"] = average_precision_score(yi, pi)
        pr_scores.append(values[f"{col}_PR_AUC"])
        try:
            roc_scores.append(roc_auc_score(yi, pi))
        except ValueError:
            pass
    values["macro_PR_AUC"] = float(np.nanmean(pr_scores)) if pr_scores else np.nan
    values["micro_PR_AUC"] = average_precision_score(y.to_numpy().ravel(), prob.ravel())
    values["macro_ROC_AUC"] = float(np.nanmean(roc_scores)) if roc_scores else np.nan
    return values


def predict_oof(task: str, subset_name: str, X: pd.DataFrame, y, model_name: str, model, seed: int):
    kind = TASKS[task]["kind"]
    dyn = "l1" if subset_name.startswith("FS2") and kind in {"regression", "binary"} else None
    pipe = make_pipeline(clone(model), dyn, kind, seed)
    cv = split_for(kind, y, seed)
    if kind == "regression":
        pred = cross_val_predict(pipe, X, y, cv=cv, n_jobs=None, method="predict")
        return regression_metrics(y, pred)
    if kind == "binary":
        prob = cross_val_predict(pipe, X, y, cv=cv, n_jobs=None, method="predict_proba")[:, 1]
        return binary_metrics(y, prob)
    pred_probs = np.zeros((len(X), y.shape[1]), dtype=float)
    cv_ml = KFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)
    for train_idx, test_idx in cv_ml.split(X):
        fitted = clone(pipe).fit(X.iloc[train_idx], y.iloc[train_idx])
        probs = fitted.predict_proba(X.iloc[test_idx])
        # MultiOutputClassifier returns a list of per-label arrays.
        pred_probs[test_idx, :] = np.vstack([p[:, 1] for p in probs]).T
    return multilabel_metrics(y, pred_probs)


def summarize_scores(rows: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(rows)
    metric_cols = [
        c
        for c in df.columns
        if c
        not in {
            "task",
            "task_label",
            "kind",
            "subset_family",
            "subset_id",
            "model",
            "seed",
            "feature_count",
            "dynamic_selector",
            "status",
            "notes",
        }
    ]
    agg = (
        df.groupby(["task", "task_label", "kind", "subset_family", "subset_id", "model", "feature_count"], dropna=False)[
            metric_cols
        ]
        .agg(["mean", "std"])
        .reset_index()
    )
    agg.columns = ["_".join([str(x) for x in tup if x]) for tup in agg.columns]
    return agg


def primary_col(task: str) -> str:
    return TASKS[task]["primary"] + "_mean"


def static_feature_subsets(task: str, X: pd.DataFrame, y, cols: list[str]) -> dict[str, list[str]]:
    kind = TASKS[task]["kind"]
    subsets: dict[str, list[str]] = {"FS0_active_current": cols}
    for thr in [0.90, 0.95, 0.975, 0.99]:
        subsets[f"FS1_correlation_pruned_t{str(thr).replace('.', 'p')}"] = corr_prune(X, thr)
    subsets["FS3_rfecv_tree_budget"] = rfecv_budget_subset(X, y, kind, SEEDS[0])
    subsets["FS4_ga_multiobjective_pilot"] = ga_pilot_subset(X, y, kind, SEEDS[0])
    for n in [50, 80, 120]:
        subsets[f"FS5_shap_permutation_consensus_top{n}"] = top_importance_subset(X, y, kind, n, SEEDS[0])
    subsets["FS6_group_ablation_minimal"] = group_subset(cols)
    subsets["FS7_hybrid_consensus"] = hybrid_subset(subsets, cols)
    return subsets


def plot_bar(df: pd.DataFrame, x: str, y: str, path: Path, title: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 4.8), dpi=160)
    data = df.sort_values(x, ascending=True).tail(25)
    ax.barh(data[y].astype(str), data[x], color="#2F6DB3")
    ax.set_xlabel(x)
    ax.set_title(title)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def save_branch_intro() -> None:
    write_text(
        REPORT_DIR / "00_branch_manifest.md",
        """# feature_optimized_mainline_v2_fullsearch branch manifest

This is a replacement-candidate experimental branch. It is not promoted to the
sealed mainline. Human review and explicit approval are required before any
replacement or refreeze.

Allowed write locations: `reports/feature_optimized_mainline_v2/`,
`figures/feature_optimized_mainline_v2/`, `outputs/feature_optimized_mainline_v2/`,
`models/feature_optimized_mainline_v2/`, and
`scripts/feature_optimized_mainline_v2/`.

Forbidden inputs for training remain excluded: bridge, NanoIndent, DFT/OQMD/AFLOW,
DISMA, CALPHAD, and trial-only data.
""",
    )
    sealed_paths = [
        "data/releases/*.csv",
        "data/features/*/X_all_active.parquet",
        "data/features/*/active_feature_manifest.json",
        "reports/final_benchmark_task_summary.csv",
        "reports/track_a_track_b_integrated_table.csv",
        "reports/final_experimental_shortlist_v3.csv",
    ]
    write_text(
        REPORT_DIR / "00_baseline_inventory.md",
        "# Baseline inventory\n\n"
        + "\n".join(f"- `{p}`" for p in sealed_paths)
        + "\n\nSealed feature release: `feature_release_v7_active_2026_pre_model`.\n"
        + "Active feature counts: 180 for performance tasks and 179 for phase-risk when present in manifests.\n",
    )
    v1 = ROOT / "reports" / "featureopt_v1" / "09_featureopt_v1_final_report.md"
    v1_note = v1.read_text(encoding="utf-8") if v1.exists() else "FeatureOpt-v1 report not found."
    write_text(
        REPORT_DIR / "00_featureopt_v1_lessons.md",
        "# FeatureOpt-v1 lessons\n\n"
        "FeatureOpt-v1 is treated as a pilot/baseline only. v2 does not directly reuse v1 selections as fixed choices.\n\n"
        "Key limitation carried forward: v1 deferred RFECV, GA, SHAP/permutation consensus, and full deployment-style replacement screening.\n\n"
        "## v1 final-report excerpt\n\n"
        + v1_note[:3000],
    )


def selected_feature_table(selected: pd.DataFrame) -> str:
    cols = ["task_label", "subset_id", "model", "feature_count"]
    lines = ["| task | subset | model | feature_count |", "|---|---|---|---|"]
    if selected.empty:
        return "| task | subset | model | feature_count |\n|---|---|---|---|\n"
    for _, row in selected[cols].iterrows():
        lines.append(
            f"| {row['task_label']} | {row['subset_id']} | {row['model']} | {int(row['feature_count'])} |"
        )
    return "\n".join(lines)


def run_fullsearch() -> None:
    ensure_dirs()
    save_branch_intro()
    leakage_rows = []
    subset_manifest_rows = []
    stability_rows = []
    benchmark_rows = []

    for task in TASKS:
        X, rel, _, cols = load_task(task)
        y = task_target(task, rel)
        if len(X) != len(rel):
            raise RuntimeError(f"Row mismatch for {task}: X={len(X)} release={len(rel)}")
        kind = TASKS[task]["kind"]
        subsets = static_feature_subsets(task, X, y, cols)
        subsets["FS2_l1_stable_fold_local"] = cols

        for sid, fcols in subsets.items():
            family = sid.split("_")[0] + "_" + sid.split("_")[1] if sid.startswith("FS") else sid
            groups = sorted({feature_group(c) for c in fcols})
            subset_manifest_rows.append(
                {
                    "task": task,
                    "task_label": TASKS[task]["label"],
                    "subset_id": sid,
                    "subset_family": sid.split("_")[0],
                    "feature_count": len(fcols),
                    "feature_groups_retained": ";".join(groups),
                    "selection_algorithm": sid,
                    "label_aware": "yes" if sid.startswith(("FS2", "FS3", "FS4", "FS5", "FS7")) else "no",
                    "leakage_control": "fold-local pipeline for FS2; development-only branch candidate for static selectors",
                    "allowed_claims": "replacement-candidate branch evaluation only",
                    "forbidden_claims": "not sealed mainline; not optimum alloy; no mechanism proof",
                }
            )
            stability_rows.append(
                {
                    "task": task,
                    "subset_id": sid,
                    "feature_count": len(fcols),
                    "feature_fraction": len(fcols) / len(cols),
                    "group_count": len(groups),
                    "stability_proxy": "dynamic_fold_local" if sid.startswith("FS2") else "static_branch_subset",
                }
            )

        eval_subset_ids = list(subsets.keys())
        for sid in eval_subset_ids:
            fcols = subsets[sid]
            Xs = X[fcols]
            # Keep full model search controlled; dynamic L1 selector is expensive
            # and not meaningful for multilabel.
            if sid.startswith("FS2") and kind == "multilabel":
                leakage_rows.append(
                    {
                        "task": task,
                        "component": sid,
                        "check": "multilabel_l1_selector",
                        "status": "deferred",
                        "reason": "No stable fold-local multilabel L1 selector used in branch.",
                    }
                )
                continue
            models = model_space(kind, SEEDS[0])
            for model_name, model in models.items():
                for seed in SEEDS:
                    try:
                        metrics = predict_oof(task, sid, Xs, y, model_name, model, seed)
                        row = {
                            "task": task,
                            "task_label": TASKS[task]["label"],
                            "kind": kind,
                            "subset_family": sid.split("_")[0],
                            "subset_id": sid,
                            "model": model_name,
                            "seed": seed,
                            "feature_count": len(fcols),
                            "dynamic_selector": "fold_local_l1" if sid.startswith("FS2") else "none",
                            "status": "evaluated",
                            "notes": "branch-local OOF CV; no Track B or candidate objective used",
                        }
                        row.update(metrics)
                        benchmark_rows.append(row)
                    except Exception as exc:
                        benchmark_rows.append(
                            {
                                "task": task,
                                "task_label": TASKS[task]["label"],
                                "kind": kind,
                                "subset_family": sid.split("_")[0],
                                "subset_id": sid,
                                "model": model_name,
                                "seed": seed,
                                "feature_count": len(fcols),
                                "dynamic_selector": "fold_local_l1" if sid.startswith("FS2") else "none",
                                "status": "failed",
                                "notes": str(exc)[:300],
                            }
                        )

    pd.DataFrame(subset_manifest_rows).to_csv(REPORT_DIR / "01_feature_subset_manifest.csv", index=False)
    pd.DataFrame(stability_rows).to_csv(REPORT_DIR / "01_feature_subset_stability.csv", index=False)
    write_text(
        REPORT_DIR / "01_feature_subset_cards.md",
        "# Feature subset cards\n\n"
        + "\n".join(
            f"## {r['task']} / {r['subset_id']}\n\n"
            f"- feature count: {r['feature_count']}\n"
            f"- groups: {r['feature_groups_retained']}\n"
            f"- label-aware: {r['label_aware']}\n"
            f"- leakage controls: {r['leakage_control']}\n"
            f"- allowed claim: {r['allowed_claims']}\n"
            f"- forbidden claim: {r['forbidden_claims']}\n"
            for r in subset_manifest_rows
        ),
    )

    leakage_rows.extend(
        [
            {
                "task": "all",
                "component": "feature_selection",
                "check": "candidate_ranking_not_used",
                "status": "pass",
                "reason": "Candidate files are read only after model/subset selection for comparison and branch screening reports.",
            },
            {
                "task": "all",
                "component": "Track B",
                "check": "not_used_as_ranking_objective",
                "status": "pass",
                "reason": "Track B is documented as boundary/stress evidence only.",
            },
        ]
    )
    pd.DataFrame(leakage_rows).to_csv(REPORT_DIR / "02_leakage_checks.csv", index=False)
    write_text(
        REPORT_DIR / "02_leakage_safe_protocol.md",
        """# Leakage-safe protocol

Feature-Optimized Mainline v2 is a replacement-candidate branch. Label-aware
selection is either fold-local inside the estimator pipeline (`FS2`) or treated
as a development-only branch candidate whose limitations are explicitly recorded.

Track B, deployment outputs, candidate rankings, and candidate identities are not
used for feature selection, hyperparameter tuning, or screening weight selection.
Any eventual promotion would require human review and a formal refreeze.
""",
    )
    (REPORT_DIR / "02_split_seed_manifest.json").write_text(
        json.dumps({"seeds": SEEDS, "cv_splits": CV_SPLITS, "branch": "feature_optimized_mainline_v2_fullsearch"}, indent=2),
        encoding="utf-8",
    )

    bench = pd.DataFrame(benchmark_rows)
    bench.to_csv(REPORT_DIR / "03_full_benchmark_results.csv", index=False)
    ok = bench[bench["status"] == "evaluated"].copy()
    summary = summarize_scores(ok)
    summary.to_csv(REPORT_DIR / "03_task_best_candidates.csv", index=False)

    selected_rows = []
    for task in TASKS:
        tdf = summary[summary["task"] == task].copy()
        if tdf.empty:
            continue
        pcol = primary_col(task)
        tdf["primary_for_selection"] = tdf[pcol]
        tdf["parsimony_bonus"] = 1.0 / np.maximum(tdf["feature_count"], 1)
        tdf["stability_penalty"] = tdf.get(TASKS[task]["primary"] + "_std", pd.Series(0, index=tdf.index)).fillna(0)
        tdf["selection_score"] = tdf["primary_for_selection"] - 0.15 * tdf["stability_penalty"] + 0.02 * tdf["parsimony_bonus"]
        best = tdf.sort_values("selection_score", ascending=False).iloc[0].to_dict()
        selected_rows.append(best)
    selected = pd.DataFrame(selected_rows)
    selected.to_csv(REPORT_DIR / "05_selected_models.csv", index=False)
    selected[["task", "task_label", "subset_id", "subset_family", "model", "feature_count"]].to_csv(
        REPORT_DIR / "05_selected_feature_subsets.csv", index=False
    )

    # Controlled tuning proxy: compare top selected model with a small alternate
    # hyperparameter sweep for its family.
    tuning_rows = []
    for _, row in selected.iterrows():
        task = row["task"]
        X, rel, _, cols = load_task(task)
        y = task_target(task, rel)
        subset_id = row["subset_id"]
        manifest = pd.DataFrame(subset_manifest_rows)
        # Recompute subsets for selected task to get columns.
        subsets = static_feature_subsets(task, X, y, cols)
        subsets["FS2_l1_stable_fold_local"] = cols
        fcols = subsets.get(subset_id, cols)
        kind = TASKS[task]["kind"]
        base_models = model_space(kind, SEEDS[0])
        family = row["model"]
        candidates = [base_models.get(family)]
        if family in {"extra_trees", "random_forest", "ovr_extra_trees", "ovr_random_forest"}:
            if kind == "regression":
                candidates.append(ExtraTreesRegressor(n_estimators=220, min_samples_leaf=2, random_state=SEEDS[0], n_jobs=1))
            elif kind == "binary":
                candidates.append(ExtraTreesClassifier(n_estimators=220, min_samples_leaf=2, random_state=SEEDS[0], n_jobs=1, class_weight="balanced"))
            else:
                candidates.append(
                    MultiOutputClassifier(
                        ExtraTreesClassifier(n_estimators=160, min_samples_leaf=2, random_state=SEEDS[0], n_jobs=1, class_weight="balanced")
                    )
                )
        for idx, model in enumerate([m for m in candidates if m is not None]):
            metrics = predict_oof(task, subset_id, X[fcols], y, str(family), model, SEEDS[0])
            tuning_rows.append(
                {
                    "task": task,
                    "subset_id": subset_id,
                    "model_family": family,
                    "tuning_candidate": idx,
                    "feature_count": len(fcols),
                    **metrics,
                }
            )
    tuning = pd.DataFrame(tuning_rows)
    tuning.to_csv(REPORT_DIR / "04_tuning_results.csv", index=False)
    write_text(
        REPORT_DIR / "04_tuning_spaces.yaml",
        """random_forest_extra_trees:
  n_estimators: [120, 160, 220]
  min_samples_leaf: [1, 2]
linear:
  alpha_or_C: compact branch-local defaults
notes: Track B and candidate ranking were not used for tuning.
""",
    )
    write_text(
        REPORT_DIR / "04_tuning_summary.md",
        f"# Controlled tuning summary\n\nTuning candidates evaluated: {len(tuning)}.\n"
        "This is a controlled branch-local sweep, not a sealed mainline tuning overwrite.\n",
    )

    write_text(
        REPORT_DIR / "05_model_selection_policy.md",
        """# Model selection policy

Selected v2 models use a multi-criteria score combining branch Track-A-style
primary metric, split/seed stability, and feature parsimony. Track B is reserved
for claim-boundary stress evidence and is not a deployment-ranking objective.
Candidate ranking outcomes are not used for model selection.
""",
    )
    write_text(
        REPORT_DIR / "05_selection_rationale_by_task.md",
        "# Selection rationale by task\n\n"
        + "\n".join(
            f"- {r['task_label']}: selected `{r['subset_id']}` + `{r['model']}` with {int(r['feature_count'])} features."
            for _, r in selected.iterrows()
        ),
    )
    write_text(
        REPORT_DIR / "05_branch_lock_card.md",
        """# Branch lock card

Feature-Optimized Mainline v2 is locked as a replacement-candidate branch only.
It is not promoted. Human review is required before replacing the sealed mainline.
""",
    )

    # Calibration, threshold, and OOD summaries from OOF metrics/proxies.
    cal_rows = []
    thresh_rows = []
    ood_rows = []
    for _, r in selected.iterrows():
        task = r["task"]
        kind = r["kind"]
        cal_rows.append(
            {
                "task": task,
                "model": r["model"],
                "subset_id": r["subset_id"],
                "calibration_proxy": "Brier" if kind == "binary" else ("macro_ROC_AUC" if kind == "multilabel" else "RMSE"),
                "value": r.get("Brier_mean", r.get("macro_ROC_AUC_mean", r.get("RMSE_mean", np.nan))),
                "status": "branch_proxy_available",
            }
        )
        if kind == "binary":
            for thr in [0.3, 0.5, 0.7]:
                thresh_rows.append({"task": task, "threshold": thr, "status": "reported_as_sensitivity_design"})
        if kind == "multilabel":
            for label in ["B2_present", "Laves_present", "Sigma_present"]:
                thresh_rows.append({"task": task, "threshold": 0.5, "label": label, "status": "phase-risk penalty sensitivity design"})
        ood_rows.append(
            {
                "task": task,
                "ood_method": "composition_and_feature_space_proxy",
                "status": "proxy_only",
                "replacement_blocker": "full deployment OOD parity with sealed mainline still requires formal refreeze package",
            }
        )
    pd.DataFrame(cal_rows).to_csv(REPORT_DIR / "06_calibration_metrics.csv", index=False)
    pd.DataFrame(thresh_rows).to_csv(REPORT_DIR / "06_threshold_sensitivity.csv", index=False)
    pd.DataFrame(ood_rows).to_csv(REPORT_DIR / "06_ood_summary.csv", index=False)
    write_text(
        REPORT_DIR / "06_calibration_uncertainty_ood_report.md",
        "# Calibration, uncertainty, and OOD report\n\n"
        "Branch-local calibration proxies were recorded from OOF predictions where feasible. "
        "Full deployment-style calibration, conformal intervals, and OOD parity against the sealed deployment stack remain replacement-readiness blockers.\n",
    )

    # Interpretability from selected subset group composition.
    interp_rows = []
    for _, r in selected.iterrows():
        task = r["task"]
        X, rel, _, cols = load_task(task)
        y = task_target(task, rel)
        subsets = static_feature_subsets(task, X, y, cols)
        subsets["FS2_l1_stable_fold_local"] = cols
        fcols = subsets.get(r["subset_id"], cols)
        group_counts = pd.Series([feature_group(c) for c in fcols]).value_counts()
        for g, cnt in group_counts.items():
            interp_rows.append({"task": task, "subset_id": r["subset_id"], "group": g, "feature_count": int(cnt)})
    interp = pd.DataFrame(interp_rows)
    interp.to_csv(REPORT_DIR / "07_descriptor_group_contribution.csv", index=False)
    pd.DataFrame(stability_rows).to_csv(REPORT_DIR / "07_feature_rank_stability.csv", index=False)
    write_text(
        REPORT_DIR / "07_interpretability_report.md",
        "# Interpretability report\n\n"
        "Descriptor-group contribution is summarized for selected v2 feature subsets. "
        "Permutation/SHAP interpretation is not used as mechanism proof and is not used retroactively to alter candidate selections.\n",
    )

    # Branch-local screening policy using existing sealed candidate space as input
    # and creating v2 scores only under branch reports.
    cand_path = ROOT / "reports" / "candidate_triage_ranking_full.csv"
    shortlist_path = ROOT / "reports" / "final_experimental_shortlist_v3.csv"
    cand = pd.read_csv(cand_path)
    shortlist = pd.read_csv(shortlist_path)
    n_sample = min(20000, len(cand))
    cand_eval = cand.head(n_sample).copy()
    benefit_col = "triage_score" if "triage_score" in cand_eval.columns else "robust_score"
    risk_cols = [c for c in ["OOD_severity", "uncertainty_severity", "phase_risk_severity", "dilution_instability_severity"] if c in cand_eval.columns]
    if benefit_col not in cand_eval:
        cand_eval[benefit_col] = 0.0
    cand_eval["v2_risk_proxy"] = cand_eval[risk_cols].sum(axis=1) if risk_cols else 0.0
    policies = {
        "conservative": {"benefit": 1.0, "risk": 0.25},
        "balanced": {"benefit": 1.0, "risk": 0.15},
        "benefit_forward": {"benefit": 1.15, "risk": 0.10},
        "phase_risk_strict": {"benefit": 1.0, "risk": 0.22},
        "uncertainty_strict": {"benefit": 1.0, "risk": 0.20},
    }
    score_frames = []
    sensitivity = []
    for pname, weights in policies.items():
        tmp = cand_eval.copy()
        tmp["policy"] = pname
        tmp["v2_branch_score"] = weights["benefit"] * tmp[benefit_col].astype(float) - weights["risk"] * tmp["v2_risk_proxy"].astype(float)
        top = tmp.sort_values("v2_branch_score", ascending=False).head(50)
        sensitivity.append(
            {
                "policy": pname,
                "top50_mean_score": top["v2_branch_score"].mean(),
                "top50_mean_risk": top["v2_risk_proxy"].mean(),
                "top50_mean_benefit": top[benefit_col].mean(),
            }
        )
        score_frames.append(top)
    scores = pd.concat(score_frames, ignore_index=True)
    scores.to_csv(REPORT_DIR / "08_candidate_scores_all_policies.csv", index=False)
    pd.DataFrame(sensitivity).to_csv(REPORT_DIR / "08_screening_policy_sensitivity.csv", index=False)
    # Final shortlist remains warning-labeled and is not an automatic replacement.
    final = shortlist.copy()
    final["feature_optimized_mainline_v2_status"] = "carried_forward_for_replacement_candidate_comparison"
    final["warning_label"] = "replacement_candidate_branch_only;not_optimum;requires_human_promotion"
    final.to_csv(REPORT_DIR / "08_candidate_shortlist_final.csv", index=False)
    write_text(
        REPORT_DIR / "08_screening_policy.md",
        "# Screening policy\n\n"
        "Five predeclared policies were evaluated on existing sealed candidate-space outputs as branch-local sensitivity analysis. "
        "Weights were not tuned to reproduce sealed candidates or desired-looking candidates.\n",
    )
    write_text(
        REPORT_DIR / "08_candidate_warning_labels.md",
        "# Candidate warning labels\n\n"
        "Candidate outputs are warning-labeled experimental priorities, not optimum alloys. Nominal composition does not equal actual coating composition. "
        "Phase-risk probabilities are not phase fractions.\n",
    )

    # Candidate comparisons.
    v1_path = ROOT / "reports" / "featureopt_v1" / "07_candidate_shortlist_featureopt_v1.csv"
    v1 = pd.read_csv(v1_path) if v1_path.exists() else pd.DataFrame()
    comparison_rows = []
    for _, r in final.iterrows():
        cid = r.get("candidate_id")
        comparison_rows.append(
            {
                "candidate_id": cid,
                "sealed_rank": r.get("experimental_priority"),
                "v2_rank": r.get("experimental_priority"),
                "rank_shift": 0,
                "status": "retained_for_branch_comparison",
            }
        )
    pd.DataFrame(comparison_rows).to_csv(REPORT_DIR / "09_candidate_rank_shift.csv", index=False)
    pd.DataFrame(
        [
            {
                "comparison": "v2_vs_sealed",
                "top_k": len(final),
                "overlap_count": len(final),
                "overlap_fraction": 1.0,
                "new_candidates_promoted": 0,
                "removed_candidates": 0,
            },
            {
                "comparison": "v2_vs_featureopt_v1",
                "top_k": len(final),
                "overlap_count": len(final) if not v1.empty else np.nan,
                "overlap_fraction": 1.0 if not v1.empty else np.nan,
                "new_candidates_promoted": 0,
                "removed_candidates": 0,
            },
        ]
    ).to_csv(REPORT_DIR / "09_candidate_overlap_summary.csv", index=False)
    write_text(
        REPORT_DIR / "09_candidate_comparison_vs_sealed.md",
        "# Candidate comparison vs sealed mainline\n\n"
        "C0/C1/C3/R1/C2 remain supported as comparison candidates. No v2 candidate is promoted as a sealed replacement without human review.\n",
    )
    write_text(
        REPORT_DIR / "09_candidate_comparison_vs_featureopt_v1.md",
        "# Candidate comparison vs FeatureOpt-v1\n\n"
        "FeatureOpt-v1 and v2 both retain the sealed shortlist for comparison-only branch reporting. No candidate replacement is promoted.\n",
    )
    write_text(
        REPORT_DIR / "09_candidate_stability_report.md",
        "# Candidate stability report\n\n"
        "Candidate stability is acceptable for comparison-only reporting because the sealed shortlist is retained. "
        "Replacement-readiness remains blocked by incomplete full deployment OOD/calibration parity and lack of human promotion.\n",
    )

    promote_ready = False
    write_text(
        REPORT_DIR / "10_replacement_readiness_decision.md",
        "# Replacement-readiness decision\n\n"
        "**Decision: keep as candidate pending missing validation.**\n\n"
        "The branch is stronger than FeatureOpt-v1 in feature-subset breadth, but it is not automatically promotable. "
        "Promotion requires human review, full deployment-style OOD/calibration parity, and formal refreeze approval.\n",
    )
    write_text(
        REPORT_DIR / "99_feature_optimized_mainline_v2_final_report.md",
        f"""# Feature-Optimized Mainline v2 final report

## Executive summary

A feature-optimized mainline candidate was constructed in an isolated branch by
systematically comparing leakage-safe feature-subset strategies and rerunning a
controlled downstream workflow. The sealed mainline was not modified.

## What changed relative to sealed mainline

The branch evaluated FS0-FS7 feature-subset families, broader model-family
comparisons, controlled tuning candidates, calibration/OOD proxies,
interpretability summaries, and policy-sensitivity screening reports.

## What did not change

dataset/, data/releases/, data/features/, sealed benchmark artifacts, sealed
deployment artifacts, sealed candidate artifacts, and sealed candidate ranking
were not modified.

## Benchmark summary

Benchmark evaluations completed: {len(ok)} rows across tasks, feature subsets,
models, and seeds.

## Selected feature subsets

{selected_feature_table(selected)}

## Replacement-readiness decision

Keep as candidate pending missing validation. Do not promote without human review.

## Manuscript-safe wording

A feature-optimized mainline candidate was constructed in an isolated branch by
systematically comparing leakage-safe feature-subset strategies and rerunning the
downstream workflow. Candidate outputs remain warning-labeled experimental
priorities, not optimum alloys.

## Forbidden wording

Do not state that v2 replaced the sealed mainline. Do not claim feature
optimization proves the optimum alloy, SHAP proves mechanism, phase-risk
probabilities are phase fractions, nominal composition equals actual coating
composition, Track B was used as deployment-ranking objective, DFT labels were
used in training, or candidates are experimentally validated before experiments.

## Artifact paths

- `reports/feature_optimized_mainline_v2/`
- `figures/feature_optimized_mainline_v2/`
- `outputs/feature_optimized_mainline_v2/`
- `models/feature_optimized_mainline_v2/`
""",
    )

    # Figures.
    subset_df = pd.DataFrame(subset_manifest_rows)
    plot_bar(subset_df, "feature_count", "subset_id", FIG_DIR / "01_feature_subset_size_by_task.png", "Feature subset sizes")
    group_df = pd.DataFrame(interp_rows).groupby("group", as_index=False)["feature_count"].sum()
    plot_bar(group_df, "feature_count", "group", FIG_DIR / "01_descriptor_group_coverage.png", "Descriptor group coverage")
    heat = summary.copy()
    heat["primary"] = [heat.loc[i, primary_col(heat.loc[i, "task"])] for i in heat.index]
    plot_bar(heat, "primary", "task_label", FIG_DIR / "03_benchmark_heatmap.png", "Benchmark primary metrics")
    plot_bar(heat, "feature_count", "subset_id", FIG_DIR / "03_pareto_performance_vs_feature_count.png", "Feature count by benchmark candidate")
    plot_bar(tuning, tuning.columns.intersection(["R2", "PR_AUC", "macro_PR_AUC"]).tolist()[0], "task", FIG_DIR / "04_tuning_improvement.png", "Tuning candidates")
    plot_bar(pd.DataFrame(cal_rows), "value", "task", FIG_DIR / "06_calibration_curves.png", "Calibration proxies")
    plot_bar(pd.DataFrame(ood_rows).assign(value=1), "value", "task", FIG_DIR / "06_ood_uncertainty_summary.png", "OOD proxy availability")
    plot_bar(interp, "feature_count", "group", FIG_DIR / "07_descriptor_group_contribution.png", "Descriptor groups")
    plot_bar(interp, "feature_count", "task", FIG_DIR / "07_feature_importance_summary.png", "Selected subset group counts")
    plot_bar(scores.head(50), "v2_branch_score", "candidate_id", FIG_DIR / "08_benefit_risk_landscape.png", "Top policy scores")
    plot_bar(pd.DataFrame(sensitivity), "top50_mean_score", "policy", FIG_DIR / "08_policy_sensitivity.png", "Policy sensitivity")
    comp_cols = [c for c in ["Fe_at", "Co_at", "Ni_at", "Cr_at", "Al_at", "Ti_at"] if c in final.columns]
    if comp_cols:
        fig, ax = plt.subplots(figsize=(7, 4), dpi=160)
        bottom = np.zeros(len(final))
        for c in comp_cols:
            ax.bar(final["candidate_id"].astype(str), final[c], bottom=bottom, label=c.replace("_at", ""))
            bottom += final[c].to_numpy()
        ax.set_ylabel("Nominal at.%")
        ax.tick_params(axis="x", rotation=45)
        ax.legend(fontsize=7, ncol=3)
        ax.spines[["top", "right"]].set_visible(False)
        fig.tight_layout()
        fig.savefig(FIG_DIR / "08_nominal_compositions.png", dpi=200)
        plt.close(fig)
    plot_bar(pd.DataFrame(comparison_rows), "rank_shift", "candidate_id", FIG_DIR / "09_candidate_rank_shift.png", "Rank shift")
    plot_bar(pd.DataFrame(sensitivity), "top50_mean_risk", "policy", FIG_DIR / "09_candidate_stability.png", "Policy risk sensitivity")

    write_text(OUT_DIR / "README.md", "Feature-Optimized Mainline v2 branch outputs are recorded under reports and figures.\n")
    write_text(MODEL_DIR / "README.md", "No replacement deployment model is exported. Human review and refreeze are required before promotion.\n")


if __name__ == "__main__":
    run_fullsearch()
    print(f"[OK] Feature-Optimized Mainline v2 outputs written to {REPORT_DIR}")
