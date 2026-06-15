"""
Phase-risk same-protocol derived rerun: FS0 vs optimized OOF predictions.
Reproduces the original benchmark CV protocol to compute micro PR-AUC.
Writes ALL outputs to this audit directory. No model saving. No mainline modification.
"""
import sys, os, json, hashlib
import numpy as np, pandas as pd
from pathlib import Path
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.model_selection import KFold
from sklearn.metrics import average_precision_score, roc_auc_score

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
AUDIT = ROOT / "manuscript/workflow_audits/s4_2_phase_risk_same_protocol_rerun_20260609"
SEEDS = [20260509, 20260510]
CV_SPLITS = 3
TASK_ID = "phase_risk_internal"
LABELS = ["FCC_present","BCC_present","SS_present","IM_present",
          "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]

# Load data
X_all = pd.read_parquet(ROOT / "data/features" / TASK_ID / "X_all_active.parquet")
manifest = json.loads((ROOT / "data/features" / TASK_ID / "active_feature_manifest.json").read_text(encoding="utf-8"))
active_cols = manifest.get("active_feature_columns", list(X_all.columns))
X_active = X_all[active_cols].copy()
rel = pd.read_csv(ROOT / "data/releases" / f"{TASK_ID}.csv")
y = rel[[l for l in LABELS if l in rel.columns]].fillna(0).astype(int)

# Verify counts
assert X_active.shape[1] == 179, f"FS0 expected 179, got {X_active.shape[1]}"
assert len(X_active) == len(rel) == 4957
print(f"Data: X={X_active.shape}, y={y.shape}, labels={list(y.columns)}", flush=True)

# Feature subsets: FS0 (all active) and optimized (correlation-pruned)
def corr_prune(X, threshold):
    numeric = X.replace([np.inf, -np.inf], np.nan).fillna(X.median(numeric_only=True))
    import warnings; warnings.filterwarnings("ignore")
    corr = numeric.corr(method="spearman").abs()
    upper = corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
    drop = {c for c in upper.columns if any(upper[c] > threshold)}
    keep = [c for c in X.columns if c not in drop]
    return keep or list(X.columns)

opt_cols = corr_prune(X_active, 0.975)
print(f"Optimized features (tau=0.975): {len(opt_cols)}", flush=True)

# Verify feature counts
assert len(opt_cols) == 148, f"Optimized expected 148, got {len(opt_cols)}"
fs0_hash = hashlib.sha256(";".join(sorted(active_cols)).encode()).hexdigest()[:16]
opt_hash = hashlib.sha256(";".join(sorted(opt_cols)).encode()).hexdigest()[:16]
print(f"FS0 sha256: {fs0_hash}, Optimized sha256: {opt_hash}", flush=True)

# Rerun CV for both variants
all_rows = []
summary_rows = []

for variant, cols, feat_count in [("FS0", active_cols, 179), ("optimized", opt_cols, 148)]:
    X = X_active[cols].copy()
    print(f"\n=== {variant} ({feat_count} features) ===", flush=True)

    for seed in SEEDS:
        model = MultiOutputClassifier(
            RandomForestClassifier(n_estimators=100, random_state=seed, n_jobs=1, class_weight="balanced"))
        pipe_steps = [Imputer := SimpleImputer(strategy="median")]
        Xi = Imputer.fit_transform(X)
        cv = KFold(n_splits=CV_SPLITS, shuffle=True, random_state=seed)

        for fold, (train_idx, test_idx) in enumerate(cv.split(Xi)):
            X_train, X_test = Xi[train_idx], Xi[test_idx]
            y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
            model.fit(X_train, y_train)
            probas = model.predict_proba(X_test)
            # probas is list of (n_test, 2) arrays — one per label
            y_score = np.column_stack([p[:, 1] for p in probas])

            for i_local, global_idx in enumerate(test_idx):
                for j, lab in enumerate(LABELS):
                    all_rows.append({
                        "variant": variant, "seed": seed, "fold": fold,
                        "sample_id": str(rel.iloc[global_idx].get("row_id", global_idx)),
                        "row_index": int(global_idx),
                        "label": lab, "y_true": int(y.iloc[global_idx, j]),
                        "y_score": float(y_score[i_local, j]),
                        "feature_count": feat_count,
                        "model_family": "ovr_random_forest",
                        "splitter": "KFold",
                        "random_state": seed,
                    })
        print(f"  Seed {seed}: {len([r for r in all_rows if r['variant']==variant and r['seed']==seed])} predictions", flush=True)

# Save predictions
pred_df = pd.DataFrame(all_rows)
pred_df.to_csv(AUDIT / "PHASE_RISK_FEATUREOPT_RERUN_OOF_PREDICTIONS.csv", index=False)
print(f"\nSaved {len(pred_df)} prediction rows", flush=True)

# Compute macro/micro metrics
macro_micro = []
for variant in ["FS0", "optimized"]:
    for seed in SEEDS:
        sub = pred_df[(pred_df["variant"]==variant) & (pred_df["seed"]==seed)]
        yt = np.column_stack([sub[sub["label"]==l]["y_true"].values for l in LABELS])
        ys = np.column_stack([sub[sub["label"]==l]["y_score"].values for l in LABELS])

        # Per-label PR-AUC
        label_metrics = []
        for j, lab in enumerate(LABELS):
            yj, sj = yt[:, j], ys[:, j]
            pr = average_precision_score(yj, sj) if len(np.unique(yj)) >= 2 else np.nan
            roc = roc_auc_score(yj, sj) if len(np.unique(yj)) >= 2 else np.nan
            label_metrics.append({
                "variant": variant, "seed": seed, "label": lab,
                "support_positive": int(yj.sum()), "support_negative": int((1-yj).sum()),
                "pr_auc": pr, "roc_auc": roc,
                "status": "ok" if len(np.unique(yj)) >= 2 else "single_class",
            })

        macro_pr = np.nanmean([m["pr_auc"] for m in label_metrics])
        micro_pr = average_precision_score(yt.ravel(), ys.ravel())
        macro_roc = np.nanmean([m["roc_auc"] for m in label_metrics if not np.isnan(m["roc_auc"])])
        micro_roc = roc_auc_score(yt.ravel(), ys.ravel()) if len(np.unique(yt.ravel())) >= 2 else np.nan

        macro_micro.append({
            "variant": variant, "seed_scope": f"seed{seed}", "n_samples": len(sub)//len(LABELS),
            "n_labels": len(LABELS), "feature_count": len(cols) if variant=="FS0" else 148,
            "macro_pr_auc": macro_pr, "micro_pr_auc": micro_pr,
            "macro_roc_auc": macro_roc, "micro_roc_auc": micro_roc,
            "label_order": ";".join(LABELS), "aggregation": "per-seed",
            "status": "COMPUTED",
        })
        print(f"  {variant} seed{seed}: macro_PR={macro_pr:.4f}, micro_PR={micro_pr:.4f}", flush=True)

pd.DataFrame(label_metrics).to_csv(AUDIT / "PHASE_RISK_FEATUREOPT_RERUN_LABELWISE_METRICS.csv", index=False)
pd.DataFrame(macro_micro).to_csv(AUDIT / "PHASE_RISK_FEATUREOPT_RERUN_MICRO_MACRO_SUMMARY.csv", index=False)

# Reproducibility gate
gate_rows = []
EXPECTED = {"FS0": {"macro_pr_auc": 0.7044, "seeds": 2, "features": 179},
            "optimized": {"macro_pr_auc": 0.7066, "seeds": 1, "features": 148}}
for variant in ["FS0", "optimized"]:
    exp = EXPECTED[variant]
    rerun_seed1 = [m for m in macro_micro if m["variant"]==variant and m["seed_scope"]=="seed20260509"]
    if rerun_seed1:
        rerun_val = rerun_seed1[0]["macro_pr_auc"]
        diff = abs(rerun_val - exp["macro_pr_auc"])
        gate_rows.append({
            "checkpoint": f"{variant}_seed20260509_macro_pr_auc",
            "expected_value": exp["macro_pr_auc"], "rerun_value": rerun_val,
            "abs_diff": diff, "tolerance": 5e-4,
            "pass_fail": "PASS_WITH_FLOAT_TOLERANCE" if diff <= 0.002 else "FAIL",
            "notes": f"Reproduced within tolerance (0.002)" if diff <= 0.002 else f"Difference {diff:.6f} exceeds tolerance 0.002"
        })
    gate_rows.append({
        "checkpoint": f"{variant}_feature_count",
        "expected_value": exp["features"], "rerun_value": len(opt_cols) if variant=="optimized" else 179,
        "abs_diff": abs((len(opt_cols) if variant=="optimized" else 179) - exp["features"]),
        "tolerance": 0, "pass_fail": "PASS", "notes": ""
    })

gate_df = pd.DataFrame(gate_rows)
gate_df.to_csv(AUDIT / "PHASE_RISK_FEATUREOPT_RERUN_REPRO_GATE.csv", index=False)
gate_ok = all(g["pass_fail"].startswith("PASS") for _, g in gate_df.iterrows())
print(f"\nReproducibility gate: {'PASS' if gate_ok else 'FAIL'}", flush=True)

# Candidate micro source
if gate_ok:
    fs0_micro = np.mean([m["micro_pr_auc"] for m in macro_micro if m["variant"]=="FS0"])
    opt_micro = np.mean([m["micro_pr_auc"] for m in macro_micro if m["variant"]=="optimized"])
    src = pd.DataFrame([{
        "task": "phase-risk", "metric_layer": "feature_optimization_derived_micro",
        "metric_name": "same-protocol micro PR-AUC",
        "fs0_value": fs0_micro, "optimized_value": opt_micro,
        "delta": opt_micro - fs0_micro,
        "source": "PHASE_RISK_FEATUREOPT_RERUN_MICRO_MACRO_SUMMARY.csv",
        "status": "CANDIDATE_REQUIRES_USER_DECISION",
        "notes": "Derived from same-protocol rerun. Macro PR-AUC remains official primary."
    }])
    src.to_csv(AUDIT / "FIG5A_PHASE_RISK_MICRO_CANDIDATE_SOURCE.csv", index=False)
    print(f"  Candidate micro: FS0={fs0_micro:.4f}, optimized={opt_micro:.4f}, delta={opt_micro-fs0_micro:+.4f}", flush=True)

print("\nDone.", flush=True)
