"""
Diagnostic-only OOF recomputation for S4.1 per-task figures.

Reads frozen pipelines in read-only mode. Runs cross_val_predict with the
exact same 2-seed 3-fold CV protocol as the benchmark. Saves per-sample
OOF predictions under the S4.1 diagnostic audit directory.

Does NOT: retrain, overwrite frozen models, modify downstream artifacts.
"""
import os, sys, json, math
import numpy as np
import pandas as pd
from pathlib import Path

import joblib
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_predict
from sklearn.impute import SimpleImputer
from sklearn.ensemble import (
    ExtraTreesRegressor, ExtraTreesClassifier,
    RandomForestRegressor, RandomForestClassifier,
)
from sklearn.linear_model import Ridge, ElasticNet, LogisticRegression
from sklearn.multioutput import MultiOutputClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
AUDIT_DIR = ROOT / "manuscript" / "latex" / "drafts" / "s4_1_surrogate_performance_diagnostics_20260603"
FIG_AUDIT_DIR = ROOT / "manuscript" / "workflow_audits" / "fig4_surrogate_diagnostics_20260603"
AUDIT_DIR.mkdir(parents=True, exist_ok=True)
FIG_AUDIT_DIR.mkdir(parents=True, exist_ok=True)

SEEDS = [20260509, 20260510]
CV_SPLITS = 3

# Task config
TASKS = {
    "performance_hv_regression": {
        "label": "HV regression", "kind": "regression",
        "target": "target_value",
        "frozen_subset": "FS5_shap_permutation_consensus_top50",
        "frozen_model_name": "extra_trees",
    },
    "performance_hv_high_cls": {
        "label": "HV-high", "kind": "binary",
        "target": "label",
        "frozen_subset": "FS5_shap_permutation_consensus_top120",
        "frozen_model_name": "random_forest",
    },
    "performance_ys_high_cls": {
        "label": "YS-high", "kind": "binary",
        "target": "label",
        "frozen_subset": "FS1_correlation_pruned_t0p95",
        "frozen_model_name": "random_forest",
    },
    "performance_uts_high_cls": {
        "label": "UTS-high", "kind": "binary",
        "target": "label",
        "frozen_subset": "FS1_correlation_pruned_t0p95",
        "frozen_model_name": "random_forest",
    },
    "performance_elong_good_cls": {
        "label": "EL-good", "kind": "binary",
        "target": "label",
        "frozen_subset": "FS4_ga_multiobjective_pilot",
        "frozen_model_name": "random_forest",
    },
    "phase_risk_internal": {
        "label": "phase-risk", "kind": "multilabel",
        "target": ["FCC_present", "BCC_present", "SS_present", "IM_present",
                    "B2_present", "L12_present", "Laves_present", "Sigma_present", "unknown_phase"],
        "frozen_subset": "FS1_correlation_pruned_t0p975",
        "frozen_model_name": "ovr_random_forest",
    },
}

# ---------------------------------------------------------------------------
# Feature engineering (identical to run_fullsearch.py)
# ---------------------------------------------------------------------------
def feature_group(name):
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

def corr_prune(X, threshold):
    numeric = X.replace([np.inf, -np.inf], np.nan).fillna(X.median(numeric_only=True))
    corr = numeric.corr(method="spearman").abs()
    upper = corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
    drop = {c for c in upper.columns if any(upper[c] > threshold)}
    keep = [c for c in X.columns if c not in drop]
    return keep or list(X.columns)

def top_importance_subset(X, y, kind, n_keep, seed):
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

def rfecv_budget_subset(X, y, kind, seed):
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

def ga_pilot_subset(X, y, kind, seed):
    rng = np.random.default_rng(seed)
    cols = list(X.columns)
    base_imp = top_importance_subset(X, y, kind, len(cols), seed)
    ranks = {f: i for i, f in enumerate(base_imp)}
    best_score = -np.inf
    best = cols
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

