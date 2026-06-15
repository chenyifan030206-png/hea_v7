"""
Generate intrinsic SHAP composite panels for 5 tasks, following HV-high template.
Uses SHAP code pool modules. Run in isolated venv .venv_hea_umap_py310.
"""
import sys, os
sys.path.insert(0, r"C:\Users\user\Desktop\科研小论文\hea_v7")

from scripts.shap_code_pool.config import load_config, resolve_paths, get_task_id
from scripts.shap_code_pool.io_utils import ensure_dir
from scripts.shap_code_pool.model_utils import load_frozen_pipeline, get_estimator_from_pipeline, predict_model_score
from scripts.shap_code_pool.shap_compute import compute_tree_shap, get_positive_class_shap, sample_explanation_rows
from scripts.shap_code_pool.feature_labels import apply_feature_labels
from scripts.shap_code_pool.feature_filtering import filter_intrinsic, audit_feature_filtering
from scripts.shap_code_pool.plotting_style import apply_matplotlib_style
from scripts.shap_code_pool.plot_composite import plot_advanced_shap_composite
import pandas as pd, numpy as np, json, yaml, copy
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig6_shap_intrinsic_panels"
AUDIT = ROOT / "manuscript/workflow_audits/s4_3_intrinsic_shap_template_repair_20260608"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

apply_matplotlib_style()

TASKS = [
    {
        "task_name": "HV-high", "task_id": "performance_hv_high_cls", "kind": "binary",
        "model_path": "models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
        "X_data_path": "data/features/performance_hv_high_cls/X_all_active.parquet",
        "dep_features": ["r_at mean", "r_met mean", "FCC prox.", "VEC"],
        "output_stem": "fig6a_hv_high_intrinsic_shap_panel",
    },
    {
        "task_name": "YS-high", "task_id": "performance_ys_high_cls", "kind": "binary",
        "model_path": "models/feature_optimized_mainline_v2_refreeze_completion/performance_ys_high_cls__v2_refreeze_candidate.joblib",
        "X_data_path": "data/features/performance_ys_high_cls/X_all_active.parquet",
        "dep_features": ["r_at mean", "r_met mean", "VEC", "G std"],
        "output_stem": "fig6b_ys_high_intrinsic_shap_panel",
    },
    {
        "task_name": "UTS-high", "task_id": "performance_uts_high_cls", "kind": "binary",
        "model_path": "models/feature_optimized_mainline_v2_refreeze_completion/performance_uts_high_cls__v2_refreeze_candidate.joblib",
        "X_data_path": "data/features/performance_uts_high_cls/X_all_active.parquet",
        "dep_features": ["r_at mean", "r_met mean", "VEC", "delta"],
        "output_stem": "fig6c_uts_high_intrinsic_shap_panel",
    },
    {
        "task_name": "EL-good", "task_id": "performance_elong_good_cls", "kind": "binary",
        "model_path": "models/feature_optimized_mainline_v2_refreeze_completion/performance_elong_good_cls__v2_refreeze_candidate.joblib",
        "X_data_path": "data/features/performance_elong_good_cls/X_all_active.parquet",
        "dep_features": ["r_at mean", "VEC", "delta", "FCC prox."],
        "output_stem": "fig6d_el_good_intrinsic_shap_panel",
    },
    {
        "task_name": "phase-risk", "task_id": "phase_risk_internal", "kind": "multilabel",
        "model_path": "models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib",
        "X_data_path": "data/features/phase_risk_internal/X_all_active.parquet",
        "dep_features": ["r_at mean", "VEC", "delta", "FCC prox."],
        "output_stem": "fig6e_phase_risk_intrinsic_shap_panel",
        "is_multilabel": True,
    },
]

def preprocess(pipe, X):
    if hasattr(pipe, "named_steps") and "impute" in pipe.named_steps:
        return pipe.named_steps["impute"].transform(X)
    return X.values

