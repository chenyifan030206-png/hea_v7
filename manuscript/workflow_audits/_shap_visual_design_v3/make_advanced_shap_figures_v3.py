"""
Advanced SHAP visual prototype v3 — HV-high fusion panel + dependence grid.
Single evidence line: Strengthening benefit / HV-high.
Based on task-level specifications for main-text SHAP figure design.
Intrinsic-only features. Manuscript-facing labels. Frozen model read-only. No HPO.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import joblib, os, warnings, csv, json
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT_DIR = os.path.join(ROOT, "manuscript/workflow_audits/_shap_interpretation_protocol_v1")
OUT_DIR  = os.path.join(ROOT, "manuscript/workflow_audits/_shap_visual_design_v3")
FIG_DIR  = os.path.join(ROOT, "manuscript/figures/shap_visual_design_v3")
MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR  = os.path.join(ROOT, "data/features")
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================
# GLOBAL STYLE — SCI journal
# ============================================================
PAL = {
    "navy":"#1A2E3F","blue":"#3B6FA0","teal":"#2C8C8C",
    "purple":"#8C6BB1","orange":"#D9872B","gold":"#C8963E",
    "gray":"#6C757D","lgray":"#D1D5DB","bg":"#F4F6F8",
    "white":"#FFFFFF","dark":"#111827","red":"#C94848",
}
# Custom scientific colormap for SHAP beeswarm feature value
SHAP_CMAP = LinearSegmentedColormap.from_list("shap_sci", [
    "#3B6FA0","#9BB4CC","#D5DDE3","#E9E1D5","#D4B896","#C8963E"
], N=256)

plt.rcParams.update({
    "font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "font.size":7,"axes.titlesize":8,"axes.labelsize":7,
    "xtick.labelsize":5.5,"ytick.labelsize":5.5,"legend.fontsize":5.5,
    "axes.linewidth":0.5,"xtick.major.width":0.4,"ytick.major.width":0.4,
    "figure.facecolor":"white","axes.facecolor":"white",
    "savefig.dpi":300,"savefig.bbox":"tight",
})

def save_fig(fig, name):
    for fmt, dpi_val in [("svg",300),("pdf",300),("png",900)]:
        suf = "_900dpi" if fmt=="png" else ""
        path = os.path.join(FIG_DIR, f"{name}{suf}.{fmt}")
        fig.savefig(path, dpi=dpi_val, bbox_inches="tight", facecolor="white", edgecolor="none")
    plt.close(fig)

# ============================================================
# FEATURE GROUP CLASSIFIER
# ============================================================
def feature_group(name):
    low = str(name).lower()
    if low.startswith("at_") or low.startswith("at_frac_"): return "composition"
    if any(k in low for k in ["entropy","omega","enthalpy","thermo"]): return "active_thermo"
    if any(k in low for k in ["l12","b2","laves","sigma","feconicralti","al_over_ti","ni_over"]): return "mechanism_proxy"
    if any(k in low for k in ["processing","process","temperature","cast","anneal","route","test_","missing_flag"]): return "context"
    return "physical_descriptor"
INTRINSIC = {"composition","physical_descriptor","active_thermo","mechanism_proxy"}

# ============================================================
# LABEL MAP
# ============================================================
def load_label_map():
    path = os.path.join(OUT_DIR, "MANUSCRIPT_FEATURE_LABEL_MAP_V3.csv")
    if os.path.exists(path):
        df = pd.read_csv(path)
        return dict(zip(df["raw_feature_name"], df["manuscript_label_v3"]))
    # Fallback: build from scratch
    return {}

LABEL_MAP = load_label_map()
def get_label(f):
    if f in LABEL_MAP: return LABEL_MAP[f]
    # Quick heuristic fallback
    s = str(f)
    s = s.replace("_weighted_mean",", mean").replace("_weighted_std",", std")
    s = s.replace("_range",", range").replace("_GPa","")
    if s.startswith("at_"): s = s[3:] + " (at.%)"
    return s[:45]

# ============================================================
# DATA LOADING
# ============================================================
def load_shap_inputs(task_id="performance_hv_high_cls", task_label="HV-high",
                     n_explain=1500, seed=42):
    """Load frozen model, compute SHAP, filter intrinsic, return structured dict."""
    model_path = os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib")
    bundle = joblib.load(model_path)
    pipe = bundle["pipeline"]
    features_all = bundle.get("features", [])
    X_full = pd.read_parquet(os.path.join(FEAT_DIR, task_id, "X_all_active.parquet"))
    if features_all:
        X_full = X_full[[f for f in features_all if f in X_full.columns]]

    # Preprocessor
    def preprocess(X):
        if hasattr(pipe, "named_steps") and "impute" in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values

    model_step = None
    if hasattr(pipe, "named_steps"):
        steps = list(pipe.named_steps.keys())
        model_step = pipe.named_steps.get("model", pipe.named_steps[steps[-1]])
    else:
        model_step = pipe

    # Sample for explanation
    X_exp = X_full.sample(n=min(n_explain, len(X_full)), random_state=seed).copy()
    Xp = preprocess(X_exp)

    # SHAP
    import shap
    explainer = shap.TreeExplainer(model_step)
    raw = explainer.shap_values(Xp)
    if isinstance(raw, list):
        sv = raw[1] if len(raw) > 1 else raw[0]
    elif raw.ndim == 3:
        sv = raw[:, :, 1]
    else:
        sv = raw

    # Expected value
    if isinstance(explainer.expected_value, (list, np.ndarray)):
        ev = explainer.expected_value[1] if len(np.atleast_1d(explainer.expected_value)) > 1 else explainer.expected_value
    else:
        ev = float(explainer.expected_value)

    feat_list = list(X_exp.columns)
    groups = [feature_group(f) for f in feat_list]
    intrinsic_mask = np.array([g in INTRINSIC for g in groups])

    # Filter
    sv_int = sv[:, intrinsic_mask]
    feat_int = [feat_list[i] for i in range(len(feat_list)) if intrinsic_mask[i]]
    X_int = X_exp.iloc[:, intrinsic_mask]
    groups_int = [groups[i] for i in range(len(feat_list)) if intrinsic_mask[i]]
    labels_int = [get_label(f) for f in feat_int]
    mean_abs = np.abs(sv_int).mean(axis=0)

    print(f"  {task_label}: {len(feat_int)} intrinsic (from {len(feat_list)}), context excluded: {sum(1 for g in groups if g=='context')}")

    return {
        "shap_values": sv_int, "X": X_int, "feature_names_raw": feat_int,
        "feature_labels": labels_int, "feature_groups": groups_int,
        "mean_abs": mean_abs, "expected_value": ev, "n_explain": len(X_int),
        "task_label": task_label, "task_id": task_id,
    }

# ============================================================
# RANK FEATURES BY MEAN |SHAP|
# ============================================================
def rank_features(data, n_top=10):
    order = np.argsort(data["mean_abs"])[::-1]
    return order[:n_top]

# ============================================================
# BEESWARM JITTER
# ============================================================
def beeswarm_offsets(values, feature_idx, n_features, seed=42):
    """Generate jittered y-positions for beeswarm-like scatter."""
    rng = np.random.default_rng(seed * (feature_idx + 1))
    y_base = n_features - 1 - feature_idx
    return y_base + rng.uniform(-0.35, 0.35, len(values))

# ============================================================
# DEPENDENCE PANEL
# ============================================================
def plot_dependence(ax, x_vals, shap_vals, xlabel, color=PAL["blue"],
                    draw_median=True, draw_trend=True):
    ax.scatter(x_vals, shap_vals, c=color, s=5, alpha=0.22, linewidth=0, rasterized=True)
    ax.axhline(0, color=PAL["lgray"], linewidth=0.5, alpha=0.6)
    # Median line
    if draw_median:
        med = np.median(x_vals)
        ax.axvline(med, color=PAL["gray"], linewidth=0.6, linestyle="--", alpha=0.6)
    # LOWESS trend via rolling mean
    if draw_trend and len(x_vals) > 50:
        order = np.argsort(x_vals)
        xs = x_vals[order]
        ys = shap_vals[order]
        w = max(60, len(xs)//15)
        ys_s = np.convolve(ys, np.ones(w)/w, mode="same")
        ax.plot(xs, ys_s, color=PAL["gold"], linewidth=0.9, alpha=0.85)
    ax.set_xlabel(xlabel, fontsize=6, color=PAL["navy"])
    ax.set_ylabel("SHAP value", fontsize=5.5, color=PAL["gray"])
    ax.spines[["top","right"]].set_visible(False)
    ax.tick_params(labelsize=5)

# ============================================================
# FUSION PANEL (left: bar + beeswarm)
# ============================================================
def plot_fusion_panel(ax, data, top_n=10):
    order = rank_features(data, top_n)
    order_list = list(order)
    n = len(order_list)

    # Background bars: mean |SHAP|
    bar_vals = data["mean_abs"][order_list]
    bar_colors = []
    for i in order_list:
        g = data["feature_groups"][i]
        if g == "composition": bar_colors.append("#6A9EC5")
        elif g == "physical_descriptor": bar_colors.append(PAL["blue"])
        elif g == "active_thermo": bar_colors.append("#5A8A8A")
        elif g == "mechanism_proxy": bar_colors.append("#B8864E")
        else: bar_colors.append(PAL["gray"])

    # Draw bars — note: we use twin x-axis for bars vs scatter
    bar_ax = ax
    y = np.arange(n)
    bar_ax.barh(y, bar_vals, height=0.55, color=bar_colors, alpha=0.25, edgecolor="none", zorder=0)

    # Beeswarm scatter — using secondary x-axis for SHAP values
    # We'll draw bars on primary (top), beeswarm on secondary (bottom)
    # Actually simpler: use one axis, bars as background, scatter overlaid with offset x
    # SHAP values are centered around 0, bars are positive-only. We'll split the axis visually.

    # Approach: use two separate x-scales
    # Top scale: mean |SHAP| (0 to max)
    # Bottom scale: SHAP value (symmetric)
    shap_max = max(abs(data["shap_values"][:, order_list].min()),
                   abs(data["shap_values"][:, order_list].max())) * 1.15

    # Draw beeswarm points
    for fi, feat_i in enumerate(order_list):
        svals = data["shap_values"][:, feat_i]
        fvals = data["X"].iloc[:, feat_i].values
        vmin, vmax = np.percentile(fvals, [2, 98])
        if vmax <= vmin: vmax = vmin + 1e-6
        colors = SHAP_CMAP(np.clip((fvals - vmin)/(vmax - vmin), 0, 1))
        y_jitter = beeswarm_offsets(svals, fi, n, seed=42)
        bar_ax.scatter(svals, y_jitter, c=colors, s=2.8, alpha=0.50, linewidth=0, zorder=5)

    # Feature labels
    for fi, feat_i in enumerate(order_list):
        lbl = data["feature_labels"][feat_i]
        # Truncate long labels
        if len(lbl) > 28: lbl = lbl[:26] + ".."
        bar_ax.text(-shap_max*1.18, fi, lbl, ha="right", va="center", fontsize=5.8, color=PAL["navy"])

    # x=0 line for SHAP
    bar_ax.axvline(0, color=PAL["lgray"], linewidth=0.5, alpha=0.7, zorder=0)

    bar_ax.set_yticks([])
    bar_ax.set_xlim(-shap_max*1.22, shap_max*0.55)
    bar_ax.set_xlabel("SHAP value", fontsize=6.5, color=PAL["gray"], labelpad=2)
    bar_ax.spines[["top","right","left"]].set_visible(False)
    bar_ax.tick_params(left=False, labelsize=5.5)

    # Add bar value annotations on right side
    for fi, feat_i in enumerate(order_list):
        v = bar_vals[fi]
        bar_ax.text(shap_max*0.60, fi, f"{v:.4f}", va="center", fontsize=5, color=PAL["gray"], alpha=0.8)

    # Mean |SHAP| label at top
    bar_ax.text(shap_max*0.60, n-0.6, "mean\n|SHAP|", ha="center", fontsize=5, color=PAL["gray"], alpha=0.7)


# ============================================================
# COMPOSITE FIGURE
# ============================================================
def make_advanced_shap_panel(data, top_n=10, n_dependence=6, output_name="shap_HV_high_advanced_intrinsic_panel_v3"):
    fig = plt.figure(figsize=(9.5, 5.8))

    # LEFT: Fusion panel (45% width)
    ax_left = fig.add_axes([0.05, 0.08, 0.38, 0.86])
    plot_fusion_panel(ax_left, data, top_n=top_n)
    ax_left.set_title("HV-high intrinsic SHAP", fontsize=8.5, fontweight="bold",
                      color=PAL["navy"], loc="left", pad=4)

    # Colorbar for beeswarm
    sm = plt.cm.ScalarMappable(cmap=SHAP_CMAP, norm=plt.Normalize(0,1))
    sm.set_array([])
    cbar_ax = fig.add_axes([0.05, 0.015, 0.15, 0.015])
    cbar = fig.colorbar(sm, cax=cbar_ax, orientation="horizontal")
    cbar.set_label("Feature value", fontsize=5, color=PAL["gray"])
    cbar.ax.tick_params(labelsize=4.5)
    cbar.outline.set_linewidth(0.3)

    # RIGHT: Dependence grid (3×2)
    order = rank_features(data, top_n)
    dep_order = order[:n_dependence]
    for di, feat_i in enumerate(dep_order):
        row, col = di // 3, di % 3
        ax_dep = fig.add_axes([0.48 + col*0.175, 0.58 - row*0.42, 0.15, 0.33])
        x_vals = data["X"].iloc[:, feat_i].values
        shap_vals = data["shap_values"][:, feat_i]
        lbl = data["feature_labels"][feat_i]
        if len(lbl) > 22: lbl = lbl[:20] + ".."
        plot_dependence(ax_dep, x_vals, shap_vals, lbl, color=PAL["blue"])
        # Small title
        ax_dep.set_title(lbl, fontsize=5.8, fontweight="bold", color=PAL["navy"], pad=2)

    # Overall title and notes
    fig.text(0.5, 0.97, "Intrinsic descriptor SHAP analysis — HV-high (Strengthening benefit)",
             ha="center", fontsize=9.5, fontweight="bold", color=PAL["navy"])
    fig.text(0.5, 0.01, "SHAP values indicate frozen-model sensitivity, not causal mechanism. "
             "Context/test-condition descriptors excluded. Mean |SHAP| bars (background) show global magnitude; "
             "points show per-sample SHAP distribution. Color: feature value (blue=low, gold=high).",
             ha="center", fontsize=5.2, color=PAL["gray"], style="italic")

    save_fig(fig, output_name)
    print(f"  {output_name} — done")
    return fig

# ============================================================
# DEPENDENCE GRID (standalone SI)
# ============================================================
def make_dependence_grid(data, top_n=10, n_panels=6, output_name="shap_HV_high_intrinsic_dependence_grid_v3"):
    order = rank_features(data, top_n)
    dep_order = order[:n_panels]

    fig, axes = plt.subplots(2, 3, figsize=(7.5, 4.5))
    axes = axes.flatten()
    for di, feat_i in enumerate(dep_order):
        ax = axes[di]
        x_vals = data["X"].iloc[:, feat_i].values
        shap_vals = data["shap_values"][:, feat_i]
        lbl = data["feature_labels"][feat_i]
        if len(lbl) > 24: lbl = lbl[:22] + ".."
        plot_dependence(ax, x_vals, shap_vals, lbl, color=PAL["blue"])
        ax.set_title(lbl, fontsize=6.5, fontweight="bold", color=PAL["navy"], pad=3)

    # Hide extra axes if any
    for di in range(len(dep_order), len(axes)):
        axes[di].set_visible(False)

    fig.suptitle("HV-high intrinsic descriptor SHAP dependence", fontsize=9, fontweight="bold", color=PAL["navy"], y=1.01)
    fig.text(0.5, 0.01, "SHAP dependence for top intrinsic descriptors. Lines: rolling-mean trend. "
             "y=0: no impact reference. Dashed vertical: median feature value. No threshold fabricated.",
             ha="center", fontsize=5.2, color=PAL["gray"], style="italic")
    save_fig(fig, output_name)
    print(f"  {output_name} — done")
    return fig

# ============================================================
# MAIN
# ============================================================
print("=== Advanced SHAP Visual Prototype v3 ===\n")

# Load HV-high data
print("Loading HV-high frozen model + SHAP data...")
data = load_shap_inputs("performance_hv_high_cls", "HV-high")

# Prototype 1: Advanced SHAP panel
print("\nPrototype 1: HV-high advanced SHAP panel")
make_advanced_shap_panel(data, top_n=10, n_dependence=6)

# Prototype 3: Dependence grid
print("\nPrototype 3: Dependence grid")
make_dependence_grid(data, top_n=10, n_panels=6)

# ============================================================
# SOURCE TRACE
# ============================================================
trace_rows = [
    {"figure_id":"shap_HV_high_advanced_intrinsic_panel_v3",
     "task_name":"HV-high","evidence_line":"Strengthening benefit",
     "source_shap_values":"frozen TreeExplainer on performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "source_X_data":"data/features/performance_hv_high_cls/X_all_active.parquet",
     "source_model":"models/feature_optimized_mainline_v2_refreeze_completion/performance_hv_high_cls__v2_refreeze_candidate.joblib",
     "source_label_map":"MANUSCRIPT_FEATURE_LABEL_MAP_V3.csv",
     "feature_filter_rule":"is_intrinsic=True; context/test-condition excluded; top 10 intrinsic",
     "plot_script":"make_advanced_shap_figures_v3.py","output_files":"svg/pdf/png",
     "mainline_consistency":"Frozen mainline; intrinsic only; no retrain; no HPO",
     "caveat":"SHAP = model sensitivity, not mechanism proof; context excluded from display only"},
    {"figure_id":"shap_HV_high_intrinsic_dependence_grid_v3",
     "task_name":"HV-high","evidence_line":"Strengthening benefit",
     "source_shap_values":"same as above","source_X_data":"same as above",
     "source_model":"same as above","source_label_map":"MANUSCRIPT_FEATURE_LABEL_MAP_V3.csv",
     "feature_filter_rule":"is_intrinsic=True; top 6 intrinsic",
     "plot_script":"make_advanced_shap_figures_v3.py","output_files":"svg/pdf/png",
     "mainline_consistency":"Frozen mainline; intrinsic only; no retrain",
     "caveat":"Trend lines = visual guide; no threshold fabricated"},
]
pd.DataFrame(trace_rows).to_csv(os.path.join(OUT_DIR, "SOURCE_TRACE_MAP.csv"), index=False)

# Environment log
import sys, shap
with open(os.path.join(OUT_DIR, "environment_log.txt"),"w") as f:
    f.write(f"Python: {sys.version}\nmatplotlib: {matplotlib.__version__}\n")
    f.write(f"numpy: {np.__version__}\npandas: {pd.__version__}\nshap: {shap.__version__}\n")
    f.write("Env: hea_v7 conda\nRetrain: NO\nHPO: NO\n")

print("\n=== Advanced SHAP v3 complete ===")