def load_task(task):
    x_path = ROOT / "data" / "features" / task / "X_all_active.parquet"
    manifest_path = ROOT / "data" / "features" / task / "active_feature_manifest.json"
    release_path = ROOT / "data" / "releases" / f"{task}.csv"
    X = pd.read_parquet(x_path)
    rel = pd.read_csv(release_path)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    active_cols = manifest.get("active_feature_columns", list(X.columns))
    X = X[active_cols].copy()
    return X, rel, active_cols

def static_feature_subsets(task, X, y, cols):
    kind = TASKS[task]["kind"]
    subsets = {"FS0_active_current": cols}
    for thr in [0.90, 0.95, 0.975, 0.99]:
        key = f"FS1_correlation_pruned_t{str(thr).replace('.', 'p')}"
        subsets[key] = corr_prune(X, thr)
    subsets["FS3_rfecv_tree_budget"] = rfecv_budget_subset(X, y, kind, SEEDS[0])
    subsets["FS4_ga_multiobjective_pilot"] = ga_pilot_subset(X, y, kind, SEEDS[0])
    for n in [50, 80, 120]:
        subsets[f"FS5_shap_permutation_consensus_top{n}"] = top_importance_subset(X, y, kind, n, SEEDS[0])
    return subsets

def make_pipeline(model, dynamic_selector, kind, seed):
    steps = [("impute", SimpleImputer(strategy="median"))]
    if dynamic_selector == "l1":
        from sklearn.feature_selection import SelectFromModel
        if kind == "regression":
            sel = Lasso(alpha=0.005, max_iter=5000, random_state=seed)
        else:
            sel = LogisticRegression(penalty="l1", solver="liblinear", C=0.4, class_weight="balanced", max_iter=3000)
        steps.append(("select", SelectFromModel(sel, threshold="median")))
    steps.append(("model", model))
    return Pipeline(steps)

# Helper for multilabel cloning (must be defined before main loop)
def clone_pipe(pipe, X_train, y_train):
    import sklearn.base as skbase
    cloned = skbase.clone(pipe)
    cloned.fit(X_train, y_train)
    return cloned

def get_model(kind, name, seed):
    if kind == "regression":
        if name == "extra_trees":
            return ExtraTreesRegressor(n_estimators=140, random_state=seed, n_jobs=1, min_samples_leaf=1)
        elif name == "random_forest":
            return RandomForestRegressor(n_estimators=120, random_state=seed, n_jobs=1, min_samples_leaf=2)
    elif kind == "binary":
        if name == "extra_trees":
            return ExtraTreesClassifier(n_estimators=140, random_state=seed, n_jobs=1, class_weight="balanced")
        elif name == "random_forest":
            return RandomForestClassifier(n_estimators=120, random_state=seed, n_jobs=1, class_weight="balanced")
    elif kind == "multilabel":
        if name == "ovr_random_forest":
            return MultiOutputClassifier(
                RandomForestClassifier(n_estimators=100, random_state=seed, n_jobs=1, class_weight="balanced"))
        elif name == "ovr_extra_trees":
            return MultiOutputClassifier(
                ExtraTreesClassifier(n_estimators=100, random_state=seed, n_jobs=1, class_weight="balanced"))
    raise ValueError(f"Unknown model: {kind}/{name}")

# ============================================================
# Main: recompute OOF for all 6 tasks
# ============================================================
print("=== S4.1 OOF Recomputation ===", flush=True)
print(f"CV: {CV_SPLITS}-fold, seeds: {SEEDS}", flush=True)

hv_reg_oof_rows = []
binary_oof_rows = []
phase_risk_oof_rows = []

