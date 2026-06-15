"""
Challenger HPO v1 — HPO screening + nested confirmation.
Branch-isolated. Does NOT overwrite frozen mainline models.
Outputs to manuscript/workflow_audits/challenger_hpo_v1_20260603/
"""
import os, math, json, time, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from pathlib import Path
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score, RandomizedSearchCV
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, average_precision_score
from sklearn.ensemble import (RandomForestRegressor, RandomForestClassifier,
    ExtraTreesRegressor, ExtraTreesClassifier,
    GradientBoostingRegressor, GradientBoostingClassifier,
    HistGradientBoostingRegressor, HistGradientBoostingClassifier)
from sklearn.multiclass import OneVsRestClassifier
from scipy.stats import randint, uniform, loguniform

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT_DIR = ROOT / "manuscript/workflow_audits/challenger_hpo_v1_20260603"
MODEL_OUT = ROOT / "models/challenger_hpo_v1"
FEAT_DIR = ROOT / "data/features"
for d in [OUT_DIR, MODEL_OUT, OUT_DIR/"performance_outputs"]: d.mkdir(parents=True, exist_ok=True)

SEEDS = [20260509, 20260510]
CV_SPLITS = 3
N_ITER_HPO = 40  # trials per model family per task

TASKS = {
    "performance_hv_regression": {"label":"HV regression","kind":"regression","target":"target_value","primary":"R2"},
    "performance_hv_high_cls": {"label":"HV-high","kind":"binary","target":"label","primary":"PR_AUC"},
    "performance_ys_high_cls": {"label":"YS-high","kind":"binary","target":"label","primary":"PR_AUC"},
    "performance_uts_high_cls": {"label":"UTS-high","kind":"binary","target":"label","primary":"PR_AUC"},
    "performance_elong_good_cls": {"label":"EL-good","kind":"binary","target":"label","primary":"PR_AUC"},
    "phase_risk_internal": {"label":"phase-risk","kind":"multilabel",
        "target":["FCC_present","BCC_present","SS_present","IM_present","B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"],
        "primary":"macro_PR_AUC"},
}

# Old frozen baseline scores from expanded benchmark
BASELINE = {
    "performance_hv_regression": {"model":"ET","score":0.7958,"primary_val":0.8180},
    "performance_hv_high_cls": {"model":"RF","score":0.9379,"primary_val":0.9495},
    "performance_ys_high_cls": {"model":"RF","score":0.8571,"primary_val":0.8954},
    "performance_uts_high_cls": {"model":"RF","score":0.8419,"primary_val":0.8698},
    "performance_elong_good_cls": {"model":"RF","score":0.8444,"primary_val":0.8707},
    "phase_risk_internal": {"model":"ovr-RF","score":0.7074,"primary_val":0.8585},
}

