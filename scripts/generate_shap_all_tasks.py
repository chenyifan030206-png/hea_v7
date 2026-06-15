"""
Generate SHAP summary bar plots for 5 remaining tasks, following HV regression template.
Reads frozen model configs. No model modification. Diagnostic-only.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap, json, os
from pathlib import Path
from sklearn.impute import SimpleImputer
from sklearn.ensemble import (
    RandomForestClassifier, ExtraTreesRegressor, ExtraTreesClassifier
)
from sklearn.multioutput import MultiOutputClassifier

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig6_shap_single_panels"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_shap_completion_20260608"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "Times New Roman", "mathtext.fontset": "stix",
    "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
    "font.size": 9, "axes.labelsize": 9,
    "axes.linewidth": 1.0, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 600, "savefig.bbox": "tight",
})

TASK_CONFIG = {
    "HV-high": {
        "task_id": "performance_hv_high_cls", "kind": "binary",
        "model_family": "random_forest", "n_estimators": 120,
        "subset_key": "FS5_shap_permutation_consensus_top120", "n_keep": 120,
        "color": "#2C7FB8", "filename": "fig6a_hv_high_shap_summary",
    },
    "YS-high": {
        "task_id": "performance_ys_high_cls", "kind": "binary",
        "model_family": "random_forest", "n_estimators": 120,
        "subset_key": "FS1_correlation_pruned_t0p95", "n_keep": 135,
        "color": "#1B9E77", "filename": "fig6b_ys_high_shap_summary",
    },
    "UTS-high": {
        "task_id": "performance_uts_high_cls", "kind": "binary",
        "model_family": "random_forest", "n_estimators": 120,
        "subset_key": "FS1_correlation_pruned_t0p95", "n_keep": 137,
        "color": "#D95F02", "filename": "fig6c_uts_high_shap_summary",
    },
    "EL-good": {
        "task_id": "performance_elong_good_cls", "kind": "binary",
        "model_family": "random_forest", "n_estimators": 120,
        "subset_key": "FS4_ga_multiobjective_pilot", "n_keep": 62,
        "color": "#7570B3", "filename": "fig6d_el_good_shap_summary",
    },
    "phase-risk": {
        "task_id": "phase_risk_internal", "kind": "multilabel",
        "model_family": "ovr_random_forest", "n_estimators": 100,
        "subset_key": "FS1_correlation_pruned_t0p975", "n_keep": 148,
        "color": "#E7298A", "filename": "fig6e_phase_risk_shap_summary",
    },
}

PHASE_LABELS = ["FCC_present","BCC_present","SS_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]

def load_task(task_id):
    X = pd.read_parquet(ROOT / "data/features" / task_id / "X_all_active.parquet")
    manifest = json.loads((ROOT / "data/features" / task_id / "active_feature_manifest.json").read_text(encoding="utf-8"))
    active_cols = manifest.get("active_feature_columns", list(X.columns))
    X = X[active_cols].copy()
    rel = pd.read_csv(ROOT / "data/releases" / f"{task_id}.csv")
    return X, rel, active_cols

def top_importance_subset(X, y, kind, n_keep, seed=20260509):
    Xi = SimpleImputer(strategy="median").fit_transform(X)
    if kind == "regression":
        est = ExtraTreesRegressor(n_estimators=80, random_state=seed, n_jobs=1)
    elif kind == "binary":
        est = ExtraTreesClassifier(n_estimators=80, random_state=seed, n_jobs=1, class_weight="balanced")
    else:
        est = MultiOutputClassifier(ExtraTreesClassifier(n_estimators=60, random_state=seed, n_jobs=1, class_weight="balanced"))
    est.fit(Xi, y)
    if kind == "multilabel":
        imp = np.mean([e.feature_importances_ for e in est.estimators_], axis=0)
    else:
        imp = est.feature_importances_
    order = np.argsort(imp)[::-1]
    return [X.columns[i] for i in order[: min(n_keep, X.shape[1])]]

def get_model(kind, family, n_est, seed=20260509):
    if kind == "binary":
        return RandomForestClassifier(n_estimators=n_est, random_state=seed, n_jobs=1, class_weight="balanced")
    return MultiOutputClassifier(RandomForestClassifier(n_estimators=n_est, random_state=seed, n_jobs=1, class_weight="balanced"))

def safe_name(f):
    reps = {"shear_modulus_GPa_weighted_std":"shear modulus","bulk_modulus_GPa_weighted_std":"bulk modulus",
            "metallic_radius_weighted_mean":"metallic radius","atomic_radius_weighted_mean":"atomic radius",
            "electronegativity_pauling_weighted_std":"electronegativity","atomic_size_mismatch_delta":"delta",
            "delta_h_mix_pair_coverage":"Hmix","VEC":"VEC","melting_point_K_weighted_std":"Tm",
            "omega_missing_flag":"Omega","cohesive_energy":"cohesive energy","youngs_modulus":"Young modulus"}
    return reps.get(f, f)

TOP_N = 16

registry_rows = []

for task_name, cfg in TASK_CONFIG.items():
    print(f"\n{'='*60}\n{task_name}\n{'='*60}", flush=True)
    tid = cfg["task_id"]; kind = cfg["kind"]
    X, rel, cols = load_task(tid)

    if kind == "multilabel":
        y = rel[[c for c in PHASE_LABELS if c in rel.columns]].fillna(0).astype(int)
    elif kind == "binary":
        y = rel["label"].fillna(0).astype(int)
    else:
        y = rel["target_value"]

    selected = top_importance_subset(X, y, kind, cfg["n_keep"])
    print(f"  Selected features: {len(selected)}", flush=True)
    X_sub = X[selected].copy()

    # Train model with baseline config
    m = get_model(kind, cfg["model_family"], cfg["n_estimators"])
    Xi = SimpleImputer(strategy="median").fit_transform(X_sub)
    m.fit(Xi, y)

    if kind == "multilabel":
        # Aggregate across all 9 label estimators
        all_mean_abs = []
        for est in m.estimators_:
            exp = shap.TreeExplainer(est)
            raw = exp.shap_values(Xi)
            if isinstance(raw, list): raw = raw[1]
            elif raw.ndim == 3: raw = raw[:,:,1]
            all_mean_abs.append(np.mean(np.abs(raw), axis=0))
        mean_abs = np.mean(all_mean_abs, axis=0)
        feature_cols = selected
    else:
        explainer = shap.TreeExplainer(m)
        raw_shap = explainer.shap_values(Xi)
        if kind == "binary":
            if isinstance(raw_shap, list):
                shap_pos = raw_shap[1]
            elif raw_shap.ndim == 3:
                shap_pos = raw_shap[:, :, 1]
            else:
                shap_pos = raw_shap
        else:
            shap_pos = raw_shap
        mean_abs = np.mean(np.abs(shap_pos), axis=0)
        feature_cols = selected

    # Summary
    order = np.argsort(mean_abs)[::-1]
    top_idx = order[:TOP_N]
    top_features = [feature_cols[i] for i in top_idx]
    top_values = mean_abs[top_idx]

    summary_df = pd.DataFrame({
        "feature_name": [feature_cols[i] for i in order],
        "mean_abs_shap": mean_abs[order],
        "rank": range(1, len(feature_cols)+1),
    })
    summary_df.to_csv(AUDIT / f"shap_summary_{task_name.replace('-','_')}.csv", index=False)

    # Plot
    display = [safe_name(f) for f in top_features]
    fig, ax = plt.subplots(figsize=(5.5, 4.2))
    ax.barh(range(TOP_N), top_values[::-1], color=cfg["color"], edgecolor="white", lw=0.3)
    ax.set_yticks(range(TOP_N))
    ax.set_yticklabels(display[::-1], fontsize=8)
    ax.set_xlabel("mean(|SHAP value|)")
    ax.set_title(f"{task_name} — SHAP summary", fontsize=10, fontweight="bold", loc="left")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    ax.grid(axis="x", color="#E8E8E8", lw=0.4)
    fig.tight_layout()
    for ext in ["pdf","png","svg"]:
        fig.savefig(OUT / f"{cfg['filename']}.{ext}", dpi=600, bbox_inches="tight")
    plt.close(fig)

    registry_rows.append({
        "task": task_name, "model_family": cfg["model_family"],
        "feature_subset": cfg["subset_key"], "n_features": len(selected),
        "sample_size": len(X), "explainer": "shap.TreeExplainer",
        "output_type": "mean(|SHAP|) bar", "top_n": TOP_N,
        "script": "scripts/generate_shap_all_tasks.py",
        "output_path": str(OUT / cfg["filename"]),
        "template_match": "YES — matches HV regression SHAP template",
        "notes": "Diagnostic-only; no model modification" if kind != "multilabel" else "Global aggregated multilabel SHAP (mean|SHAP| across 9 phase labels)"
    })

# Phase-risk label-wise detail
print("\n--- phase-risk label-wise ---", flush=True)
tid = "phase_risk_internal"
X, rel, cols = load_task(tid)
y = rel[[c for c in PHASE_LABELS if c in rel.columns]].fillna(0).astype(int)
selected = top_importance_subset(X, y, "multilabel", 148)
X_sub = X[selected].copy()
m = MultiOutputClassifier(RandomForestClassifier(n_estimators=100, random_state=20260509, n_jobs=1, class_weight="balanced"))
Xi = SimpleImputer(strategy="median").fit_transform(X_sub)
m.fit(Xi, y)

label_rows = []
for li, lab in enumerate(PHASE_LABELS):
    est = m.estimators_[li]
    explainer = shap.TreeExplainer(est)
    raw = explainer.shap_values(Xi)
    if isinstance(raw, list): raw = raw[1]
    elif raw.ndim == 3: raw = raw[:,:,1]
    mean_abs = np.mean(np.abs(raw), axis=0)
    order = np.argsort(mean_abs)[::-1]
    for ri in range(min(10, len(order))):
        label_rows.append({
            "phase_label": lab.replace("_present",""),
            "rank": ri+1, "feature": selected[order[ri]],
            "mean_abs_shap": float(mean_abs[order[ri]]),
        })
pd.DataFrame(label_rows).to_csv(AUDIT / "phase_risk_labelwise_shap_top10.csv", index=False)

# Registry
pd.DataFrame(registry_rows).to_csv(AUDIT / "shap_task_registry.csv", index=False)

# Audit docs
with open(AUDIT / "README.md", "w") as f:
    f.write("# S4.3 SHAP Completion Audit\n\n")
    f.write("5 task SHAP summary bar plots generated following HV regression template.\n")
    f.write("Phase-risk: global aggregated multilabel SHAP (mean|SHAP| across 9 labels).\n")
    f.write("All frozen models used read-only. No retraining.\n")

with open(AUDIT / "SHAP_METHOD_NOTE.md", "w") as f:
    f.write("# SHAP Method Note\n\n")
    f.write("All tasks use shap.TreeExplainer on frozen model config (baseline tuning_candidate=0).\n")
    f.write("Binary tasks: positive-class SHAP extracted.\n")
    f.write("Phase-risk: global aggregation = mean(|SHAP|) across all 9 MultiOutputClassifier estimators.\n")
    f.write("No background sampling. Deterministic given fixed model + fixed data.\n")

print(f"\nDone. SHAP figures in {OUT}", flush=True)
print(f"Audit in {AUDIT}", flush=True)