for task_cfg in TASKS:
    print(f"\n{'='*60}\n{task_cfg['task_name']}\n{'='*60}", flush=True)
    tname = task_cfg["task_name"]; kind = task_cfg["kind"]

    # Load frozen model
    model_path = ROOT / task_cfg["model_path"]
    pipe, bundle = load_frozen_pipeline(str(model_path))
    features_all = bundle.get("features", [])
    print(f"  Features in bundle: {len(features_all)}", flush=True)

    # Load data
    X_full = pd.read_parquet(ROOT / task_cfg["X_data_path"])
    if features_all:
        X_full = X_full[[f for f in features_all if f in X_full.columns]]
    print(f"  X shape: {X_full.shape}", flush=True)

    # Sample for explanation
    X_exp = sample_explanation_rows(X_full, n=1500, random_state=42)

    if kind == "multilabel":
        # Phase-risk: aggregate SHAP across all label estimators
        model = pipe.named_steps.get("model")
        Xp = preprocess(pipe, X_exp)
        all_sv = []
        for est in model.estimators_:
            raw = compute_tree_shap(est, Xp, task_type="classification")
            sv_i = get_positive_class_shap(raw)
            all_sv.append(sv_i)
        sv = np.mean(all_sv, axis=0)
        proba = None  # no single probability for multilabel
        print(f"  Multilabel SHAP: mean across {len(all_sv)} estimators", flush=True)
    else:
        model = get_estimator_from_pipeline(pipe)
        Xp = preprocess(pipe, X_exp)
        raw_shap = compute_tree_shap(model, Xp, task_type="classification")
        sv = get_positive_class_shap(raw_shap)
        proba = predict_model_score(model, Xp)
        print(f"  SHAP shape: {sv.shape}", flush=True)

    # Feature filtering (intrinsic only)
    feature_names = list(X_exp.columns)
    audit_feature_filtering(feature_names)
    sv_int, X_int, fn_int, groups_int, n_excl = filter_intrinsic(sv, X_exp, feature_names)
    print(f"  Intrinsic features: {len(fn_int)} (excluded: {n_excl})", flush=True)

    # Feature labels
    labels = apply_feature_labels(fn_int)

    # Data dict
    data = {"sv": sv_int, "X": X_int, "fn": fn_int, "proba": proba}

    # Find dependence feature indices
    # Build reverse mapping: display_label -> intrinsic index
    dep_indices = []
    for dep_lbl in task_cfg["dep_features"]:
        found = False
        for fi, lbl in enumerate(labels):
            if lbl == dep_lbl:
                dep_indices.append(fi); found = True; break
        if not found:
            # Try case-insensitive partial match
            for fi, lbl in enumerate(labels):
                if dep_lbl.lower() in lbl.lower():
                    dep_indices.append(fi); found = True
                    print(f"  Dep feature '{dep_lbl}' matched via substring: '{lbl}'", flush=True)
                    break
        if not found:
            # Fall back to top feature
            order = np.argsort(np.abs(sv_int).mean(axis=0))[::-1]
            fallback = order[0]
            print(f"  WARNING: '{dep_lbl}' not found in intrinsic features. Using top feature '{labels[fallback]}'")
            dep_indices.append(fallback)

    print(f"  Dependence features: {[labels[i] for i in dep_indices]}", flush=True)

    # Build config for plotting
    cfg = {
        "task_name": tname, "top_n_features": 10,
        "dpi": 1200, "formats": ["pdf","svg","png"],
        "output_dir": str(OUT),
    }

    # Generate composite figure
    output_stem = str(OUT / task_cfg["output_stem"])
    plot_advanced_shap_composite(data, dep_indices, labels, output_stem, cfg,
                                  n_dep_cols=2, fig_width=10.8, fig_height=6.6,
                                  main_title_right="SHAP dependence")
    print(f"  Saved: {output_stem}.*", flush=True)

    # Save top features
    order = np.argsort(np.abs(sv_int).mean(axis=0))[::-1]
    top_rows = []
    for ri in range(min(16, len(order))):
        idx = order[ri]
        top_rows.append({
            "rank": ri+1, "feature": fn_int[idx], "display_label": labels[idx],
            "mean_abs_shap": float(np.abs(sv_int[:, idx]).mean()),
            "feature_group": groups_int[idx],
        })
    pd.DataFrame(top_rows).to_csv(AUDIT / f"top_shap_features_{tname.replace('-','_')}.csv", index=False)