# HPO search spaces
RF_REG_SPACE = {
    "model__n_estimators": randint(150, 600),
    "model__max_depth": [None, 5, 10, 20, 40],
    "model__min_samples_leaf": randint(1, 10),
    "model__min_samples_split": randint(2, 20),
    "model__max_features": ["sqrt", "log2", 0.5, 0.8, 1.0],
    "model__bootstrap": [True, False],
}
ET_REG_SPACE = {
    "model__n_estimators": randint(150, 600),
    "model__max_depth": [None, 5, 10, 20, 40],
    "model__min_samples_leaf": randint(1, 10),
    "model__min_samples_split": randint(2, 20),
    "model__max_features": ["sqrt", "log2", 0.5, 0.8, 1.0],
    "model__bootstrap": [False, True],
}
GBM_REG_SPACE = {
    "model__n_estimators": randint(80, 500),
    "model__learning_rate": loguniform(0.01, 0.2),
    "model__max_depth": randint(2, 5),
    "model__min_samples_leaf": randint(1, 20),
    "model__subsample": uniform(0.6, 0.4),
    "model__max_features": [None, "sqrt", "log2"],
}
HGB_REG_SPACE = {
    "model__max_iter": randint(80, 500),
    "model__learning_rate": loguniform(0.01, 0.2),
    "model__max_leaf_nodes": randint(15, 63),
    "model__max_depth": [None, 3, 5, 7, 10],
    "model__min_samples_leaf": randint(5, 40),
    "model__l2_regularization": loguniform(1e-6, 1.0),
}
RF_CLS_SPACE = {
    "model__n_estimators": randint(150, 600),
    "model__max_depth": [None, 5, 10, 20, 40],
    "model__min_samples_leaf": randint(1, 10),
    "model__min_samples_split": randint(2, 20),
    "model__max_features": ["sqrt", "log2", 0.5, 0.8, 1.0],
    "model__class_weight": [None, "balanced"],
    "model__bootstrap": [True, False],
}
ET_CLS_SPACE = {
    "model__n_estimators": randint(150, 600),
    "model__max_depth": [None, 5, 10, 20, 40],
    "model__min_samples_leaf": randint(1, 10),
    "model__min_samples_split": randint(2, 20),
    "model__max_features": ["sqrt", "log2", 0.5, 0.8, 1.0],
    "model__class_weight": [None, "balanced"],
    "model__bootstrap": [False, True],
}
GBM_CLS_SPACE = {
    "model__n_estimators": randint(80, 500),
    "model__learning_rate": loguniform(0.01, 0.2),
    "model__max_depth": randint(2, 5),
    "model__min_samples_leaf": randint(1, 20),
    "model__subsample": uniform(0.6, 0.4),
    "model__max_features": [None, "sqrt", "log2"],
}
HGB_CLS_SPACE = {
    "model__max_iter": randint(80, 500),
    "model__learning_rate": loguniform(0.01, 0.2),
    "model__max_leaf_nodes": randint(15, 63),
    "model__max_depth": [None, 3, 5, 7, 10],
    "model__min_samples_leaf": randint(5, 40),
    "model__l2_regularization": loguniform(1e-6, 1.0),
}

# Challenger candidates per task
CANDIDATES = {
    "performance_hv_regression": [
        ("RF", RandomForestRegressor(n_estimators=120, random_state=42, n_jobs=1), RF_REG_SPACE, False),
        ("ET", ExtraTreesRegressor(n_estimators=140, random_state=42, n_jobs=1), ET_REG_SPACE, False),
        ("GBM", GradientBoostingRegressor(random_state=42), GBM_REG_SPACE, False),
        ("HGB", HistGradientBoostingRegressor(random_state=42), HGB_REG_SPACE, False),
    ],
    "performance_hv_high_cls": [
        ("RF", RandomForestClassifier(n_estimators=120, random_state=42, n_jobs=1), RF_CLS_SPACE, False),
        ("ET", ExtraTreesClassifier(n_estimators=140, random_state=42, n_jobs=1), ET_CLS_SPACE, False),
        ("GBM", GradientBoostingClassifier(random_state=42), GBM_CLS_SPACE, False),
        ("HGB", HistGradientBoostingClassifier(random_state=42), HGB_CLS_SPACE, False),
    ],
    "performance_ys_high_cls": [
        ("RF", RandomForestClassifier(n_estimators=120, random_state=42, n_jobs=1), RF_CLS_SPACE, False),
        ("ET", ExtraTreesClassifier(n_estimators=140, random_state=42, n_jobs=1), ET_CLS_SPACE, False),
        ("GBM", GradientBoostingClassifier(random_state=42), GBM_CLS_SPACE, False),
        ("HGB", HistGradientBoostingClassifier(random_state=42), HGB_CLS_SPACE, False),
    ],
    "performance_uts_high_cls": [
        ("RF", RandomForestClassifier(n_estimators=120, random_state=42, n_jobs=1), RF_CLS_SPACE, False),
        ("ET", ExtraTreesClassifier(n_estimators=140, random_state=42, n_jobs=1), ET_CLS_SPACE, False),
        ("GBM", GradientBoostingClassifier(random_state=42), GBM_CLS_SPACE, False),
        ("HGB", HistGradientBoostingClassifier(random_state=42), HGB_CLS_SPACE, False),
    ],
    "performance_elong_good_cls": [
        ("RF", RandomForestClassifier(n_estimators=120, random_state=42, n_jobs=1), RF_CLS_SPACE, False),
        ("ET", ExtraTreesClassifier(n_estimators=140, random_state=42, n_jobs=1), ET_CLS_SPACE, False),
        ("GBM", GradientBoostingClassifier(random_state=42), GBM_CLS_SPACE, False),
        ("HGB", HistGradientBoostingClassifier(random_state=42), HGB_CLS_SPACE, False),
    ],
    "phase_risk_internal": [
        ("ovr-RF", OneVsRestClassifier(RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=1)), {}, False),
        ("ovr-ET", OneVsRestClassifier(ExtraTreesClassifier(n_estimators=100, random_state=42, n_jobs=1)), {}, False),
        ("ovr-GBM", OneVsRestClassifier(GradientBoostingClassifier(random_state=42)), {}, False),
    ],
}

