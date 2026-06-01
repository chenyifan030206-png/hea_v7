"""
Advanced SHAP visual fidelity correction v4.
True dual-axis fusion panel + dependence grid. Intrinsic-only. Frozen model read-only.
Key v4 improvements: twiny() dual-axis, improved colormap, vertical colorbar, no in-figure caption, v4 labels.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import pandas as pd
import joblib, os, warnings
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
OUT_DIR  = os.path.join(ROOT, "manuscript/workflow_audits/_shap_visual_design_v4")
FIG_DIR  = os.path.join(ROOT, "manuscript/figures/shap_visual_design_v4")
MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR  = os.path.join(ROOT, "data/features")
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================
# PALETTE & COLORMAP — v4 improved
# ============================================================
SHAP_CMAP_V4 = LinearSegmentedColormap.from_list("hea_blue_ivory_gold", [
    "#2C6D9E",  # muted deep blue (low feature value)
    "#F0EEE8",  # warm ivory / light grey (middle)
    "#C88A2D",  # muted gold (high feature value)
], N=256)

BAR_COLOR  = "#7EA6C9"  # muted steel blue
TREND_CLR  = "#C7963A"  # muted ochre
MEDIAN_CLR = "#7D8790"  # neutral grey
ZERO_CLR   = "#DADDE1"  # light grey
NAVY       = "#1A2E3F"
GRAY       = "#6C757D"

plt.rcParams.update({
    "font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "font.size":7.5,"axes.titlesize":8.5,"axes.labelsize":7.5,
    "xtick.labelsize":6.5,"ytick.labelsize":6.5,"legend.fontsize":6,
    "axes.linewidth":0.6,"xtick.major.width":0.5,"ytick.major.width":0.5,
    "figure.facecolor":"white","axes.facecolor":"white",
    "savefig.dpi":300,"savefig.bbox":"tight",
})

def save_fig(fig, name):
    for fmt, dpi_val in [("svg",300),("pdf",300),("png",900)]:
        suf = "_900dpi" if fmt=="png" else ""
        fig.savefig(os.path.join(FIG_DIR, f"{name}{suf}.{fmt}"), dpi=dpi_val,
                    bbox_inches="tight", facecolor="white", edgecolor="none")
    plt.close(fig)

# ============================================================
# FEATURE GROUP + INTRINSIC FILTER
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
# V4 FEATURE LABEL MAP
# ============================================================
def make_label_v4(features):
    rows = []
    for f in features:
        raw = str(f); g = feature_group(raw)
        if raw.startswith("at_") and g == "composition":
            lbl = raw[3:] + " content"; short = raw[3:]
        elif raw == "VEC":                    lbl = "Valence electron concentration"; short = "VEC"
        elif raw == "atomic_size_mismatch_delta": lbl = "Atomic-size mismatch, delta"; short = "delta"
        elif raw == "ideal_configurational_entropy_R_units": lbl = "Configurational entropy"; short = "S_conf"
        elif "mixing_enthalpy" in raw:        lbl = "Mixing enthalpy"; short = "dH_mix"
        elif raw == "FCC_stabilizer_sum":      lbl = "FCC-stabilizer proxy"; short = "FCC proxy"
        elif raw == "BCC_B2_stabilizer_sum":   lbl = "BCC/B2-stabilizer proxy"; short = "BCC/B2 proxy"
        elif raw == "Al_plus_Ti":              lbl = "Al+Ti content"; short = "Al+Ti"
        elif raw == "Al_over_Ti" or raw == "Al_over_Ti_safe": lbl = "Al/Ti ratio"; short = "Al/Ti"
        elif raw == "Ni_over_AlTi" or raw == "Ni_over_AlTi_safe": lbl = "Ni/(Al+Ti) ratio"; short = "Ni/(Al+Ti)"
        elif raw in ("FeCoNi_sum","FeCoNiCr_sum"): lbl = "Fe+Co+Ni+Cr content"; short = "Base sum"
        elif "shear_modulus" in raw:
            lbl = "Shear-modulus dispersion" if "std" in raw else "Shear modulus, mean"; short = "G disp" if "std" in raw else "G, mean"
        elif "bulk_modulus" in raw:
            lbl = "Bulk-modulus dispersion" if "std" in raw else "Bulk modulus, mean"; short = "K disp" if "std" in raw else "K, mean"
        elif "valence_electrons" in raw:
            lbl = "Valence-electron dispersion" if "std" in raw else "Valence electrons, mean"; short = "VEC disp" if "std" in raw else "VEC, mean"
        elif "metallic_radius" in raw:
            lbl = "Metallic-radius dispersion" if "std" in raw else "Metallic radius, mean"; short = "r_met disp" if "std" in raw else "r_met, mean"
        elif "atomic_radius" in raw:
            lbl = "Atomic-radius dispersion" if "std" in raw else "Atomic radius, mean"; short = "r_at disp" if "std" in raw else "r_at, mean"
        elif "electronegativity" in raw:
            lbl = "Electronegativity disp." if "std" in raw else "Electronegativity, mean"; short = "chi disp" if "std" in raw else "chi, mean"
        elif "melting_point" in raw:
            lbl = "Melting-point dispersion" if "std" in raw else "Melting point, mean"; short = "T_melt disp" if "std" in raw else "T_melt, mean"
        elif "refractory" in raw:              lbl = "Refractory fraction"; short = "Refractory"
        elif "light_element" in raw:           lbl = "Light-element fraction"; short = "Light el."
        elif "density" in raw:                 lbl = "Density, " + ("disp" if "std" in raw else "mean"); short = "rho"
        elif "elastic" in raw and "anisotropy" in raw: lbl = "Elastic anisotropy"; short = "Anisotropy"
        elif "FeCoNiCrAlTi" in raw or "feconicralti" in raw.lower(): lbl = "FeCoNiCrAlTi proxy"; short = "FeCoNiCrAlTi"
        elif g == "physical_descriptor":
            lbl = raw.replace("_weighted_mean",", mean").replace("_weighted_std",", disp")
            lbl = lbl.replace("_GPa","").replace("_range",", range"); short = lbl[:24]
        elif g == "active_thermo":             lbl = raw; short = raw[:22]
        elif g == "mechanism_proxy":           lbl = raw; short = raw[:22]
        else:                                  lbl = raw; short = raw[:20]
        rows.append({"raw_feature_name":raw,"feature_group":g,"manuscript_label_v4":lbl[:55],"short_label_v4":short[:24],"is_intrinsic":g in INTRINSIC})
    return pd.DataFrame(rows)

# ============================================================
# DATA LOADING
# ============================================================
def load_shap_inputs(task_id="performance_hv_high_cls", task_label="HV-high", n_explain=1500, seed=42):
    model_path = os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib")
    bundle = joblib.load(model_path)
    pipe = bundle["pipeline"]; features_all = bundle.get("features",[])
    X_full = pd.read_parquet(os.path.join(FEAT_DIR, task_id, "X_all_active.parquet"))
    if features_all: X_full = X_full[[f for f in features_all if f in X_full.columns]]
    def preprocess(X):
        if hasattr(pipe,"named_steps") and "impute" in pipe.named_steps: return pipe.named_steps["impute"].transform(X)
        return X.values
    steps = list(pipe.named_steps.keys()) if hasattr(pipe,"named_steps") else []
    model_step = pipe.named_steps.get("model", pipe.named_steps[steps[-1]]) if steps else pipe
    X_exp = X_full.sample(n=min(n_explain,len(X_full)), random_state=seed).copy()
    Xp = preprocess(X_exp)
    import shap
    explainer = shap.TreeExplainer(model_step)
    raw = explainer.shap_values(Xp)
    if isinstance(raw,list): sv = raw[1] if len(raw)>1 else raw[0]
    elif raw.ndim==3: sv = raw[:,:,1]
    else: sv = raw
    ev = explainer.expected_value
    if isinstance(ev,(list,np.ndarray)): ev = ev[1] if len(np.atleast_1d(ev))>1 else float(ev)
    else: ev = float(ev)
    feat_list = list(X_exp.columns); groups = [feature_group(f) for f in feat_list]
    intrinsic_mask = np.array([g in INTRINSIC for g in groups])
    sv_int = sv[:,intrinsic_mask]; X_int = X_exp.iloc[:,intrinsic_mask]
    feat_int = [feat_list[i] for i in range(len(feat_list)) if intrinsic_mask[i]]
    groups_int = [groups[i] for i in range(len(feat_list)) if intrinsic_mask[i]]
    mean_abs = np.abs(sv_int).mean(axis=0)
    print(f"  {task_label}: {len(feat_int)} intrinsic (from {len(feat_list)}), ctx excl: {sum(1 for g in groups if g=='context')}")
    return {"shap_values":sv_int,"X":X_int,"feature_names_raw":feat_int,"feature_groups":groups_int,
            "mean_abs":mean_abs,"expected_value":ev,"n_explain":len(X_int),"task_label":task_label}

# ============================================================
# ADVANCED SHAP PANEL v4 (dual-axis fusion)
# ============================================================
def make_advanced_panel_v4(data, top_n=10, n_dep=6):
    order = np.argsort(data["mean_abs"])[::-1]
    top_idx = order[:top_n]
    # Build v4 labels
    label_df = make_label_v4(data["feature_names_raw"])
    label_map = dict(zip(label_df["raw_feature_name"], label_df["manuscript_label_v4"]))

    fig = plt.figure(figsize=(10.2, 6.0))

    # ============ LEFT: DUAL-AXIS FUSION PANEL ============
    ax_bee = fig.add_axes([0.06, 0.10, 0.37, 0.83])
    ax_bar = ax_bee.twiny()

    bar_vals = data["mean_abs"][top_idx]
    n = len(top_idx)
    y = np.arange(n)

    # Background bars on top axis
    ax_bar.barh(y, bar_vals, height=0.48, color=BAR_COLOR, alpha=0.38, edgecolor="none", zorder=0)
    ax_bar.set_xlim(0, max(bar_vals)*1.18)
    ax_bar.set_xlabel("Mean |SHAP|", fontsize=7.5, color=GRAY, labelpad=6)
    ax_bar.tick_params(labelsize=6, colors=GRAY)

    # Beeswarm scatter on bottom axis
    shap_vals_all = data["shap_values"][:, top_idx]
    shap_max = max(abs(shap_vals_all.min()), abs(shap_vals_all.max())) * 1.18
    rng = np.random.default_rng(42)
    for fi in range(n):
        svals = shap_vals_all[:, fi]
        fvals = data["X"].iloc[:, top_idx[fi]].values
        vlo, vhi = np.percentile(fvals, [1, 99])
        if vhi <= vlo: vhi = vlo + 1e-6
        colors = SHAP_CMAP_V4(np.clip((fvals-vlo)/(vhi-vlo), 0, 1))
        yj = y[fi] + rng.uniform(-0.17, 0.17, len(svals))
        ax_bee.scatter(svals, yj, c=colors, s=7, alpha=0.72, linewidth=0, zorder=5)

    ax_bee.axvline(0, color=ZERO_CLR, linewidth=0.7, zorder=1)
    ax_bee.set_xlim(-shap_max, shap_max)
    ax_bee.set_xlabel("SHAP value", fontsize=7.5, color=GRAY, labelpad=2)
    ax_bee.set_ylim(-0.7, n-0.3)
    ax_bee.set_yticks(y)
    ax_bee.set_yticklabels([label_map.get(data["feature_names_raw"][top_idx[i]], str(data["feature_names_raw"][top_idx[i]])[:22]) for i in range(n)], fontsize=6.5)
    ax_bee.spines[["top","right","left"]].set_visible(False)
    ax_bee.tick_params(left=False, labelsize=6.5)
    ax_bee.set_title(f"{data['task_label']} intrinsic SHAP", fontsize=9, fontweight="bold", color=NAVY, loc="left", pad=5)

    # ============ COLORBAR ============
    sm = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V4, norm=plt.Normalize(0,1))
    sm.set_array([])
    cbar_ax = fig.add_axes([0.435, 0.30, 0.012, 0.35])
    cbar = fig.colorbar(sm, cax=cbar_ax)
    cbar.set_label("Feature\nvalue", fontsize=6.5, color=GRAY, labelpad=4)
    cbar.ax.set_yticklabels(["Low","High"], fontsize=5.5)
    cbar.outline.set_linewidth(0.4)
    cbar.ax.tick_params(length=0)

    # ============ RIGHT: DEPENDENCE GRID (3x2) ============
    dep_idx = top_idx[:n_dep]
    for di, feat_i in enumerate(dep_idx):
        row, col = di // 3, di % 3
        ax = fig.add_axes([0.48 + col*0.175, 0.58 - row*0.42, 0.158, 0.33])
        xv = data["X"].iloc[:, feat_i].values
        sv = data["shap_values"][:, feat_i]
        lbl = label_map.get(data["feature_names_raw"][feat_i], str(data["feature_names_raw"][feat_i])[:20])
        if len(lbl) > 22: lbl = lbl[:20] + ".."

        ax.scatter(xv, sv, c="#7EA6C9", s=9, alpha=0.55, linewidth=0, rasterized=True, zorder=2)
        ax.axhline(0, color=ZERO_CLR, linewidth=0.7, zorder=1)
        med = np.median(xv)
        ax.axvline(med, color=MEDIAN_CLR, linewidth=0.7, linestyle="--", alpha=0.7, zorder=1)
        # LOWESS-like smooth trend via gaussian filter
        if len(xv) > 50:
            ord_idx = np.argsort(xv)
            try:
                from scipy.ndimage import gaussian_filter1d
                ys = gaussian_filter1d(sv[ord_idx], sigma=30)
            except:
                w = max(50, len(xv)//12)
                ys = np.convolve(sv[ord_idx], np.ones(w)/w, mode="same")
            ax.plot(xv[ord_idx], ys, color=TREND_CLR, linewidth=1.3, alpha=0.88, zorder=3)
        ax.set_xlabel(lbl, fontsize=6.2, color=NAVY, labelpad=1)
        if col == 0: ax.set_ylabel("SHAP", fontsize=6, color=GRAY)
        ax.spines[["top","right"]].set_visible(False)
        ax.tick_params(labelsize=5.2)
        # Legend only in first panel
        if di == 0:
            from matplotlib.lines import Line2D
            h1 = Line2D([0],[0],color=TREND_CLR,lw=1.3,label="Trend")
            h2 = Line2D([0],[0],color=MEDIAN_CLR,lw=0.7,ls="--",label="Median")
            ax.legend(handles=[h1,h2], fontsize=5, loc="upper right", framealpha=0.6, edgecolor="none")
    fig.text(0.74, 0.975, "SHAP dependence", fontsize=8.5, fontweight="bold", color=NAVY, ha="center")
    save_fig(fig, "shap_HV_high_advanced_intrinsic_panel_v4")
    print("  Advanced panel v4 — done")

# ============================================================
# DEPENDENCE GRID v4 (standalone SI)
# ============================================================
def make_dependence_grid_v4(data, top_n=10, n_panels=6):
    order = np.argsort(data["mean_abs"])[::-1]
    dep_idx = order[:n_panels]
    label_df = make_label_v4(data["feature_names_raw"])
    label_map = dict(zip(label_df["raw_feature_name"], label_df["manuscript_label_v4"]))
    fig, axes = plt.subplots(2, 3, figsize=(8.0, 5.0))
    axes = axes.flatten()
    for di, feat_i in enumerate(dep_idx):
        ax = axes[di]
        xv = data["X"].iloc[:, feat_i].values; sv = data["shap_values"][:, feat_i]
        lbl = label_map.get(data["feature_names_raw"][feat_i], str(data["feature_names_raw"][feat_i])[:22])
        if len(lbl) > 24: lbl = lbl[:22] + ".."
        ax.scatter(xv, sv, c="#7EA6C9", s=10, alpha=0.50, linewidth=0, rasterized=True)
        ax.axhline(0, color=ZERO_CLR, linewidth=0.7)
        med = np.median(xv); ax.axvline(med, color=MEDIAN_CLR, linewidth=0.7, linestyle="--", alpha=0.7)
        if len(xv) > 50:
            ord_idx = np.argsort(xv)
            try:
                from scipy.ndimage import gaussian_filter1d
                ys = gaussian_filter1d(sv[ord_idx], sigma=30)
            except:
                w = max(50, len(xv)//12); ys = np.convolve(sv[ord_idx], np.ones(w)/w, mode="same")
            ax.plot(xv[ord_idx], ys, color=TREND_CLR, linewidth=1.3, alpha=0.88)
        ax.set_xlabel(lbl, fontsize=6.8, color=NAVY)
        if di % 3 == 0: ax.set_ylabel("SHAP value", fontsize=7, color=GRAY)
        ax.spines[["top","right"]].set_visible(False)
        ax.tick_params(labelsize=5.8)
    for di in range(len(dep_idx), len(axes)): axes[di].set_visible(False)
    fig.suptitle("HV-high intrinsic descriptor SHAP dependence", fontsize=9.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, "shap_HV_high_intrinsic_dependence_grid_v4")
    print("  Dependence grid v4 — done")

# ============================================================
# MAIN
# ============================================================
print("=== Advanced SHAP v4 ===\nLoading HV-high...")
data = load_shap_inputs("performance_hv_high_cls","HV-high")

print("\nPrototype A: Advanced panel v4")
make_advanced_panel_v4(data, top_n=10, n_dep=6)

print("\nPrototype B: Dependence grid v4")
make_dependence_grid_v4(data, top_n=10, n_panels=6)

# Save label map v4
label_df = make_label_v4(data["feature_names_raw"])
label_df.to_csv(os.path.join(OUT_DIR,"MANUSCRIPT_FEATURE_LABEL_MAP_V4.csv"), index=False)

# Source trace
trace = pd.DataFrame([
    {"figure_id":"shap_HV_high_advanced_intrinsic_panel_v4","task":"HV-high","evidence_line":"Strengthening benefit",
     "dual_axis":"twiny() — ax_bee (SHAP) + ax_bar (mean|SHAP|)","colormap":"hea_blue_ivory_gold v4",
     "colorbar":"vertical between left panel and dependence grid","in_figure_caption":"removed",
     "label_map":"v4 manuscript-facing","output":"svg/pdf/900dpi png","retrain":"NO"},
    {"figure_id":"shap_HV_high_intrinsic_dependence_grid_v4","task":"HV-high","evidence_line":"Strengthening benefit",
     "dual_axis":"N/A","colormap":"N/A","colorbar":"N/A","in_figure_caption":"N/A",
     "label_map":"v4 manuscript-facing","output":"svg/pdf/900dpi png","retrain":"NO"},
])
trace.to_csv(os.path.join(OUT_DIR,"SOURCE_TRACE_MAP.csv"), index=False)
print("\n=== v4 complete ===")
