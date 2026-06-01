"""
Advanced SHAP v6 — reference-style red bars + cool viridis colormap.
GridSpec layout: main colorbar spans full y-axis height.
Per-panel full-height colorbars, LOWESS transition, smart legends.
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
OUT_DIR  = os.path.join(ROOT, "manuscript/workflow_audits/_shap_visual_design_v6")
FIG_DIR  = os.path.join(ROOT, "manuscript/figures/shap_visual_design_v6")
MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR  = os.path.join(ROOT, "data/features")
os.makedirs(FIG_DIR, exist_ok=True); os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================
# V6 COLORS — reference-style red bars + cool viridis cmap
# ============================================================
BAR_COLOR   = "#D97A7A"; BAR_EDGE = "#B95D61"; BAR_ALPHA = 0.72
SHAP_CMAP_V6 = LinearSegmentedColormap.from_list("shap_cool_ref",
    ["#482878","#2D708E","#1F9E89","#A6D96A","#E8D84A"], N=256)
TREND_CLR   = "#555555"; MEDIAN_CLR = "#8A939B"; ZERO_CLR = "#D5D8DC"
NAVY        = "#1A2E3F"; GRAY = "#6C757D"; TRANS_CLR = "#C44E52"
SCAT_BASE   = "#4B7FAD"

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
# FEATURE GROUP + INTRINSIC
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
# V6 ABBREVIATED LABELS
# ============================================================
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
    s = raw.replace("_weighted_mean","").replace("_weighted_std","_std").replace("_GPa","")[:16]
    return s

# ============================================================
# DENSITY-AWARE BEESWARM (bin-stacking)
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
    """Pick corner with lowest data density."""
    corners = {"upper right":(0.75,0.75,1.0,1.0), "upper left":(0.0,0.75,0.25,1.0),
               "lower right":(0.75,0.0,1.0,0.25), "lower left":(0.0,0.0,0.25,0.25)}
    xr = xv.max()-xv.min() or 1; yr = sv.max()-sv.min() or 1
    best, best_d = "upper left", 1e9
    for loc, (x0,y0,x1,y1) in corners.items():
        mask = (xv>=xv.min()+x0*xr)&(xv<=xv.min()+x1*xr)&(sv>=sv.min()+y0*yr)&(sv<=sv.min()+y1*yr)
        d = mask.sum()
        if d < best_d: best_d = d; best = loc
    return best

# ============================================================
# LOWESS TRANSITION DETECTION
# ============================================================
def detect_transition(xv, svals):
    """Find point of maximum |slope| on LOWESS curve near SHAP=0 crossing.
    This is a descriptive marker, NOT a physical threshold."""
    oi = np.argsort(xv)
    xs, ys = xv[oi], svals[oi]
    w = max(30, len(xs)//10)
    ysm = np.convolve(ys, np.ones(w)/w, mode="same")
    dy = np.gradient(ysm)
    # Search near where SHAP crosses zero
    zero_cross = np.argmin(np.abs(ysm))
    search_win = max(20, len(xs)//6)
    lo, hi = max(0, zero_cross-search_win), min(len(xs)-1, zero_cross+search_win)
    if hi > lo:
        idx = lo + np.argmax(np.abs(dy[lo:hi]))
        return xs[idx], ysm[idx], abs(dy[idx]) > 0.001
    return None, None, False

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
    # Predicted probability for coloring dependence panels
    try:
        proba = ms.predict_proba(Xp)[:, 1]
    except:
        proba = None
    fl = list(Xe.columns); gs = [feature_group(f) for f in fl]
    im = np.array([g in INTRINSIC for g in gs])
    si = sv[:,im]; Xi = Xe.iloc[:,im]
    fi = [fl[i] for i in range(len(fl)) if im[i]]
    gi = [gs[i] for i in range(len(fl)) if im[i]]
    ma = np.abs(si).mean(axis=0)
    print(f"  {task_label}: {len(fi)} intrinsic (excl {sum(1 for g in gs if g=='context')} ctx)")
    return {"sv":si,"X":Xi,"fn":fi,"fg":gi,"ma":ma,"ev":ev,"n":len(Xi),
            "tl":task_label,"proba":proba}

# ============================================================
# PANEL V6 — GridSpec layout
# ============================================================
def make_panel_v6(data, top_n=10, n_dep=6):
    order = np.argsort(data["ma"])[::-1]
    tidx = order[:top_n]; didx = order[:n_dep]
    labels = [get_label(data["fn"][i]) for i in range(len(data["fn"]))]
    n = len(tidx)
    proba = data.get("proba")

    fig = plt.figure(figsize=(12.5, 6.6))
    outer = GridSpec(1, 3, figure=fig, width_ratios=[1.30, 0.042, 1.80], wspace=0.06,
                     left=0.04, right=0.98, top=0.94, bottom=0.08)

    # ======== LEFT PANEL ========
    ax_left = fig.add_subplot(outer[0, 0])
    ax_bar = ax_left.twiny()
    bar_vals = data["ma"][tidx]
    y = np.arange(n)

    # Bars (top axis)
    ax_bar.barh(y, bar_vals, height=0.44, color=BAR_COLOR, alpha=BAR_ALPHA,
                edgecolor=BAR_EDGE, linewidth=0.3, zorder=0)
    ax_bar.set_xlim(0, max(bar_vals)*1.22)
    ax_bar.set_xlabel("Mean |SHAP|", fontsize=7.5, color=GRAY, labelpad=6)
    ax_bar.tick_params(labelsize=6, colors=GRAY)
    for fi in range(n):
        ax_bar.text(bar_vals[fi]+0.0003, y[fi], f"{bar_vals[fi]:.4f}",
                    va="center", fontsize=4.8, color="#7A3A3E")

    # Beeswarm (bottom axis)
    sv_all = data["sv"][:, tidx]
    shap_max = max(abs(sv_all.min()), abs(sv_all.max())) * 1.22
    for fi in range(n):
        svals = sv_all[:, fi]
        fvals = data["X"].iloc[:, tidx[fi]].values
        vlo, vhi = np.percentile(fvals, [1, 99])
        if vhi <= vlo: vhi = vlo + 1e-6
        colors = SHAP_CMAP_V6(np.clip((fvals-vlo)/(vhi-vlo), 0, 1))
        yoffs = beeswarm_y(svals, nbins=80, amplitude=0.34)
        ax_left.scatter(svals, y[fi]+yoffs, c=colors, s=5.5, alpha=0.78, linewidth=0, zorder=5)
    ax_left.axvline(0, color=ZERO_CLR, linewidth=0.7, zorder=1)
    ax_left.set_xlim(-shap_max, shap_max)
    ax_left.set_ylim(-0.6, n-0.4)
    ax_left.set_yticks(y)
    ax_left.set_yticklabels([labels[tidx[i]] for i in range(n)], fontsize=6.3)
    ax_left.set_xlabel("SHAP value", fontsize=7.5, color=GRAY, labelpad=2)
    ax_left.spines[["top","right","left"]].set_visible(False)
    ax_left.tick_params(left=False)
    ax_left.set_title(f"{data['tl']} intrinsic SHAP", fontsize=9, fontweight="bold", color=NAVY, loc="left", pad=6)

    # ======== MAIN COLORBAR (full y-height) ========
    cax = fig.add_subplot(outer[0, 1])
    sm = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V6, norm=plt.Normalize(0,1)); sm.set_array([])
    cb = fig.colorbar(sm, cax=cax, orientation="vertical")
    cb.set_label("Feature value", fontsize=6.8, color=GRAY, labelpad=5, rotation=90)
    cb.ax.set_yticklabels(["Low","High"], fontsize=5.8)
    cb.outline.set_linewidth(0.4); cb.ax.tick_params(length=0)

    # ======== RIGHT: DEPENDENCE GRID ========
    right_gs = outer[0, 2].subgridspec(2, 3, wspace=0.38, hspace=0.46)
    for di, feat_i in enumerate(didx):
        row, col = di // 3, di % 3
        ax = fig.add_subplot(right_gs[row, col])
        xv = data["X"].iloc[:, feat_i].values
        svd = data["sv"][:, feat_i]
        lbl = labels[feat_i]

        # Color by P(HV-high) if available, else feature value
        if proba is not None:
            clrs = SHAP_CMAP_V6(np.clip(proba, 0, 1))
            cbar_label = "P(HV-high)"
        else:
            vlo, vhi = np.percentile(xv, [1, 99])
            if vhi <= vlo: vhi = vlo + 1e-6
            clrs = SHAP_CMAP_V6(np.clip((xv-vlo)/(vhi-vlo), 0, 1))
            cbar_label = "Feature value"

        ax.scatter(xv, svd, c=clrs, s=6, alpha=0.60, linewidth=0, rasterized=True, zorder=2)
        ax.axhline(0, color=ZERO_CLR, linewidth=0.7, zorder=1)
        med = np.median(xv)
        ax.axvline(med, color=MEDIAN_CLR, linewidth=0.7, linestyle="--", alpha=0.75, zorder=1)

        # LOWESS trend
        if len(xv) > 50:
            oi = np.argsort(xv)
            try:
                from scipy.ndimage import gaussian_filter1d
                ys = gaussian_filter1d(svd[oi], sigma=30)
            except:
                w = max(50, len(xv)//12)
                ys = np.convolve(svd[oi], np.ones(w)/w, mode="same")
            ax.plot(xv[oi], ys, color=TREND_CLR, linewidth=1.2, alpha=0.90, zorder=3)

        # Transition detection
        tx, ty, has_trans = detect_transition(xv, svd)
        if has_trans and tx is not None:
            ax.axvline(tx, color=TRANS_CLR, linewidth=0.8, linestyle="dotted", alpha=0.75, zorder=1)

        ax.set_xlabel(lbl, fontsize=6.0, color=NAVY, labelpad=1)
        if col == 0: ax.set_ylabel("SHAP", fontsize=6.0, color=GRAY)
        ax.spines[["top","right"]].set_visible(False)
        ax.tick_params(labelsize=5.0)

        # Per-panel full-height colorbar via make_axes_locatable
        divider = make_axes_locatable(ax)
        pcax = divider.append_axes("right", size="5%", pad=0.06)
        sm2 = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V6, norm=plt.Normalize(0,1)); sm2.set_array([])
        pcb = fig.colorbar(sm2, cax=pcax)
        pcb.outline.set_linewidth(0.3)
        if col == 2:
            pcb.set_label(cbar_label, fontsize=4.8, color=GRAY, labelpad=2, rotation=90)
        pcb.ax.tick_params(labelsize=4)
        # Show 0 and 1 ticks only
        pcb.set_ticks([0, 1])

        # Legend with numeric median
        loc = smart_legend_loc(xv, svd)
        h_items = [Line2D([0],[0],color=TREND_CLR,lw=1.2,label="Trend fit")]
        if has_trans and tx is not None:
            h_items.append(Line2D([0],[0],color=TRANS_CLR,lw=0.8,ls="dotted",label=f"Trans: {tx:.2f}"))
        h_items.append(Line2D([0],[0],color=MEDIAN_CLR,lw=0.7,ls="--",label=f"Median: {med:.2f}"))
        ax.legend(handles=h_items, fontsize=4.5, loc=loc, framealpha=0.60, edgecolor="none")

    fig.text(0.74, 0.975, "SHAP dependence", fontsize=9.5, fontweight="bold", color=NAVY, ha="center")
    save_fig(fig, "shap_HV_high_advanced_intrinsic_panel_v6")
    print("  Panel v6 — done")

# ============================================================
# DEPENDENCE GRID V6 (standalone)
# ============================================================
def make_grid_v6(data, top_n=10, n_panels=6):
    order = np.argsort(data["ma"])[::-1]; didx = order[:n_panels]
    labels = [get_label(data["fn"][i]) for i in range(len(data["fn"]))]
    proba = data.get("proba")
    fig, axes = plt.subplots(2, 3, figsize=(9.5, 5.8))
    axes = axes.flatten()
    cbar_label = "P(HV-high)" if proba is not None else "Feature value"
    for di, feat_i in enumerate(didx):
        ax = axes[di]
        xv = data["X"].iloc[:, feat_i].values; svd = data["sv"][:, feat_i]
        lbl = labels[feat_i]
        if proba is not None:
            clrs = SHAP_CMAP_V6(np.clip(proba, 0, 1))
        else:
            vlo, vhi = np.percentile(xv, [1, 99])
            if vhi <= vlo: vhi = vlo + 1e-6
            clrs = SHAP_CMAP_V6(np.clip((xv-vlo)/(vhi-vlo), 0, 1))
        ax.scatter(xv, svd, c=clrs, s=7, alpha=0.55, linewidth=0, rasterized=True)
        ax.axhline(0, color=ZERO_CLR, linewidth=0.7)
        med = np.median(xv); ax.axvline(med, color=MEDIAN_CLR, linewidth=0.7, linestyle="--", alpha=0.75)
        if len(xv) > 50:
            oi = np.argsort(xv)
            try:
                from scipy.ndimage import gaussian_filter1d
                ys = gaussian_filter1d(svd[oi], sigma=30)
            except:
                w = max(50, len(xv)//12); ys = np.convolve(svd[oi], np.ones(w)/w, mode="same")
            ax.plot(xv[oi], ys, color=TREND_CLR, linewidth=1.3, alpha=0.90)
        tx, ty, has_trans = detect_transition(xv, svd)
        if has_trans and tx is not None:
            ax.axvline(tx, color=TRANS_CLR, linewidth=0.8, linestyle="dotted", alpha=0.75)
        ax.set_xlabel(lbl, fontsize=6.5, color=NAVY)
        if di % 3 == 0: ax.set_ylabel("SHAP value", fontsize=7, color=GRAY)
        ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=5.5)
        # Per-panel colorbar
        divider = make_axes_locatable(ax)
        pcax = divider.append_axes("right", size="5%", pad=0.06)
        sm2 = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V6, norm=plt.Normalize(0,1)); sm2.set_array([])
        pcb = fig.colorbar(sm2, cax=pcax)
        pcb.outline.set_linewidth(0.3); pcb.set_ticks([0,1])
        if di % 3 == 2: pcb.set_label(cbar_label, fontsize=5.5, color=GRAY, labelpad=3, rotation=90)
        pcb.ax.tick_params(labelsize=4.5)
        # Legend
        loc = smart_legend_loc(xv, svd)
        hh = [Line2D([0],[0],color=TREND_CLR,lw=1.3,label="Trend fit")]
        if has_trans and tx is not None:
            hh.append(Line2D([0],[0],color=TRANS_CLR,lw=0.8,ls="dotted",label=f"Trans: {tx:.2f}"))
        hh.append(Line2D([0],[0],color=MEDIAN_CLR,lw=0.7,ls="--",label=f"Median: {med:.2f}"))
        ax.legend(handles=hh, fontsize=5.0, loc=loc, framealpha=0.60, edgecolor="none")
    for di in range(n_panels, len(axes)): axes[di].set_visible(False)
    fig.suptitle("HV-high intrinsic descriptor SHAP dependence", fontsize=9.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, "shap_HV_high_intrinsic_dependence_grid_v6")
    print("  Grid v6 — done")

# ============================================================
# MAIN
# ============================================================
print("=== SHAP v6 ===\nLoading...")
data = load_shap_inputs()
print("Predicted probability available:", data.get("proba") is not None)
print("\nPanel v6..."); make_panel_v6(data)
print("\nGrid v6..."); make_grid_v6(data)

pd.DataFrame([
    {"figure":"shap_HV_high_advanced_intrinsic_panel_v6","bar_color":BAR_COLOR,
     "cmap":"shap_cool_ref (viridis-like)","main_cbar":"GridSpec full-y-height",
     "per_panel_cbar":"make_axes_locatable full-height","transition":"LOWESS slope detection",
     "legend":"smart location + numeric median","labels":"v6 abbreviated","retrain":"NO"},
    {"figure":"shap_HV_high_intrinsic_dependence_grid_v6","bar_color":"N/A","cmap":"shap_cool_ref",
     "main_cbar":"N/A","per_panel_cbar":"make_axes_locatable full-height",
     "transition":"LOWESS slope detection","legend":"smart location + numeric median",
     "labels":"v6 abbreviated","retrain":"NO"},
]).to_csv(os.path.join(OUT_DIR,"SOURCE_TRACE_MAP.csv"), index=False)
print("\n=== v6 done ===")
