"""
SHAP Visual Design v3 — Beeswarm atlas, combo, dependence panels.
Intrinsic-only features. Manuscript-facing labels. Frozen models read-only.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import pandas as pd
import joblib, os, warnings, csv
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT_DIR = os.path.join(ROOT, "manuscript/workflow_audits/_shap_interpretation_protocol_v1")
FIG_DIR = os.path.join(ROOT, "manuscript/figures/shap_visual_design_v3")
OUT_DIR = os.path.join(ROOT, "manuscript/workflow_audits/_shap_visual_design_v3")
MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR = os.path.join(ROOT, "data/features")
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================
# PALETTE & STYLE
# ============================================================
PAL = {"navy":"#1A2E3F","blue":"#3B6FA0","teal":"#2C8C8C","purple":"#8C6BB1",
       "orange":"#D9872B","gold":"#C8963E","gray":"#6C757D","lgray":"#D1D5DB",
       "bg":"#F4F6F8","white":"#FFFFFF","dark":"#111827"}

# Custom low-saturation scientific colormap for SHAP beeswarm
shap_cmap = LinearSegmentedColormap.from_list("shap_sci", [
    "#3B6FA0",  # low feature value: muted blue
    "#C5D0DC",  # middle: light grey-blue
    "#E8DFD5",  # middle-high: warm ivory
    "#C8963E",  # high feature value: muted gold
], N=256)

plt.rcParams.update({
    "font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "font.size":7,"axes.titlesize":8,"axes.labelsize":7,
    "xtick.labelsize":5.5,"ytick.labelsize":5.5,"legend.fontsize":5.5,
    "axes.linewidth":0.5,"xtick.major.width":0.4,"ytick.major.width":0.4,
    "figure.facecolor":"white","axes.facecolor":"white",
    "savefig.dpi":300,"savefig.bbox":"tight",
})

TASKS = [
    ("performance_hv_high_cls","HV-high",PAL["blue"]),
    ("performance_ys_high_cls","YS-high",PAL["teal"]),
    ("performance_uts_high_cls","UTS-high",PAL["teal"]),
    ("performance_elong_good_cls","EL-good",PAL["purple"]),
]

def feature_group(name):
    low = str(name).lower()
    if low.startswith("at_") or low.startswith("at_frac_"): return "composition"
    if any(k in low for k in ["entropy","omega","enthalpy","thermo"]): return "active_thermo"
    if any(k in low for k in ["l12","b2","laves","sigma","feconicralti","al_over_ti","ni_over"]): return "mechanism_proxy"
    if any(k in low for k in ["processing","process","temperature","cast","anneal","route","test_","missing_flag"]): return "context"
    return "physical_descriptor"

INTRINSIC_GROUPS = {"composition","physical_descriptor","active_thermo","mechanism_proxy"}

# ============================================================
# IMPROVED FEATURE LABEL MAP V3
# ============================================================
def make_label_v3(features):
    rows = []
    for f in features:
        g = feature_group(f)
        raw = str(f)
        # Build improved label
        stat = ""
        if "_weighted_mean" in raw: stat = ", mean"
        elif "_weighted_std" in raw: stat = ", std"
        elif "_range" in raw: stat = ", range"
        elif "_max" in raw and "_mismatch" not in raw: stat = ", max"
        elif "_min" in raw: stat = ", min"

        if raw.startswith("at_") and g == "composition":
            el = raw.replace("at_","")
            label = f"{el} content{stat}" if stat else f"{el} (at.%)"
            short = el
        elif raw == "VEC":
            label = "Valence electron conc."; short = "VEC"
        elif raw == "atomic_size_mismatch_delta":
            label = "Atomic-size mismatch"; short = "delta"
        elif raw == "ideal_configurational_entropy_R_units":
            label = "Config. entropy"; short = "S_conf"
        elif "mixing_enthalpy" in raw:
            label = f"Mixing enthalpy{stat}"; short = "dH_mix"
        elif "omega" in raw.lower() and "entropy" not in raw.lower():
            label = f"Omega param.{stat}"; short = "Omega"
        elif raw == "FCC_stabilizer_sum":
            label = "FCC-stabilizer proxy"; short = "FCC proxy"
        elif raw == "BCC_B2_stabilizer_sum":
            label = "BCC/B2-stabilizer proxy"; short = "BCC/B2 proxy"
        elif raw == "Al_plus_Ti":
            label = "Al+Ti content"; short = "Al+Ti"
        elif raw == "Al_over_Ti" or raw == "Al_over_Ti_safe":
            label = "Al/Ti ratio"; short = "Al/Ti"
        elif raw == "Ni_over_AlTi" or raw == "Ni_over_AlTi_safe":
            label = "Ni/(Al+Ti) ratio"; short = "Ni/(Al+Ti)"
        elif raw in ("FeCoNi_sum","FeCoNiCr_sum"):
            label = "Fe+Co+Ni+Cr content"; short = "Base sum"
        elif "shear_modulus" in raw:
            label = f"Shear-modulus mismatch" if "std" in raw else f"Shear modulus{stat}"; short = "G mismatch" if "std" in raw else "G"
        elif "bulk_modulus" in raw:
            label = f"Bulk-modulus mismatch" if "std" in raw else f"Bulk modulus{stat}"; short = "K mismatch" if "std" in raw else "K"
        elif "valence_electrons" in raw:
            label = f"Valence electrons{stat}"; short = f"VEC{stat}"
        elif "metallic_radius" in raw:
            label = f"Metallic radius{stat}"; short = f"r_met{stat}"
        elif "atomic_radius" in raw:
            label = f"Atomic radius{stat}"; short = f"r_at{stat}"
        elif "electronegativity" in raw:
            label = f"Electronegativity{stat}"; short = f"chi{stat}"
        elif "melting_point" in raw:
            label = f"Melting point{stat}"; short = f"T_melt{stat}"
        elif "refractory" in raw:
            label = f"Refractory fraction"; short = "Refractory"
        elif "light_element" in raw:
            label = "Light element fract."; short = "Light el."
        elif "density" in raw:
            label = f"Density{stat}"; short = f"rho{stat}"
        elif "specific_heat" in raw or "heat_capacity" in raw:
            label = f"Heat capacity{stat}"; short = f"Cp{stat}"
        elif "elastic" in raw and "anisotropy" in raw:
            label = "Elastic anisotropy"; short = "Anisotropy"
        elif g == "composition":
            label = f"{raw}{stat}"; short = raw[:18]
        elif g == "active_thermo":
            label = f"{raw}{stat}" if stat else raw; short = raw[:20]
        elif g == "mechanism_proxy":
            label = raw; short = raw[:22]
        elif g == "physical_descriptor":
            label = f"{raw}{stat}" if stat else raw; short = raw[:22]
        else:
            label = raw; short = raw[:20]

        label = label[:55]; short = short[:22]
        rows.append({
            "raw_feature_name":raw,"feature_group":g,
            "manuscript_label_v3":label,"short_label_v3":short,
            "is_intrinsic":g in INTRINSIC_GROUPS
        })
    return pd.DataFrame(rows)

# ============================================================
# LOAD MODELS, COMPUTE SHAP
# ============================================================
import shap
shap_data = {}
all_features_for_label = set()

for task_id, task_label, task_color in TASKS:
    print(f"\n--- {task_label} ---")
    model_path = os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib")
    bundle = joblib.load(model_path)
    pipe = bundle["pipeline"]
    features_all = bundle.get("features",[])
    X_full = pd.read_parquet(os.path.join(FEAT_DIR, task_id, "X_all_active.parquet"))
    if features_all:
        X_full = X_full[[f for f in features_all if f in X_full.columns]]
    all_features_for_label.update(X_full.columns)

    # Preprocess
    def preprocess(X):
        if hasattr(pipe,"named_steps") and "impute" in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values
    model_step = None
    if hasattr(pipe,"named_steps"):
        steps = list(pipe.named_steps.keys())
        model_step = pipe.named_steps.get("model", pipe.named_steps[steps[-1]])
    else:
        model_step = pipe

    explainer = shap.TreeExplainer(model_step)
    X_exp = X_full.sample(n=min(1500,len(X_full)), random_state=42).copy()
    Xp = preprocess(X_exp)
    raw = explainer.shap_values(Xp)
    if isinstance(raw,list):
        sv = raw[1] if len(raw)>1 else raw[0]
    elif raw.ndim==3:
        sv = raw[:,:,1]
    else:
        sv = raw

    feat_list = list(X_exp.columns)
    groups = [feature_group(f) for f in feat_list]
    intrinsic_mask = np.array([g in INTRINSIC_GROUPS for g in groups])

    # Filter to intrinsic only
    sv_intrinsic = sv[:, intrinsic_mask]
    feat_intrinsic = [feat_list[i] for i in range(len(feat_list)) if intrinsic_mask[i]]
    X_intrinsic = X_exp.iloc[:, intrinsic_mask]

    shap_data[task_label] = {
        "shap_values": sv_intrinsic,
        "features": X_intrinsic,
        "feature_names": feat_intrinsic,
        "task_label": task_label,
        "task_color": task_color,
    }
    print(f"  Intrinsic features: {len(feat_intrinsic)} (from {len(feat_list)} total)")

# ============================================================
# BUILD LABEL MAP V3
# ============================================================
label_df_v3 = make_label_v3(all_features_for_label)
label_df_v3.to_csv(os.path.join(OUT_DIR, "MANUSCRIPT_FEATURE_LABEL_MAP_V3.csv"), index=False)
# Build lookup dicts
label_v3_map = dict(zip(label_df_v3["raw_feature_name"], label_df_v3["manuscript_label_v3"]))
short_v3_map = dict(zip(label_df_v3["raw_feature_name"], label_df_v3["short_label_v3"]))
group_v3_map = dict(zip(label_df_v3["raw_feature_name"], label_df_v3["feature_group"]))
print(f"\nLabel map v3: {len(label_df_v3)} features")

# ============================================================
# FIGURE A: 2×2 Beeswarm Atlas
# ============================================================
def make_figA_beeswarm_atlas():
    fig, axes = plt.subplots(2, 2, figsize=(9.0, 6.5))
    axes = axes.flatten()

    for idx, (task_label, task_color) in enumerate([(t[1],t[2]) for t in TASKS]):
        d = shap_data[task_label]
        # Build Explanation
        feat_names_v3 = [short_v3_map.get(f, str(f)[:18]) for f in d["feature_names"]]
        exp = shap.Explanation(
            values=d["shap_values"],
            base_values=np.full(d["shap_values"].shape[0], explainer.expected_value[1] if isinstance(explainer.expected_value,(list,np.ndarray)) and len(np.atleast_1d(explainer.expected_value))>1 else explainer.expected_value),
            data=d["features"].values,
            feature_names=feat_names_v3,
        )

        ax = axes[idx]
        # Custom beeswarm: manual approach for full style control
        n_features = min(8, len(feat_names_v3))
        # Compute mean |SHAP| to select top features
        mean_abs = np.abs(d["shap_values"]).mean(axis=0)
        top_idx = np.argsort(mean_abs)[-n_features:][::-1]
        top_idx_list = list(top_idx)

        for fi, feat_i in enumerate(top_idx_list):
            fname = feat_names_v3[feat_i]
            shap_vals = d["shap_values"][:, feat_i]
            feat_vals = d["features"].iloc[:, feat_i].values
            # Normalize feature values for coloring
            vmin, vmax = np.percentile(feat_vals, [2, 98])
            if vmax <= vmin: vmax = vmin + 1e-6
            colors = shap_cmap(np.clip((feat_vals - vmin) / (vmax - vmin), 0, 1))

            # Jitter horizontal positions (beeswarm-like)
            y_base = n_features - 1 - fi
            y_jitter = np.random.default_rng(fi*42+idx).uniform(-0.32, 0.32, len(shap_vals))
            y_positions = y_base + y_jitter

            ax.scatter(shap_vals, y_positions, c=colors, s=3, alpha=0.55, linewidth=0, rasterized=False)

            # Feature name on left
            ax.text(ax.get_xlim()[0] - 0.001, y_base, fname, ha="right", va="center", fontsize=5.5, color=PAL["navy"])

        ax.axvline(0, color=PAL["lgray"], linewidth=0.5, alpha=0.6)
        ax.set_yticks([])
        ax.set_xlabel("SHAP value", fontsize=6.5, color=PAL["gray"])
        ax.set_title(task_label, fontsize=7.5, fontweight="bold", color=PAL["navy"], loc="left", pad=4)
        ax.spines[["top","right","left"]].set_visible(False)
        ax.tick_params(left=False, labelsize=5.5)

    # Add colorbar
    sm = plt.cm.ScalarMappable(cmap=shap_cmap, norm=plt.Normalize(0,1))
    sm.set_array([])
    cbar_ax = fig.add_axes([0.92, 0.12, 0.012, 0.25])
    cbar = fig.colorbar(sm, cax=cbar_ax)
    cbar.set_label("Feature value", fontsize=6, color=PAL["gray"])
    cbar.ax.tick_params(labelsize=5)
    cbar.outline.set_linewidth(0.3)

    fig.suptitle("Intrinsic descriptor sensitivity of frozen surrogate models", fontsize=9, fontweight="bold", color=PAL["navy"], y=0.98)

    for fmt, dpi_val in [("svg",300),("pdf",300),("png",900)]:
        suf = "_900dpi" if fmt=="png" else ""
        fig.savefig(os.path.join(FIG_DIR, f"shap_beeswarm_atlas_intrinsic_v3{suf}.{fmt}"), dpi=dpi_val, bbox_inches="tight")
    plt.close(fig)
    print("  Figure A: beeswarm atlas — done")
make_figA_beeswarm_atlas()

# ============================================================
# FIGURE B: HV-high beeswarm + side importance (combo)
# ============================================================
def make_figB_combo():
    d = shap_data["HV-high"]
    feat_names_v3 = [short_v3_map.get(f, str(f)[:18]) for f in d["feature_names"]]
    mean_abs = np.abs(d["shap_values"]).mean(axis=0)
    n_top = 10
    top_idx = np.argsort(mean_abs)[-n_top:][::-1]
    top_idx_list = list(top_idx)

    fig = plt.figure(figsize=(6.5, 3.0))
    # Left: beeswarm
    ax_left = fig.add_axes([0.06, 0.12, 0.58, 0.80])
    for fi, feat_i in enumerate(top_idx_list):
        fname = feat_names_v3[feat_i]
        shap_vals = d["shap_values"][:, feat_i]
        feat_vals = d["features"].iloc[:, feat_i].values
        vmin, vmax = np.percentile(feat_vals, [2, 98])
        if vmax <= vmin: vmax = vmin + 1e-6
        colors = shap_cmap(np.clip((feat_vals - vmin)/(vmax - vmin), 0, 1))
        y_base = n_top - 1 - fi
        y_jitter = np.random.default_rng(fi*42).uniform(-0.30, 0.30, len(shap_vals))
        ax_left.scatter(shap_vals, y_base + y_jitter, c=colors, s=4, alpha=0.55, linewidth=0)
        ax_left.text(ax_left.get_xlim()[0]-0.001, y_base, fname, ha="right", va="center", fontsize=5.8, color=PAL["navy"])
    ax_left.axvline(0, color=PAL["lgray"], linewidth=0.5, alpha=0.6)
    ax_left.set_yticks([])
    ax_left.set_xlabel("SHAP value", fontsize=7, color=PAL["gray"])
    ax_left.set_title("HV-high beeswarm", fontsize=8, fontweight="bold", color=PAL["navy"], loc="left")
    ax_left.spines[["top","right","left"]].set_visible(False)
    ax_left.tick_params(left=False)

    # Right: importance bar
    ax_right = fig.add_axes([0.66, 0.12, 0.28, 0.80])
    imp_vals = mean_abs[top_idx][::-1]
    imp_names = [feat_names_v3[i] for i in top_idx_list][::-1]
    y = np.arange(n_top)
    ax_right.barh(y, imp_vals, height=0.5, color=PAL["blue"], alpha=0.8, edgecolor="white", linewidth=0.3)
    for i, v in enumerate(imp_vals):
        ax_right.text(v+0.0003, i, f"{v:.4f}", va="center", fontsize=5.5, color=PAL["gray"])
    ax_right.set_yticks(y)
    ax_right.set_yticklabels(imp_names, fontsize=5.8)
    ax_right.set_xlabel("Mean |SHAP|", fontsize=7, color=PAL["gray"])
    ax_right.set_title("Importance", fontsize=8, fontweight="bold", color=PAL["navy"], loc="left")
    ax_right.spines[["top","right"]].set_visible(False)
    ax_right.invert_yaxis()

    # Colorbar
    sm = plt.cm.ScalarMappable(cmap=shap_cmap, norm=plt.Normalize(0,1))
    sm.set_array([])
    cbar_ax = fig.add_axes([0.93, 0.12, 0.015, 0.22])
    cbar = fig.colorbar(sm, cax=cbar_ax)
    cbar.set_label("Feature\nvalue", fontsize=5.5, color=PAL["gray"])
    cbar.ax.tick_params(labelsize=4.5)
    cbar.outline.set_linewidth(0.3)

    fig.suptitle("HV-high intrinsic descriptor SHAP", fontsize=9, fontweight="bold", color=PAL["navy"], y=0.97)
    for fmt, dpi_val in [("svg",300),("pdf",300),("png",900)]:
        suf = "_900dpi" if fmt=="png" else ""
        fig.savefig(os.path.join(FIG_DIR, f"shap_HV_high_beeswarm_plus_importance_v3{suf}.{fmt}"), dpi=dpi_val, bbox_inches="tight")
    plt.close(fig)
    print("  Figure B: HV-high combo — done")
make_figB_combo()

# ============================================================
# FIGURE C: Intrinsic dependence mini-panels
# ============================================================
def make_figC_dependence():
    # Select 3 descriptors with clear materials meaning that appear in HV-high top intrinsic
    d = shap_data["HV-high"]
    feat_names_raw = d["feature_names"]
    mean_abs = np.abs(d["shap_values"]).mean(axis=0)
    # Find indices for key descriptors
    target_raw = ["Al_plus_Ti", "VEC", "atomic_size_mismatch_delta"]
    found = []
    for tr in target_raw:
        for i, fn in enumerate(feat_names_raw):
            if tr in fn:
                found.append((tr, i, fn))
                break
    if len(found) < 2:
        print("  Figure C: insufficient target descriptors found, skipping")
        return

    fig, axes = plt.subplots(1, len(found), figsize=(2.6*len(found), 2.4))
    if len(found) == 1: axes = [axes]

    for ax, (tr, idx, fn) in zip(axes, found):
        shap_vals = d["shap_values"][:, idx]
        feat_vals = d["features"].iloc[:, idx].values
        fname = short_v3_map.get(fn, str(fn)[:18])

        ax.scatter(feat_vals, shap_vals, c=PAL["blue"], s=4, alpha=0.25, linewidth=0, rasterized=True)
        ax.axhline(0, color=PAL["lgray"], linewidth=0.5, alpha=0.6)

        # LOWESS trend
        try:
            from scipy.interpolate import make_interp_spline
            order = np.argsort(feat_vals)
            xs = feat_vals[order]
            ys = shap_vals[order]
            window = max(50, len(xs)//20)
            ys_smooth = np.convolve(ys, np.ones(window)/window, mode="same")
            ax.plot(xs, ys_smooth, color=PAL["gold"], linewidth=1.2, alpha=0.9)
        except:
            pass

        ax.set_xlabel(fname, fontsize=7, color=PAL["navy"])
        ax.set_ylabel("SHAP value", fontsize=6.5, color=PAL["gray"])
        ax.spines[["top","right"]].set_visible(False)
        ax.tick_params(labelsize=5.5)

    fig.suptitle("SHAP dependence for selected intrinsic descriptors (HV-high)", fontsize=8, fontweight="bold", color=PAL["navy"], y=1.02)
    for fmt, dpi_val in [("svg",300),("pdf",300),("png",900)]:
        suf = "_900dpi" if fmt=="png" else ""
        fig.savefig(os.path.join(FIG_DIR, f"shap_intrinsic_dependence_panels_v3{suf}.{fmt}"), dpi=dpi_val, bbox_inches="tight")
    plt.close(fig)
    print(f"  Figure C: dependence panels ({len(found)} descriptors) — done")
make_figC_dependence()

# ============================================================
# ENVIRONMENT LOG
# ============================================================
import sys, matplotlib as mpl
with open(os.path.join(OUT_DIR, "environment_log.txt"), "w") as f:
    f.write(f"Python: {sys.version}\n")
    f.write(f"matplotlib: {mpl.__version__}\n")
    f.write(f"numpy: {np.__version__}\n")
    f.write(f"pandas: {pd.__version__}\n")
    f.write(f"shap: {shap.__version__}\n")
    f.write("Environment: hea_v7 conda\n")
    f.write("Model retraining: NO\n")
    f.write("HPO/Optuna: NO\n")

print("\nSHAP Visual Design v3 complete.")