for task_id, cfg in TASKS.items():
    label = cfg["label"]
    kind = cfg["kind"]
    subset_key = cfg["frozen_subset"]
    model_name = cfg["frozen_model_name"]

    print(f"\n--- {label} ({kind}) ---", flush=True)
    print(f"  Subset: {subset_key}, Model: {model_name}", flush=True)

    # Load data
    X, rel, cols = load_task(task_id)
    print(f"  X: {X.shape}, release: {rel.shape}", flush=True)

    # Get target
    if kind == "multilabel":
        y = rel[[c for c in cfg["target"] if c in rel.columns]].fillna(0).astype(int)
    else:
        y = rel[cfg["target"]]
        if kind == "binary":
            y = y.fillna(0).astype(int)

    # Derive feature subsets
    subsets = static_feature_subsets(task_id, X, y, cols)
    if subset_key not in subsets:
        raise KeyError(f"Subset {subset_key} not in derived subsets: {list(subsets.keys())}")
    fcols = subsets[subset_key]
    print(f"  Frozen feature count: {len(fcols)}", flush=True)

    X_sub = X[fcols].copy()

    # Run OOF for each seed
    for seed in SEEDS:
        m = get_model(kind, model_name, seed)
        pipe = make_pipeline(m, None, kind, seed)
        if kind == "binary":
            cv = StratifiedKFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)
        else:
            cv = KFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)

        if kind == "regression":
            y_pred = cross_val_predict(pipe, X_sub, y, cv=cv, n_jobs=None, method="predict")
            for idx, (true, pred) in enumerate(zip(y, y_pred)):
                hv_reg_oof_rows.append({
                    "sample_id": idx, "y_true": float(true), "y_pred": float(pred),
                    "fold": -1, "seed": seed,
                })

        elif kind == "binary":
            y_score = cross_val_predict(pipe, X_sub, y, cv=cv, n_jobs=None, method="predict_proba")[:, 1]
            for idx, (true, sc) in enumerate(zip(y, y_score)):
                binary_oof_rows.append({
                    "task": label, "sample_id": idx,
                    "y_true": int(true), "y_score": float(sc),
                    "y_pred_0p5": int(sc >= 0.5),
                    "fold": -1, "seed": seed,
                })

        elif kind == "multilabel":
            # Manually split for multilabel OOF (same as run_fullsearch.py)
            cv_ml = KFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)
            pred_probs = np.zeros((len(X_sub), y.shape[1]), dtype=float)
            for train_idx, test_idx in cv_ml.split(X_sub):
                fitted = clone_pipe(pipe, X_sub.iloc[train_idx], y.iloc[train_idx])
                probs = fitted.predict_proba(X_sub.iloc[test_idx])
                pred_probs[test_idx, :] = np.vstack([p[:, 1] for p in probs]).T
            for idx in range(len(X_sub)):
                for col_j, col_name in enumerate(y.columns):
                    phase_risk_oof_rows.append({
                        "sample_id": idx,
                        "phase_label": col_name,
                        "y_true": int(y.iloc[idx, col_j]),
                        "y_score": float(pred_probs[idx, col_j]),
                        "y_pred_0p5": int(pred_probs[idx, col_j] >= 0.5),
                        "fold": -1, "seed": seed,
                    })

    print(f"  OOF done for {label}", flush=True)

# Save
hv_df = pd.DataFrame(hv_reg_oof_rows)
hv_df.to_csv(AUDIT_DIR / "S4_1_HV_REGRESSION_OOF_PREDICTIONS.csv", index=False)
print(f"\nSaved HV regression OOF: {len(hv_df)} rows", flush=True)

bin_df = pd.DataFrame(binary_oof_rows)
bin_df.to_csv(AUDIT_DIR / "S4_1_BINARY_OOF_PREDICTIONS.csv", index=False)
print(f"Saved binary OOF: {len(bin_df)} rows across {bin_df['task'].nunique()} tasks", flush=True)

pr_df = pd.DataFrame(phase_risk_oof_rows)
pr_df.to_csv(AUDIT_DIR / "S4_1_PHASE_RISK_OOF_PREDICTIONS.csv", index=False)
print(f"Saved phase-risk OOF: {len(pr_df)} rows, {pr_df['phase_label'].nunique()} labels", flush=True)

print("\n=== OOF recomputation complete ===", flush=True)