# Phase-risk label-wise detail (multilabel)
print("\n--- phase-risk label-wise detail ---", flush=True)
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.impute import SimpleImputer

PHASE_LABELS = ["FCC_present","BCC_present","SS_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]
pr_pipe, pr_bundle = load_frozen_pipeline(str(ROOT / "models/feature_optimized_mainline_v2_refreeze_completion/phase_risk_internal__v2_refreeze_candidate.joblib"))
pr_model = pr_pipe.named_steps["model"]
X_pr = pd.read_parquet(ROOT / "data/features/phase_risk_internal/X_all_active.parquet")
pr_features = pr_bundle.get("features", [])
if pr_features: X_pr = X_pr[[f for f in pr_features if f in X_pr.columns]]
X_pr_exp = sample_explanation_rows(X_pr, n=1500, random_state=42)
Xp_pr = preprocess(pr_pipe, X_pr_exp)
pr_fn = list(X_pr_exp.columns)

label_rows = []
for li, lab in enumerate(PHASE_LABELS):
    est = pr_model.estimators_[li]
    raw = compute_tree_shap(est, Xp_pr, task_type="classification")
    sv_i = get_positive_class_shap(raw)
    mean_abs = np.mean(np.abs(sv_i), axis=0)
    order = np.argsort(mean_abs)[::-1]
    for ri in range(min(10, len(order))):
        label_rows.append({
            "phase_label": lab.replace("_present",""),
            "rank": ri+1, "feature": pr_fn[order[ri]],
            "mean_abs_shap": float(mean_abs[order[ri]]),
        })
pd.DataFrame(label_rows).to_csv(AUDIT / "phase_risk_labelwise_shap_top10.csv", index=False)

# Audit docs
with open(AUDIT / "README.md", "w") as f:
    f.write("# S4.3 Intrinsic SHAP Template Repair\n\n")
    f.write("5 intrinsic SHAP composite panels generated following HV-high template.\n")
    f.write("Left: intrinsic SHAP beeswarm + mean|SHAP| bar.\n")
    f.write("Right: 2×2 dependence plots.\n")
    f.write("Phase-risk: global aggregation (mean SHAP across 9 label estimators).\n")
    f.write("Wrong ordinary SHAP plots moved to deprecated_wrong_template/.\n")
    f.write("No frozen models modified.\n")

with open(AUDIT / "TEMPLATE_SOURCE_TRACE.md", "w") as f:
    f.write("# Template Source Trace\n\n")
    f.write("Template: `scripts/shap_code_pool/examples/run_hv_high_example.py`\n")
    f.write("Config: `scripts/shap_code_pool/examples/hea_v7_hv_high_config.yaml`\n")
    f.write("Composite: `scripts/shap_code_pool/plot_composite.py` → plot_advanced_shap_composite()\n")
    f.write("Beeswarm: `scripts/shap_code_pool/plot_beeswarm_importance.py`\n")
    f.write("Dependence: `scripts/shap_code_pool/plot_dependence.py`\n")
    f.write("Feature filter: `scripts/shap_code_pool/feature_filtering.py` → filter_intrinsic()\n")

with open(AUDIT / "deprecated_wrong_template_report.md", "w") as f:
    f.write("# Deprecated Wrong Template Report\n\n")
    f.write("Previous ordinary SHAP bar plots moved to:\n")
    f.write("`manuscript/latex/figures/fig6_shap_single_panels/deprecated_wrong_template/`\n")
    f.write("These are ordinary mean(|SHAP|) summary bars — NOT intrinsic composite panels.\n")
    f.write("Not suitable for manuscript Fig.6.\n")

print(f"\nDone. {OUT}", flush=True)
