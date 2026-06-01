"""
Advanced SHAP v7 — bar spacing fix, high-contrast colormap, smooth trend, main-text 2x2 version.
Intrinsic-only. Frozen model read-only. No retrain. No HPO.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.gridspec import GridSpec
from mpl_toolkits.axes_grid1 import make_axes_locatable
from matplotlib.lines import Line2D
import numpy as np; import pandas as pd
import joblib, os, warnings
warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
OUT_DIR  = os.path.join(ROOT, "manuscript/workflow_audits/_shap_visual_design_v7")
FIG_DIR  = os.path.join(ROOT, "manuscript/figures/shap_visual_design_v7")
MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR  = os.path.join(ROOT, "data/features")
os.makedirs(FIG_DIR, exist_ok=True); os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================
# V7 COLORS — high-contrast cool-warm
# ============================================================
SHAP_CMAP_V7 = LinearSegmentedColormap.from_list("v7_cool_warm",
    ["#2166AC","#92C5DE","#F7F7F7","#F4A582","#B35806"], N=256)
BAR_COLOR = "#D97A7A"; BAR_EDGE = "#B95D61"; BAR_ALPHA = 0.72
TREND_CLR  = "#555555"; MEDIAN_CLR = "#8A939B"; ZERO_CLR = "#D5D8DC"
NAVY = "#1A2E3F"; GRAY = "#6C757D"; TRANS_CLR = "#C44E52"

plt.rcParams.update({
    "font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
    "font.size":7.5,"axes.titlesize":8.5,"axes.labelsize":7.2,
    "xtick.labelsize":6.2,"ytick.labelsize":6.2,"legend.fontsize":5.2,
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
# FEATURE GROUP + LABELS
# ============================================================
def feature_group(name):
    low = str(name).lower()
    if low.startswith("at_") or low.startswith("at_frac_"): return "composition"
    if any(k in low for k in ["entropy","omega","enthalpy","thermo"]): return "active_thermo"
    if any(k in low for k in ["l12","b2","laves","sigma","feconicralti","al_over_ti","ni_over"]): return "mechanism_proxy"
    if any(k in low for k in ["processing","process","temperature","cast","anneal","route","test_","missing_flag"]): return "context"
    return "physical_descriptor"
INTRINSIC = {"composition","physical_descriptor","active_thermo","mechanism_proxy"}

def get_label(f):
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
    return raw.replace("_weighted_mean","").replace("_weighted_std","_std").replace("_GPa","")[:16]

# ============================================================
# DENSITY-AWARE BEESWARM
# ============================================================
def beeswarm_y(shap_vals, nbins=80, amplitude=0.38):
    n = len(shap_vals); xmin, xmax = shap_vals.min(), shap_vals.max()
    if xmax <= xmin: return np.zeros(n)
    bins = np.clip(np.floor((shap_vals-xmin)/(xmax-xmin)*nbins).astype(int), 0, nbins-1)
    offsets = np.zeros(n); bin_counts = {}
    for i in range(n):
        b = bins[i]; cnt = bin_counts.get(b, 0); bin_counts[b] = cnt + 1
        sign = 1 if cnt % 2 == 0 else -1; layer = (cnt // 2) + 1
        offsets[i] = sign * layer * amplitude / max(1, max(bin_counts.values())//2 + 1)
    m = max(abs(offsets).max(), 1e-6)
    return offsets / m * amplitude

# ============================================================
# SMART LEGEND LOCATION
# ============================================================
def smart_legend_loc(xv, sv):
    xr = xv.max()-xv.min() or 1; yr = sv.max()-sv.min() or 1
    corners = {"upper right":(0.75,0.75,1.0,1.0),"upper left":(0.0,0.75,0.25,1.0),
               "lower right":(0.75,0.0,1.0,0.25),"lower left":(0.0,0.0,0.25,0.25)}
    best, best_d = "upper left", 1e9
    for loc, (x0,y0,x1,y1) in corners.items():
        d = ((xv>=xv.min()+x0*xr)&(xv<=xv.min()+x1*xr)&(sv>=sv.min()+y0*yr)&(sv<=sv.min()+y1*yr)).sum()
        if d < best_d: best_d = d; best = loc
    return best

# ============================================================
# SMOOTH TREND: quantile-binned median + PCHIP interpolation
# ============================================================
def smooth_trend(xv, svals, n_bins=20):
    """Quantile-binned median SHAP trend with PCHIP interpolation."""
    if len(xv) < n_bins * 3: return None, None
    try:
        from scipy.interpolate import PchipInterpolator
    except ImportError:
        return None, None
    # Clip extremes
    xlo, xhi = np.percentile(xv, [1, 99])
    mask = (xv >= xlo) & (xv <= xhi)
    xc, sc = xv[mask], svals[mask]
    if len(xc) < n_bins * 2: return None, None
    # Quantile bins
    q_edges = np.linspace(0, 100, n_bins+1)
    bin_med_x, bin_med_s = [], []
    for i in range(n_bins):
        lo, hi = np.percentile(xc, [q_edges[i], q_edges[i+1]])
        bm = (xc >= lo) & (xc < hi) if i < n_bins-1 else (xc >= lo) & (xc <= hi)
        if bm.sum() >= 3:
            bin_med_x.append(np.median(xc[bm]))
            bin_med_s.append(np.median(sc[bm]))
    if len(bin_med_x) < 5: return None, None
    bin_med_x = np.array(bin_med_x); bin_med_s = np.array(bin_med_s)
    order = np.argsort(bin_med_x)
    bx, bs = bin_med_x[order], bin_med_s[order]
    try:
        pchip = PchipInterpolator(bx, bs)
        xs = np.linspace(bx[0], bx[-1], 200)
        ys = pchip(xs)
        return xs, ys
    except:
        return None, None

# ============================================================
# TRANSITION DETECTION
# ============================================================
def detect_transition(xv, svals):
    xs, ys = smooth_trend(xv, svals, n_bins=20)
    if xs is None: return None, None, False
    dy = np.gradient(ys)
    zero_cross = np.argmin(np.abs(ys))
    search_win = max(10, len(xs)//6)
    lo, hi = max(0, zero_cross-search_win), min(len(xs)-1, zero_cross+search_win)
    if hi > lo:
        idx = lo + np.argmax(np.abs(dy[lo:hi]))
        return xs[idx], ys[idx], abs(dy[idx]) > 0.0005
    return None, None, False

# ============================================================
# DATA LOADING
# ============================================================
def load_shap_inputs(task_id="performance_hv_high_cls", task_label="HV-high", n_explain=1500, seed=42):
    mp = os.path.join(MODEL_DIR, f"{task_id}__v2_refreeze_candidate.joblib")
    bundle = joblib.load(mp); pipe = bundle["pipeline"]; fa = bundle.get("features",[])
    Xf = pd.read_parquet(os.path.join(FEAT_DIR, task_id, "X_all_active.parquet"))
    if fa: Xf = Xf[[f for f in fa if f in Xf.columns]]
    def pp(X):
        if hasattr(pipe,"named_steps") and "impute" in pipe.named_steps:
            return pipe.named_steps["impute"].transform(X)
        return X.values
    steps = list(pipe.named_steps.keys()) if hasattr(pipe,"named_steps") else []
    ms = pipe.named_steps.get("model", pipe.named_steps[steps[-1]]) if steps else pipe
    Xe = Xf.sample(n=min(n_explain,len(Xf)), random_state=seed).copy(); Xp = pp(Xe)
    import shap
    expl = shap.TreeExplainer(ms); raw = expl.shap_values(Xp)
    if isinstance(raw,list): sv = raw[1] if len(raw)>1 else raw[0]
    elif raw.ndim==3: sv = raw[:,:,1]
    else: sv = raw
    ev = expl.expected_value
    if isinstance(ev,(list,np.ndarray)): ev = ev[1] if len(np.atleast_1d(ev))>1 else float(ev)
    else: ev = float(ev)
    try: proba = ms.predict_proba(Xp)[:,1]
    except: proba = None
    fl = list(Xe.columns); gs = [feature_group(f) for f in fl]
    im = np.array([g in INTRINSIC for g in gs])
    si = sv[:,im]; Xi = Xe.iloc[:,im]
    fi = [fl[i] for i in range(len(fl)) if im[i]]
    gi = [gs[i] for i in range(len(fl)) if im[i]]
    ma = np.abs(si).mean(axis=0)
    print(f"  {task_label}: {len(fi)} intrinsic (excl {sum(1 for g in gs if g=='context')} ctx)")
    return {"sv":si,"X":Xi,"fn":fi,"fg":gi,"ma":ma,"ev":ev,"n":len(Xi),"tl":task_label,"proba":proba}

# ============================================================
# DEPENDENCE PANEL HELPER
# ============================================================
def draw_dependence_panel(ax, xv, svd, clrs, lbl, proba, cbar_label, show_cbar_label):
    ax.scatter(xv, svd, c=clrs, s=5, alpha=0.62, linewidth=0, rasterized=True, zorder=2)
    ax.axhline(0, color=ZERO_CLR, linewidth=0.7, zorder=1)
    med = np.median(xv)
    ax.axvline(med, color=MEDIAN_CLR, linewidth=0.7, linestyle="--", alpha=0.75, zorder=1)
    # Smooth trend
    xs, ys = smooth_trend(xv, svd, n_bins=20)
    if xs is not None:
        ax.plot(xs, ys, color=TREND_CLR, linewidth=1.2, alpha=0.90, zorder=3)
    # Transition
    tx, ty, has_trans = detect_transition(xv, svd)
    if has_trans and tx is not None:
        ax.axvline(tx, color=TRANS_CLR, linewidth=0.8, linestyle="dotted", alpha=0.75, zorder=1)
    ax.set_xlabel(lbl, fontsize=6.0, color=NAVY, labelpad=1)
    ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=5.0)
    # Per-panel colorbar
    divider = make_axes_locatable(ax)
    pcax = divider.append_axes("right", size="5%", pad=0.06)
    sm2 = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V7, norm=plt.Normalize(0,1)); sm2.set_array([])
    pcb = plt.colorbar(sm2, cax=pcax)
    pcb.outline.set_linewidth(0.3); pcb.set_ticks([0,1]); pcb.ax.tick_params(labelsize=4)
    if show_cbar_label: pcb.set_label(cbar_label, fontsize=4.8, color=GRAY, labelpad=2, rotation=90)
    # Legend
    loc = smart_legend_loc(xv, svd)
    hh = [Line2D([0],[0],color=TREND_CLR,lw=1.2,label="Trend fit")]
    if has_trans and tx is not None:
        hh.append(Line2D([0],[0],color=TRANS_CLR,lw=0.8,ls="dotted",label=f"Trans: {tx:.2f}"))
    hh.append(Line2D([0],[0],color=MEDIAN_CLR,lw=0.7,ls="--",label=f"Median: {med:.2f}"))
    ax.legend(handles=hh, fontsize=4.5, loc=loc, framealpha=0.60, edgecolor="none")
    return ax

# ============================================================
# BUILD PANEL (shared logic)
# ============================================================
def build_panel(data, dep_feat_indices, output_name, n_cols=3, fig_width=12.0,
                main_title_right="SHAP dependence"):
    order = np.argsort(data["ma"])[::-1]
    tidx = order[:10]; n = len(tidx)
    labels = [get_label(data["fn"][i]) for i in range(len(data["fn"]))]
    proba = data.get("proba")
    cbar_label = "P(HV-high)" if proba is not None else "Feature value"

    n_dep = len(dep_feat_indices)
    n_rows = (n_dep + n_cols - 1) // n_cols

    fig = plt.figure(figsize=(fig_width, 6.6))
    outer = GridSpec(1, 3, figure=fig, width_ratios=[1.30, 0.042, 1.80],
                     wspace=0.24, left=0.04, right=0.98, top=0.94, bottom=0.08)

    # ======== LEFT PANEL ========
    ax_left = fig.add_subplot(outer[0, 0])
    ax_bar = ax_left.twiny()
    bar_vals = data["ma"][tidx]; y = np.arange(n)

    # Bars (top axis) — v7: wider xlim so bars don't invade right
    bar_xmax = max(bar_vals) * 1.32
    ax_bar.barh(y, bar_vals, height=0.44, color=BAR_COLOR, alpha=BAR_ALPHA,
                edgecolor=BAR_EDGE, linewidth=0.3, zorder=0)
    ax_bar.set_xlim(0, bar_xmax)
    ax_bar.set_xlabel("Mean |SHAP|", fontsize=7.5, color=GRAY, labelpad=6)
    ax_bar.tick_params(labelsize=6, colors=GRAY)
    for fi in range(n):
        ax_bar.text(bar_vals[fi]+0.0004, y[fi], f"{bar_vals[fi]:.4f}",
                    va="center", fontsize=4.8, color="#7A3A3E", clip_on=True)

    # Beeswarm (bottom axis)
    sv_all = data["sv"][:, tidx]
    shap_max = max(abs(sv_all.min()), abs(sv_all.max())) * 1.22
    for fi in range(n):
        svals = sv_all[:, fi]
        fvals = data["X"].iloc[:, tidx[fi]].values
        vlo, vhi = np.percentile(fvals, [2, 98])
        if vhi <= vlo: vhi = vlo + 1e-6
        colors = SHAP_CMAP_V7(np.clip((fvals-vlo)/(vhi-vlo), 0, 1))
        yoffs = beeswarm_y(svals, nbins=80, amplitude=0.34)
        ax_left.scatter(svals, y[fi]+yoffs, c=colors, s=10, alpha=0.84, linewidth=0, zorder=5)
    ax_left.axvline(0, color=ZERO_CLR, linewidth=0.7, zorder=1)
    ax_left.set_xlim(-shap_max, shap_max)
    ax_left.set_ylim(-0.6, n-0.4)
    ax_left.set_yticks(y)
    ax_left.set_yticklabels([labels[tidx[i]] for i in range(n)], fontsize=6.3)
    ax_left.set_xlabel("SHAP value", fontsize=7.5, color=GRAY, labelpad=2)
    ax_left.spines[["top","right","left"]].set_visible(False)
    ax_left.tick_params(left=False)
    ax_left.set_title(f"{data['tl']} intrinsic SHAP", fontsize=9, fontweight="bold", color=NAVY, loc="left", pad=6)

    # ======== MAIN COLORBAR ========
    cax = fig.add_subplot(outer[0, 1])
    sm = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V7, norm=plt.Normalize(0,1)); sm.set_array([])
    cb = fig.colorbar(sm, cax=cax, orientation="vertical")
    cb.set_label("Feature value", fontsize=6.8, color=GRAY, labelpad=5, rotation=90)
    cb.ax.set_yticklabels(["Low","High"], fontsize=5.8)
    cb.outline.set_linewidth(0.4); cb.ax.tick_params(length=0)

    # ======== RIGHT: DEPENDENCE GRID ========
    right_gs = outer[0, 2].subgridspec(n_rows, n_cols, wspace=0.40, hspace=0.48)
    for di, feat_i in enumerate(dep_feat_indices):
        row, col = di // n_cols, di % n_cols
        ax = fig.add_subplot(right_gs[row, col])
        xv = data["X"].iloc[:, feat_i].values; svd = data["sv"][:, feat_i]
        lbl = labels[feat_i]
        if proba is not None:
            clrs = SHAP_CMAP_V7(np.clip(proba, 0, 1))
        else:
            vlo, vhi = np.percentile(xv, [1, 99])
            if vhi <= vlo: vhi = vlo + 1e-6
            clrs = SHAP_CMAP_V7(np.clip((xv-vlo)/(vhi-vlo), 0, 1))
        draw_dependence_panel(ax, xv, svd, clrs, lbl, proba, cbar_label, show_cbar_label=(col == n_cols-1))
        if col == 0: ax.set_ylabel("SHAP", fontsize=6.0, color=GRAY)

    fig.text(0.74, 0.975, main_title_right, fontsize=9.5, fontweight="bold", color=NAVY, ha="center")
    save_fig(fig, output_name)
    print(f"  {output_name} — done")

# ============================================================
# MAIN
# ============================================================
print("=== SHAP v7 ===\nLoading...")
data = load_shap_inputs()
order = np.argsort(data["ma"])[::-1]

# Main-text version: 2×2 dependence (4 most interpretable descriptors)
# Select: r_at mean, r_met mean, FCC prox., VEC
main_text_targets = ["atomic_radius_weighted_mean", "metallic_radius_weighted_mean",
                     "FCC_stabilizer_sum", "VEC"]
main_text_idx = []
for target in main_text_targets:
    for i, fn in enumerate(data["fn"]):
        if target in fn:
            main_text_idx.append(i)
            break
# Fallback: use top 4 if targets not uniquely found
if len(main_text_idx) < 4:
    main_text_idx = order[:4]
print(f"Main-text dependence: {[get_label(data['fn'][i]) for i in main_text_idx]}")

# Full version: 3×2 dependence (top 6)
full_idx = order[:6]

print("\n--- Main-text version (2x2) ---")
build_panel(data, main_text_idx, "shap_HV_high_advanced_intrinsic_panel_v7_maintext",
            n_cols=2, fig_width=10.8, main_title_right="SHAP dependence")

print("\n--- Full version (3x2) ---")
build_panel(data, full_idx, "shap_HV_high_advanced_intrinsic_panel_v7_full",
            n_cols=3, fig_width=12.5, main_title_right="SHAP dependence")

# Source trace
pd.DataFrame([
    {"figure":"shap_HV_high_advanced_intrinsic_panel_v7_maintext","dependence_grid":"2x2",
     "bar_xlim":"1.32x max","wspace":"0.24","colormap":"v7 cool-warm high-contrast",
     "trend":"quantile-binned median + PCHIP","point_size":10,"point_alpha":0.84,
     "per_feature_norm":"2-98% quantile clipping","retrain":"NO"},
    {"figure":"shap_HV_high_advanced_intrinsic_panel_v7_full","dependence_grid":"3x2",
     "bar_xlim":"1.32x max","wspace":"0.24","colormap":"v7 cool-warm high-contrast",
     "trend":"quantile-binned median + PCHIP","point_size":10,"point_alpha":0.84,
     "per_feature_norm":"2-98% quantile clipping","retrain":"NO"},
]).to_csv(os.path.join(OUT_DIR,"SOURCE_TRACE_MAP.csv"), index=False)
print("\n=== v7 done ===")