def load_data(task_id):
    import joblib
    bundle = joblib.load(ROOT / f"models/feature_optimized_mainline_v2_refreeze_completion/{task_id}__v2_refreeze_candidate.joblib")
    feats = bundle.get("features", [])
    X = pd.read_parquet(FEAT_DIR / task_id / "X_all_active.parquet")
    if feats: X = X[[f for f in feats if f in X.columns]]
    rel = pd.read_csv(ROOT / "data/releases" / f"{task_id}.csv")
    cfg = TASKS[task_id]
    if cfg["kind"] == "multilabel":
        labels = [c for c in cfg["target"] if c in rel.columns]
        y = rel[labels].fillna(0).astype(int)
    else:
        y = rel[cfg["target"]]
        if cfg["kind"] == "binary": y = y.fillna(0).astype(int)
    return X, y, len(feats) if feats else X.shape[1]

def cv_scorer_regression(estimator, X, y):
    y_pred = estimator.predict(X)
    return r2_score(y, y_pred)

def cv_scorer_binary(estimator, X, y):
    try:
        prob = estimator.predict_proba(X)[:, 1]
    except (AttributeError, TypeError):
        prob = estimator.decision_function(X)
    return average_precision_score(y, prob)

def cv_scorer_multilabel(estimator, X, y):
    try:
        prob = estimator.predict_proba(X)
    except (AttributeError, TypeError):
        prob = estimator.decision_function(X)
    if isinstance(prob, list):
        prob = np.column_stack([p[:,1] if p.ndim>1 else p for p in prob])
    if prob.ndim == 1: prob = prob.reshape(-1,1)
    scores = []
    for j in range(y.shape[1]):
        if y.iloc[:,j].nunique() > 1:
            scores.append(average_precision_score(y.iloc[:,j], prob[:,j]))
    return np.mean(scores) if scores else 0.0

def run_nested_confirmation(task_id, model_family, best_params, use_scaler):
    """Evaluate best HPO config under old mainline outer protocol."""
    X, y, feat_count = load_data(task_id)
    kind = TASKS[task_id]["kind"]
    primary = TASKS[task_id]["primary"]

    # Rebuild pipeline with best params
    candidates = CANDIDATES[task_id]
    base_model = None
    for mkey, model, space, scaler in candidates:
        if mkey == model_family:
            base_model = model.__class__(**{k.replace("model__",""):v for k,v in best_params.items()})
            break
    if base_model is None:
        return None, None, None, "model_not_found"

    rows = []
    for seed in SEEDS:
        if kind == "binary":
            cv = StratifiedKFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)
        else:
            cv = KFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)
        try:
            pipe = Pipeline([("impute", SimpleImputer(strategy="median")), ("model", base_model)])
            if use_scaler:
                pipe.steps.insert(1, ("scale", StandardScaler()))
            if kind == "regression":
                scorer = cv_scorer_regression
            elif kind == "binary":
                scorer = cv_scorer_binary
            else:
                scorer = cv_scorer_multilabel
            score = cross_val_score(pipe, X, y, cv=cv, scoring=scorer, n_jobs=1)
            for s in score:
                rows.append({"seed": seed, "fold_protocol": f"{CV_SPLITS}-fold", primary: s})
        except Exception as e:
            return None, None, None, str(e)[:200]

    if not rows:
        return None, None, None, "no_rows"
    vals = [r[primary] for r in rows]
    mean_m = np.mean(vals)
    std_m = np.std(vals)
    parsimony = 1.0 / max(feat_count, 1)
    sel_score = mean_m - 0.15 * std_m + 0.02 * parsimony
    return mean_m, std_m, sel_score, "ok"

print("=== Challenger HPO v1 ===\n")

hpo_trials = []
hpo_best = []
nested_rows = []
gate_rows = []

