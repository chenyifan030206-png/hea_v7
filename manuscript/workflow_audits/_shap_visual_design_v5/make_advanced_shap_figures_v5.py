"""
Advanced SHAP visual refinement v5.
Density-aware beeswarm, dual-axis, per-panel colormap, abbreviated labels.
Intrinsic-only. Frozen model read-only. No HPO. No retrain.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd
import joblib, os, warnings
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
OUT_DIR  = os.path.join(ROOT, "manuscript/workflow_audits/_shap_visual_design_v5")
FIG_DIR  = os.path.join(ROOT, "manuscript/figures/shap_visual_design_v5")
MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR  = os.path.join(ROOT, "data/features")
os.makedirs(FIG_DIR, exist_ok=True); os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================
# COLORS & COLORMAP v5
# ============================================================
SHAP_CMAP_V5 = LinearSegmentedColormap.from_list("v5_blue_gold", ["#2E6DA4","#F3EFE6","#D39A32"], N=256)
BAR_COLOR   = "#C5D3E0"; BAR_ALPHA = 0.55
TREND_CLR   = "#C7922F"
MEDIAN_CLR  = "#8A939B"
ZERO_CLR    = "#D5D8DC"
NAVY        = "#1A2E3F"; GRAY = "#6C757D"
SCATTER_CLR = "#4B7FAD"  # for dependence panels without feature coloring

plt.rcParams.update({
    "font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "font.size":7.5,"axes.titlesize":8.5,"axes.labelsize":7.2,
    "xtick.labelsize":6.2,"ytick.labelsize":6.2,"legend.fontsize":5.5,
    "axes.linewidth":0.55,"xtick.major.width":0.45,"ytick.major.width":0.45,
    "figure.facecolor":"white","axes.facecolor":"white",
    "savefig.dpi":300,"savefig.bbox":"tight",
})

def save_fig(fig, name):
    for fmt, dpi_val in [("svg",300),("pdf",300),("png",1200)]:
        suf = "_1200dpi" if fmt=="png" else ""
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
# V5 ABBREVIATED LABEL MAP
# ============================================================
def get_v5_label(f):
    raw = str(f)
    if raw.startswith("at_"): return raw[3:] + " at.%"
    if raw == "VEC": return "VEC"
    if raw == "atomic_size_mismatch_delta": return "delta"
    if raw == "FCC_stabilizer_sum": return "FCC prox."
    if raw == "BCC_B2_stabilizer_sum": return "BCC/B2 prox."
    if raw == "Al_plus_Ti": return "Al+Ti"
    if raw == "Al_over_Ti" or raw == "Al_over_Ti_safe": return "Al/Ti"
    if raw == "Ni_over_AlTi" or raw == "Ni_over_AlTi_safe": return "Ni/(Al+Ti)"
    if raw in ("FeCoNi_sum","FeCoNiCr_sum"): return "Base sum"
    if "shear_modulus" in raw: return "G std" if "std" in raw else "G mean"
    if "bulk_modulus" in raw:   return "K std" if "std" in raw else "K mean"
    if "valence_electrons" in raw: return "VEC std" if "std" in raw else "VEC mean"
    if "metallic_radius" in raw: return "r_met std" if "std" in raw else "r_met mean"
    if "atomic_radius" in raw:   return "r_at std" if "std" in raw else "r_at mean"
    if "electronegativity" in raw: return "chi std" if "std" in raw else "chi mean"
    if "melting_point" in raw:   return "T melt std" if "std" in raw else "T melt mean"
    if "refractory" in raw: return "Refractory"
    if "light_element" in raw: return "Light el."
    if "ideal_configurational_entropy" in raw: return "S_conf"
    if "mixing_enthalpy" in raw: return "dH mix"
    if "omega" in raw.lower() and "entropy" not in raw.lower(): return "Omega"
    # Fallback: clean up
    s = raw.replace("_weighted_mean","").replace("_weighted_std","_std").replace("_GPa","")
    s = s.replace("_range","_rng")[:18]
    return s

# ============================================================
# DENSITY-AWARE BEESWARM (bin-stacking)
# ============================================================
def beeswarm_y(shap_vals, nbins=80, amplitude=0.38):
    """Bin SHAP values along x, stack points alternatingly within each bin.
    Returns y-offsets in [-amplitude, +amplitude]."""
    n = len(shap_vals)
    xmin, xmax = shap_vals.min(), shap_vals.max()
    if xmax <= xmin: return np.zeros(n)
    bins = np.floor((shap_vals - xmin) / (xmax - xmin) * nbins).astype(int)
    bins = np.clip(bins, 0, nbins-1)
    # Count per bin, then assign stacking position
    offsets = np.zeros(n)
    bin_counts = {}
    for i in range(n):
        b = bins[i]
        cnt = bin_counts.get(b, 0)
        bin_counts[b] = cnt + 1
        # Alternate: even counts go positive, odd go negative
        sign = 1 if cnt % 2 == 0 else -1
        layer = (cnt // 2) + 1
        offsets[i] = sign * layer * amplitude / max(1, max(bin_counts.values())//2 + 1)
    # Scale to requested amplitude
    max_abs = max(abs(offsets).max(), 1e-6)
    offsets = offsets / max_abs * amplitude
    return offsets

# ============================================================
# DATA LOADING
# ============================================================
def load_shap_inputs(task_id="performance_hv_high_cls", task_label="HV-high", n_explain=1500, seed=42):
    mp = os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib")
    bundle = joblib.load(mp)
    pipe = bundle["pipeline"]; fa = bundle.get("features",[])
    Xf = pd.read_parquet(os.path.join(FEAT_DIR, task_id, "X_all_active.parquet"))
    if fa: Xf = Xf[[f for f in fa if f in Xf.columns]]
    def pp(X):
        if hasattr(pipe,"named_steps") and "impute" in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values
    steps = list(pipe.named_steps.keys()) if hasattr(pipe,"named_steps") else []
    ms = pipe.named_steps.get("model", pipe.named_steps[steps[-1]]) if steps else pipe
    Xe = Xf.sample(n=min(n_explain,len(Xf)), random_state=seed).copy()
    Xp = pp(Xe)
    import shap
    expl = shap.TreeExplainer(ms)
    raw = expl.shap_values(Xp)
    if isinstance(raw,list): sv = raw[1] if len(raw)>1 else raw[0]
    elif raw.ndim==3: sv = raw[:,:,1]
    else: sv = raw
    ev = expl.expected_value
    if isinstance(ev,(list,np.ndarray)): ev = ev[1] if len(np.atleast_1d(ev))>1 else float(ev)
    else: ev = float(ev)
    fl = list(Xe.columns); gs = [feature_group(f) for f in fl]
    im = np.array([g in INTRINSIC for g in gs])
    si = sv[:,im]; Xi = Xe.iloc[:,im]
    fi = [fl[i] for i in range(len(fl)) if im[i]]
    gi = [gs[i] for i in range(len(fl)) if im[i]]
    ma = np.abs(si).mean(axis=0)
    print(f"  {task_label}: {len(fi)} intrinsic (excl {sum(1 for g in gs if g=='context')} ctx)")
    return {"sv":si,"X":Xi,"fn":fi,"fg":gi,"ma":ma,"ev":ev,"n":len(Xi),"tl":task_label}

# ============================================================
# ADVANCED PANEL v5
# ============================================================
def make_panel_v5(data, top_n=10, n_dep=6):
    order = np.argsort(data["ma"])[::-1]
    tidx = order[:top_n]; didx = order[:n_dep]
    labels = [get_v5_label(data["fn"][i]) for i in range(len(data["fn"]))]
    n = len(tidx)

    fig = plt.figure(figsize=(11.0, 6.2))

    # ======== LEFT: DUAL-AXIS FUSION ========
    ax_bee = fig.add_axes([0.045, 0.10, 0.355, 0.84])
    ax_bar = ax_bee.twiny()

    bar_vals = data["ma"][tidx]
    y = np.arange(n)

    # Background bars (top axis)
    ax_bar.barh(y, bar_vals, height=0.46, color=BAR_COLOR, alpha=BAR_ALPHA, edgecolor="none", zorder=0)
    ax_bar.set_xlim(0, max(bar_vals)*1.22)
    ax_bar.set_xlabel("Mean |SHAP|", fontsize=7.5, color=GRAY, labelpad=6)
    ax_bar.tick_params(labelsize=6, colors=GRAY)
    # Annotate bar values
    for fi in range(n):
        ax_bar.text(bar_vals[fi]+0.0003, y[fi], f"{bar_vals[fi]:.4f}", va="center", fontsize=5.0, color="#5A6E7E")

    # Density-aware beeswarm (bottom axis)
    sv_all = data["sv"][:, tidx]
    shap_max = max(abs(sv_all.min()), abs(sv_all.max())) * 1.22
    rng = np.random.default_rng(42)
    for fi in range(n):
        svals = sv_all[:, fi]
        fvals = data["X"].iloc[:, tidx[fi]].values
        vlo, vhi = np.percentile(fvals, [1, 99])
        if vhi <= vlo: vhi = vlo + 1e-6
        colors = SHAP_CMAP_V5(np.clip((fvals-vlo)/(vhi-vlo), 0, 1))
        # Density-aware y offsets
        yoffs = beeswarm_y(svals, nbins=80, amplitude=0.34)
        ypos = y[fi] + yoffs
        ax_bee.scatter(svals, ypos, c=colors, s=5.5, alpha=0.78, linewidth=0, zorder=5)
    ax_bee.axvline(0, color=ZERO_CLR, linewidth=0.7, zorder=1)
    ax_bee.set_xlim(-shap_max, shap_max)
    ax_bee.set_ylim(-0.6, n-0.4)
    ax_bee.set_yticks(y)
    ax_bee.set_yticklabels([labels[tidx[i]] for i in range(n)], fontsize=6.3)
    ax_bee.set_xlabel("SHAP value", fontsize=7.5, color=GRAY, labelpad=2)
    ax_bee.spines[["top","right","left"]].set_visible(False)
    ax_bee.tick_params(left=False)
    ax_bee.set_title(f"{data['tl']} intrinsic SHAP", fontsize=9, fontweight="bold", color=NAVY, loc="left", pad=6)

    # ======== CENTER COLORBAR (long, thin) ========
    sm = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V5, norm=plt.Normalize(0,1)); sm.set_array([])
    cax = fig.add_axes([0.406, 0.28, 0.014, 0.40])
    cb = fig.colorbar(sm, cax=cax)
    cb.set_label("Feature value", fontsize=6.8, color=GRAY, labelpad=5)
    cb.ax.set_yticklabels(["Low","High"], fontsize=5.8)
    cb.outline.set_linewidth(0.4); cb.ax.tick_params(length=0)

    # ======== RIGHT: DEPENDENCE GRID (3x2) ========
    for di, feat_i in enumerate(didx):
        row, col = di // 3, di % 3
        ax = fig.add_axes([0.47 + col*0.178, 0.58 - row*0.42, 0.162, 0.33])
        fvals_dep = data["X"].iloc[:, feat_i].values
        svals_dep = data["sv"][:, feat_i]
        lbl = labels[feat_i]
        vlo, vhi = np.percentile(fvals_dep, [1, 99])
        if vhi <= vlo: vhi = vlo + 1e-6
        clrs = SHAP_CMAP_V5(np.clip((fvals_dep-vlo)/(vhi-vlo), 0, 1))
        ax.scatter(fvals_dep, svals_dep, c=clrs, s=7, alpha=0.65, linewidth=0, rasterized=True, zorder=2)
        ax.axhline(0, color=ZERO_CLR, linewidth=0.7, zorder=1)
        med = np.median(fvals_dep)
        ax.axvline(med, color=MEDIAN_CLR, linewidth=0.7, linestyle="--", alpha=0.75, zorder=1)
        # Smoothed trend
        if len(fvals_dep) > 50:
            oi = np.argsort(fvals_dep)
            try:
                from scipy.ndimage import gaussian_filter1d
                ys = gaussian_filter1d(svals_dep[oi], sigma=30)
            except:
                w = max(50, len(fvals_dep)//12)
                ys = np.convolve(svals_dep[oi], np.ones(w)/w, mode="same")
            ax.plot(fvals_dep[oi], ys, color=TREND_CLR, linewidth=1.2, alpha=0.90, zorder=3)
        ax.set_xlabel(lbl, fontsize=6.0, color=NAVY, labelpad=1)
        if col == 0: ax.set_ylabel("SHAP", fontsize=6.0, color=GRAY)
        ax.spines[["top","right"]].set_visible(False)
        ax.tick_params(labelsize=5.0)
        # Per-panel inset colorbar
        sm2 = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V5, norm=plt.Normalize(0,1)); sm2.set_array([])
        icax = ax.inset_axes([0.85, 0.55, 0.08, 0.32])
        icb = fig.colorbar(sm2, cax=icax)
        icb.ax.set_yticklabels([]); icb.outline.set_linewidth(0.3)
        if col == 2 and row == 2:
            icb.set_label("Feature\nvalue", fontsize=4.5, color=GRAY, labelpad=2)
            icb.ax.set_yticklabels(["L","H"], fontsize=4)
        # Per-panel legend (first panel only)
        if di == 0:
            h1 = Line2D([0],[0],color=TREND_CLR,lw=1.2,label="Trend")
            h2 = Line2D([0],[0],color=MEDIAN_CLR,lw=0.7,ls="--",label="Median")
            ax.legend(handles=[h1,h2], fontsize=5, loc="upper left", framealpha=0.55, edgecolor="none")

    fig.text(0.74, 0.975, "SHAP dependence", fontsize=9, fontweight="bold", color=NAVY, ha="center")
    save_fig(fig, "shap_HV_high_advanced_intrinsic_panel_v5")
    print("  Panel v5 — done")

# ============================================================
# DEPENDENCE GRID v5 (standalone SI)
# ============================================================
def make_grid_v5(data, top_n=10, n_panels=6):
    order = np.argsort(data["ma"])[::-1]
    didx = order[:n_panels]
    labels = [get_v5_label(data["fn"][i]) for i in range(len(data["fn"]))]
    fig, axes = plt.subplots(2, 3, figsize=(8.5, 5.2))
    axes = axes.flatten()
    for di, feat_i in enumerate(didx):
        ax = axes[di]
        xv = data["X"].iloc[:, feat_i].values
        sv = data["sv"][:, feat_i]
        lbl = labels[feat_i]
        vlo, vhi = np.percentile(xv, [1, 99])
        if vhi <= vlo: vhi = vlo + 1e-6
        clrs = SHAP_CMAP_V5(np.clip((xv-vlo)/(vhi-vlo), 0, 1))
        ax.scatter(xv, sv, c=clrs, s=8, alpha=0.60, linewidth=0, rasterized=True)
        ax.axhline(0, color=ZERO_CLR, linewidth=0.7)
        med = np.median(xv)
        ax.axvline(med, color=MEDIAN_CLR, linewidth=0.7, linestyle="--", alpha=0.75)
        if len(xv) > 50:
            oi = np.argsort(xv)
            try:
                from scipy.ndimage import gaussian_filter1d
                ys = gaussian_filter1d(sv[oi], sigma=30)
            except:
                w = max(50, len(xv)//12); ys = np.convolve(sv[oi], np.ones(w)/w, mode="same")
            ax.plot(xv[oi], ys, color=TREND_CLR, linewidth=1.3, alpha=0.90)
        ax.set_xlabel(lbl, fontsize=6.5, color=NAVY)
        if di % 3 == 0: ax.set_ylabel("SHAP value", fontsize=7, color=GRAY)
        ax.spines[["top","right"]].set_visible(False)
        ax.tick_params(labelsize=5.5)
        # Per-panel colorbar
        sm2 = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V5, norm=plt.Normalize(0,1)); sm2.set_array([])
        icax = ax.inset_axes([0.86, 0.58, 0.07, 0.28])
        icb = fig.colorbar(sm2, cax=icax)
        icb.outline.set_linewidth(0.3); icb.ax.set_yticklabels([])
        if di == 0:
            h1 = Line2D([0],[0],color=TREND_CLR,lw=1.3,label="Trend")
            h2 = Line2D([0],[0],color=MEDIAN_CLR,lw=0.7,ls="--",label="Median")
            ax.legend(handles=[h1,h2], fontsize=5.5, loc="upper left", framealpha=0.55, edgecolor="none")
    for di in range(n_panels, len(axes)): axes[di].set_visible(False)
    fig.suptitle("HV-high intrinsic descriptor SHAP dependence", fontsize=9.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, "shap_HV_high_intrinsic_dependence_grid_v5")
    print("  Grid v5 — done")

# ============================================================
# MAIN
# ============================================================
print("=== SHAP v5 ===\nLoading...")
data = load_shap_inputs()
print("\nPanel v5...")
make_panel_v5(data)
print("\nGrid v5...")
make_grid_v5(data)

# Source trace
pd.DataFrame([
    {"figure":"shap_HV_high_advanced_intrinsic_panel_v5","dual_axis":"twiny()","beeswarm":"density-aware bin-stacked",
     "colorbar":"center vertical 40%H","per_panel_cbar":"yes inset","labels":"v5 abbreviated","retrain":"NO"},
    {"figure":"shap_HV_high_intrinsic_dependence_grid_v5","dual_axis":"N/A","beeswarm":"N/A",
     "colorbar":"N/A","per_panel_cbar":"yes inset","labels":"v5 abbreviated","retrain":"NO"},
]).to_csv(os.path.join(OUT_DIR,"SOURCE_TRACE_MAP.csv"), index=False)
print("\n=== v5 done ===")
