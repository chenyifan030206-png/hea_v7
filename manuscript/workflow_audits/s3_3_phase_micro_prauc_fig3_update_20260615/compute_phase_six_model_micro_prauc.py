"""Audit-only phase-risk micro PR-AUC for the prior six Fig.3 comparators.

No fitted model objects are saved. This script uses the active phase-risk
release, active feature table, FS1 tau=0.975 feature subset, two fixed seeds,
and three-fold OOF evaluation. Outputs remain inside this workflow audit.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import KFold
from sklearn.multioutput import MultiOutputClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC


ROOT = Path(__file__).resolve().parents[3]
AUDIT = ROOT / "manuscript" / "workflow_audits" / "s3_3_phase_micro_prauc_fig3_update_20260615"
ORIG_FIG3_DATA = (
    ROOT
    / "manuscript"
    / "workflow_audits"
    / "fig3_vertical_deconflicted_redraw_20260603"
    / "DECONFLICTED_VERTICAL_FIG3_DATA_NO_DUMMY.csv"
)
X_PATH = ROOT / "data" / "features" / "phase_risk_internal" / "X_all_active.parquet"
MANIFEST_PATH = ROOT / "data" / "features" / "phase_risk_internal" / "active_feature_manifest.json"
RELEASE_PATH = ROOT / "data" / "releases" / "phase_risk_internal.csv"

LABELS = [
    "FCC_present",
    "BCC_present",
    "SS_present",
    "IM_present",
    "B2_present",
    "L12_present",
    "Laves_present",
    "Sigma_present",
    "unknown_phase",
]
SEEDS = [20260509, 20260510]
CV_SPLITS = 3
TAU = 0.975


def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    active_cols = manifest.get("active_feature_columns")
    if not active_cols:
        raise RuntimeError("active_feature_columns missing from phase-risk manifest.")
    X = pd.read_parquet(X_PATH)[active_cols].copy()
    rel = pd.read_csv(RELEASE_PATH)
    missing = [c for c in LABELS if c not in rel.columns]
    if missing:
        raise RuntimeError(f"Missing phase labels: {missing}")
    y = rel[LABELS].fillna(0).astype(int)
    if len(X) != len(y):
        raise RuntimeError(f"X/y length mismatch: {len(X)} vs {len(y)}")
    return X, y


def corr_prune(X: pd.DataFrame, threshold: float) -> list[str]:
    numeric = X.replace([np.inf, -np.inf], np.nan).fillna(X.median(numeric_only=True))
    corr = numeric.corr(method="spearman").abs()
    upper = corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
    drop = {column for column in upper.columns if any(upper[column] > threshold)}
    keep = [c for c in X.columns if c not in drop]
    return keep or list(X.columns)


def estimator(model_key: str, seed: int):
    if model_key == "ovr_random_forest":
        return MultiOutputClassifier(
            RandomForestClassifier(n_estimators=100, random_state=seed, n_jobs=1, class_weight="balanced")
        )
    if model_key == "ovr_extra_trees":
        return MultiOutputClassifier(
            ExtraTreesClassifier(n_estimators=100, random_state=seed, n_jobs=1, class_weight="balanced")
        )
    if model_key == "ovr_knn":
        return MultiOutputClassifier(KNeighborsClassifier(n_neighbors=5))
    if model_key == "ovr_logistic_l2":
        return MultiOutputClassifier(
            Pipeline(
                [
                    ("scale", StandardScaler()),
                    (
                        "clf",
                        LogisticRegression(
                            max_iter=3000,
                            class_weight="balanced",
                            solver="liblinear",
                            random_state=seed,
                        ),
                    ),
                ]
            )
        )
    if model_key == "ovr_gaussian_nb":
        return MultiOutputClassifier(GaussianNB())
    if model_key == "ovr_linear_svc":
        return MultiOutputClassifier(
            Pipeline(
                [
                    ("scale", StandardScaler()),
                    ("clf", LinearSVC(class_weight="balanced", random_state=seed, max_iter=5000)),
                ]
            )
        )
    raise ValueError(model_key)


def output_scores(fitted, X_test: pd.DataFrame) -> np.ndarray:
    if hasattr(fitted, "predict_proba"):
        probs = fitted.predict_proba(X_test)
        return np.vstack([p[:, 1] for p in probs]).T
    if hasattr(fitted, "decision_function"):
        scores = fitted.decision_function(X_test)
        return np.asarray(scores, dtype=float)
    if hasattr(fitted, "estimators_"):
        cols = []
        for est in fitted.estimators_:
            if hasattr(est, "predict_proba"):
                cols.append(est.predict_proba(X_test)[:, 1])
            elif hasattr(est, "decision_function"):
                cols.append(est.decision_function(X_test))
            else:
                raise RuntimeError(f"Estimator {type(est)} has no probability or score output.")
        return np.vstack(cols).T
    raise RuntimeError("Estimator has neither predict_proba nor decision_function.")


def evaluate_model(model_key: str, X: pd.DataFrame, y: pd.DataFrame, seed: int) -> tuple[float, dict[str, float]]:
    cv = KFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)
    oof = np.zeros((len(X), y.shape[1]), dtype=float)
    for train_idx, test_idx in cv.split(X):
        pipe = Pipeline([("impute", SimpleImputer(strategy="median")), ("model", estimator(model_key, seed))])
        fitted = clone(pipe).fit(X.iloc[train_idx], y.iloc[train_idx])
        oof[test_idx, :] = output_scores(fitted.named_steps["model"], fitted.named_steps["impute"].transform(X.iloc[test_idx]))
    label_scores = {}
    for idx, label in enumerate(y.columns):
        label_scores[f"{label}_PR_AUC"] = average_precision_score(y.iloc[:, idx].to_numpy(), oof[:, idx])
    micro = average_precision_score(y.to_numpy().ravel(), oof.ravel())
    return micro, label_scores


def main() -> None:
    AUDIT.mkdir(parents=True, exist_ok=True)
    X_all, y = load_data()
    keep = corr_prune(X_all, TAU)
    X = X_all[keep].copy()
    if len(keep) != 148:
        raise RuntimeError(f"Expected 148 FS1_t0p975 features, observed {len(keep)}")

    fig_data = pd.read_csv(ORIG_FIG3_DATA)
    phase_models = fig_data.loc[fig_data["task"] == "phase-risk", "model_key"].tolist()
    if len(phase_models) != 6:
        raise RuntimeError(f"Expected six prior phase comparators, observed {len(phase_models)}")

    rows = []
    label_rows = []
    for model_key in phase_models:
        for seed in SEEDS:
            micro, label_scores = evaluate_model(model_key, X, y, seed)
            rows.append(
                {
                    "task": "phase-risk",
                    "task_id": "phase_risk_internal",
                    "model_key": model_key,
                    "seed": seed,
                    "feature_subset": "FS1_correlation_pruned_t0p975",
                    "feature_count": len(keep),
                    "metric": "micro_PR_AUC",
                    "metric_value": micro,
                    "protocol": "audit_only_3fold_oof_no_model_saved",
                }
            )
            for label, value in label_scores.items():
                label_rows.append(
                    {
                        "model_key": model_key,
                        "seed": seed,
                        "feature_subset": "FS1_correlation_pruned_t0p975",
                        "metric": label,
                        "metric_value": value,
                    }
                )

    per_seed = pd.DataFrame(rows)
    summary = (
        per_seed.groupby(["task", "task_id", "model_key", "feature_subset", "feature_count"], as_index=False)[
            "metric_value"
        ]
        .agg(["mean", "std"])
        .reset_index()
        .rename(columns={"mean": "micro_PR_AUC_mean", "std": "micro_PR_AUC_std"})
    )
    summary["parsimony_bonus"] = 1.0 / summary["feature_count"].astype(float)
    summary["selection_score"] = (
        summary["micro_PR_AUC_mean"] - 0.15 * summary["micro_PR_AUC_std"] + 0.02 * summary["parsimony_bonus"]
    )
    summary = summary.sort_values("selection_score", ascending=False)
    summary["rank_by_selection_score"] = np.arange(1, len(summary) + 1)

    per_seed.to_csv(AUDIT / "PHASE_SIX_MODEL_MICRO_PRAUC_PER_SEED.csv", index=False)
    pd.DataFrame(label_rows).to_csv(AUDIT / "PHASE_SIX_MODEL_LABEL_PRAUC_PER_SEED.csv", index=False)
    summary.to_csv(AUDIT / "PHASE_SIX_MODEL_MICRO_PRAUC_SUMMARY.csv", index=False)
    (AUDIT / "PHASE_SIX_MODEL_FEATURES_FS1_T0P975.txt").write_text("\n".join(keep) + "\n", encoding="utf-8")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
