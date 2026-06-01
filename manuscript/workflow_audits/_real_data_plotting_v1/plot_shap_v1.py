"""
HEA_v7 SHAP Analysis — publication-quality drafts.
Read-only: loads frozen pipelines, computes SHAP on feature data. No fit. No HPO.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import joblib, os, warnings, shap

warnings.filterwarnings("ignore")
shap.initjs()

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
PLOT_DIR = os.path.join(ROOT, "manuscript", "figures", "real_data_plots_v1")
os.makedirs(PLOT_DIR, exist_ok=True)

PAL = {
    "navy": "#1A2E3F", "blue": "#3B6FA0", "teal": "#2C8C8C",
    "purple": "#8C6BB1", "orange": "#D9872B", "gold": "#E69F00",
    "gray": "#6C757D", "lgray": "#D1D5DB", "bg": "#F4F6F8",
    "red": "#C94848", "white": "#FFFFFF", "dark": "#111827",
}
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["DejaVu Sans", "Arial"],
    "font.size": 7, "axes.titlesize": 8, "axes.labelsize": 7,
    "xtick.labelsize": 5.5, "ytick.labelsize": 5.5, "legend.fontsize": 5.5,
    "axes.linewidth": 0.5, "xtick.major.width": 0.4, "ytick.major.width": 0.4,
    "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 300, "savefig.bbox": "tight",
})

MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR = os.path.join(ROOT, "data/features")

TASKS = [
    ("performance_hv_high_cls", "HV-high", PAL["blue"]),
    ("performance_ys_high_cls", "YS-high", PAL["teal"]),
    ("performance_uts_high_cls", "UTS-high", PAL["teal"]),
    ("performance_elong_good_cls", "EL-good", PAL["purple"]),
]
TASK_ORDER = [t[0] for t in TASKS]

def save_fig(fig, name):
    for fmt, dpi_val in [("pdf", 300), ("png", 900)]:
        path = os.path.join(PLOT_DIR, f"shap_{name}_v1.{fmt}")
        fig.savefig(path, dpi=dpi_val, bbox_inches="tight", facecolor="white", edgecolor="none")
    plt.close(fig)
    print(f"  Saved: shap_{name}_v1")

def clean_feature_name(name):
    """Make feature names manuscript-friendly."""
    name = str(name)
    name = name.replace("model__", "").replace("impute__", "")
    name = name.replace("at_", "").replace("_weighted_mean", "")
    name = name.replace("_GPa", "").replace("_R_units", "")
    name = name.replace("ideal_configurational_entropy", "S_conf")
    name = name.replace("mixing_enthalpy", "ΔH_mix")
    name = name.replace("atomic_size_mismatch_delta", "δ")
    name = name.replace("valence_electrons", "VEC")
    name = name.replace("shear_modulus", "G")
    name = name.replace("metallic_radius", "r_met")
    name = name.replace("atomic_radius", "r_at")
    name = name.replace("__", "_")
    if len(name) > 35:
        name = name[:33] + ".."
    return name

print("=== HEA_v7 SHAP Analysis ===\n")

# Load data and compute SHAP for classification tasks
all_shap = {}
for task_id, task_label, color in TASKS:
    print(f"\n--- {task_label} ---")
    # Load model
    model_path = os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib")
    if not os.path.exists(model_path):
        print(f"  SKIP: model not found at {model_path}")
        continue
    bundle = joblib.load(model_path)
    pipe = bundle.get("pipeline")
    features = bundle.get("features", [])
    if pipe is None:
        print(f"  SKIP: no pipeline in bundle")
        continue

    # Load feature data
    X_path = os.path.join(FEAT_DIR, task_id, "X_all_active.parquet")
    if not os.path.exists(X_path):
        print(f"  SKIP: X not found")
        continue
    X = pd.read_parquet(X_path)
    if features and len(features) > 0:
        avail = [f for f in features if f in X.columns]
        X = X[avail]

    # Sample for SHAP computation
    n_sample = min(2000, len(X))
    X_sample = X.sample(n=n_sample, random_state=20260511)

    # Extract model step
    model_step = None
    if hasattr(pipe, "named_steps"):
        steps = list(pipe.named_steps.keys())
        if "model" in pipe.named_steps:
            model_step = pipe.named_steps["model"]
        else:
            model_step = pipe.named_steps[steps[-1]]
    else:
        model_step = pipe

    # Get preprocessor
    X_proc = X_sample.values
    if hasattr(pipe, "named_steps") and "impute" in pipe.named_steps:
        imp = pipe.named_steps["impute"]
        X_proc = imp.transform(X_sample)

    # Compute SHAP
    try:
        if hasattr(model_step, "predict_proba"):
            explainer = shap.TreeExplainer(model_step)
            raw_shap = explainer.shap_values(X_proc)
            # Newer SHAP: (n_samples, n_features, n_classes)
            # Older SHAP: list of two (n_samples, n_features) arrays
            if isinstance(raw_shap, list):
                shap_vals = raw_shap[1]  # positive class
            elif raw_shap.ndim == 3:
                shap_vals = raw_shap[:, :, 1]  # positive class
            else:
                shap_vals = raw_shap
        else:
            explainer = shap.TreeExplainer(model_step)
            shap_vals = explainer.shap_values(X_proc)
            if isinstance(shap_vals, list):
                shap_vals = shap_vals[1] if len(shap_vals) > 1 else shap_vals[0]
    except Exception as e:
        print(f"  SHAP computation failed: {e}")
        continue

    feat_names = [clean_feature_name(f) for f in X_sample.columns]
    all_shap[task_label] = {
        "values": shap_vals, "features": X_sample, "feat_names": feat_names,
        "task_label": task_label, "color": color
    }
    print(f"  SHAP computed: {shap_vals.shape}")

    # --- Per-task mean |SHAP| bar chart (top 12) ---
    mean_abs = np.abs(shap_vals).mean(axis=0)
    top_idx = np.argsort(mean_abs)[-12:][::-1]
    top_idx_list = list(top_idx)
    top_names = [feat_names[i] for i in top_idx_list]
    top_vals = mean_abs[top_idx]

    fig, ax = plt.subplots(figsize=(4.2, 2.8))
    y = np.arange(12)
    ax.barh(y, top_vals, height=0.55, color=color, alpha=0.85, edgecolor="white", linewidth=0.3)
    ax.set_yticks(y)
    ax.set_yticklabels(top_names, fontsize=5.5)
    ax.set_xlabel("Mean |SHAP|", fontsize=6.5, color=PAL["gray"])
    ax.invert_yaxis()
    ax.spines[["top","right"]].set_visible(False)
    ax.set_title(f"{task_label} — Top 12 features by mean |SHAP|", fontsize=8, fontweight="bold", color=PAL["navy"], pad=5)
    save_fig(fig, f"{task_label}_mean_abs")

print("\n--- Comparative SHAP overview ---")
if len(all_shap) >= 2:
    # Build cross-task top-feature comparison
    # Use top 10 features from each task
    top_k = 10
    all_top = {}
    for lbl, d in all_shap.items():
        mean_abs = np.abs(d["values"]).mean(axis=0)
        top_idx = np.argsort(mean_abs)[-top_k:][::-1]
        top_idx_list = list(top_idx)
        for rank, idx in enumerate(top_idx_list):
            fname = d["feat_names"][idx]
            if fname not in all_top:
                all_top[fname] = {}
            all_top[fname][lbl] = mean_abs[idx]

    # Build matrix: rows = features that appear in >=2 tasks, cols = tasks
    shared = {f: v for f, v in all_top.items() if len(v) >= 2}
    if len(shared) >= 6:
        task_labels_list = list(all_shap.keys())
        mat_data = np.zeros((len(shared), len(task_labels_list)))
        feat_list = list(shared.keys())
        for i, f in enumerate(feat_list):
            for j, tl in enumerate(task_labels_list):
                mat_data[i, j] = shared[f].get(tl, 0)

        # Normalize per row for visualization
        row_max = mat_data.max(axis=1, keepdims=True)
        row_max[row_max == 0] = 1
        mat_norm = mat_data / row_max

        fig, ax = plt.subplots(figsize=(4.5, 0.4 * len(feat_list) + 1.0))
        im = ax.imshow(mat_norm, cmap="YlOrBr", aspect="auto")
        ax.set_xticks(range(len(task_labels_list)))
        ax.set_xticklabels(task_labels_list, fontsize=6.5, fontweight="bold")
        ax.set_yticks(range(len(feat_list)))
        ax.set_yticklabels(feat_list, fontsize=5.5)
        # Add raw values
        for i in range(len(feat_list)):
            for j in range(len(task_labels_list)):
                v = mat_data[i, j]
                if v > 0:
                    ax.text(j, i, f"{v:.3f}", ha="center", va="center", fontsize=4,
                            fontweight="bold", color="white" if mat_norm[i,j] > 0.5 else PAL["dark"])
        for i in range(len(feat_list)+1): ax.axhline(i-0.5, color="white", linewidth=0.5)
        for j in range(len(task_labels_list)+1): ax.axvline(j-0.5, color="white", linewidth=0.5)
        cbar = plt.colorbar(im, ax=ax, shrink=0.85, pad=0.03)
        cbar.set_label("Normalized mean |SHAP|", fontsize=6)
        cbar.ax.tick_params(labelsize=5)
        ax.set_title("Comparative SHAP feature importance", fontsize=8, fontweight="bold", color=PAL["navy"], pad=5)
        save_fig(fig, "comparative_overview")

print("\n=== SHAP analysis complete ===")