for task_id, cfg in TASKS.items():
    print(f"\n{'='*50}")
    print(f"  {cfg['label']}")
    X, y, feat_count = load_data(task_id)
    kind = cfg["kind"]
    primary = cfg["primary"]
    baseline = BASELINE[task_id]

    if kind == "regression":
        scorer_fn = cv_scorer_regression
    elif kind == "binary":
        scorer_fn = cv_scorer_binary
    else:
        scorer_fn = cv_scorer_multilabel

    for mkey, model, space, use_scaler in CANDIDATES[task_id]:
        print(f"    [{mkey}] HPO screening...")
        pipe = Pipeline([("impute", SimpleImputer(strategy="median")), ("model", model)])
        if use_scaler:
            pipe.steps.insert(1, ("scale", StandardScaler()))
        cv = KFold(n_splits=CV_SPLITS, shuffle=True, random_state=SEEDS[0])
        hpo = RandomizedSearchCV(pipe, space, n_iter=N_ITER_HPO, cv=cv, scoring=scorer_fn,
                                 random_state=SEEDS[0], n_jobs=1, error_score="raise")
        try:
            hpo.fit(X, y)
            best_params = hpo.best_params_
            cv_mean = hpo.best_score_
            cv_std = hpo.cv_results_["std_test_score"][hpo.best_index_]
            status = "ok"
        except Exception as e:
            best_params = {}
            cv_mean = np.nan
            cv_std = np.nan
            status = f"failed:{str(e)[:100]}"
        hpo_trials.append({"task_id": task_id, "task_label": cfg["label"], "model_family": mkey,
            "best_params_json": json.dumps({k:str(v) for k,v in best_params.items()}) if best_params else "",
            "best_inner_cv_primary_mean": round(cv_mean,4) if not np.isnan(cv_mean) else np.nan,
            "best_inner_cv_primary_std": round(cv_std,4) if not np.isnan(cv_std) else np.nan,
            "status": status})
        hpo_best.append({"task_id": task_id, "task_label": cfg["label"], "model_family": mkey,
            "best_inner_cv_primary_mean": round(cv_mean,4) if not np.isnan(cv_mean) else np.nan})

        if status != "ok":
            print(f"      FAILED: {status}")
            continue
        print(f"      HPO best cv={cv_mean:.4f}")

        # Nested confirmation
        mean_m, std_m, sel_score, nstatus = run_nested_confirmation(task_id, mkey, best_params, use_scaler)
        if nstatus != "ok":
            print(f"      Nested FAILED: {nstatus}")
            continue

        nested_rows.append({"task_id": task_id, "task_label": cfg["label"], "model_family": mkey,
            "feature_count": feat_count, "primary_metric_name": primary,
            "primary_metric_mean": round(mean_m,4), "primary_metric_std": round(std_m,5),
            "parsimony_bonus": round(1.0/max(feat_count,1),5), "selection_score": round(sel_score,4)})
        delta = sel_score - baseline["score"]
        beats = delta > 0.005
        if delta >= 0.010 and std_m <= baseline.get("primary_std", 0.1)*1.5:
            gate = "PASS_STRONG"
        elif delta >= 0.005:
            gate = "PASS_WEAK"
        else:
            gate = "NO_GAIN"
        gate_rows.append({"task_id": task_id, "task_label": cfg["label"], "model_family": mkey,
            "old_frozen_score": baseline["score"], "challenger_score": round(sel_score,4),
            "delta_selection_score": round(delta,4), "gate_decision": gate})
        print(f"      Nested: sel={sel_score:.4f} (delta={delta:+.4f}) → {gate}")

# Write outputs
pd.DataFrame(hpo_trials).to_csv(OUT_DIR / "performance_outputs/hpo_screening_results.csv", index=False)
pd.DataFrame(hpo_best).to_csv(OUT_DIR / "performance_outputs/hpo_best_params.csv", index=False)
pd.DataFrame(nested_rows).to_csv(OUT_DIR / "performance_outputs/nested_confirmation_results.csv", index=False)
pd.DataFrame(gate_rows).to_csv(OUT_DIR / "performance_outputs/performance_gate_decisions.csv", index=False)
print(f"\nDone. HPO trials: {len(hpo_trials)}, Nested: {len(nested_rows)}, Gate: {len(gate_rows)}")
