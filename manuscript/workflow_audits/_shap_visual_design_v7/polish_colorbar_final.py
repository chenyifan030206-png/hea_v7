"""
Final colorbar polish — only two changes from v7:
1. Colorbar shifted slightly LEFT (wspace reduced, colorbar ratio widened)
2. Low/High strictly aligned to colorbar endpoints (ticks=[0,1])
All other code identical to v7 build_panel.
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
FIG_DIR  = os.path.join(ROOT, "manuscript/figures/shap_visual_design_v7")
MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR  = os.path.join(ROOT, "data/features")
os.makedirs(FIG_DIR, exist_ok=True)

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

def smart_legend_loc(xv, sv):
    xr = xv.max()-xv.min() or 1; yr = sv.max()-sv.min() or 1
    corners = {"upper right":(0.75,0.75,1.0,1.0),"upper left":(0.0,0.75,0.25,1.0),
               "lower right":(0.75,0.0,1.0,0.25),"lower left":(0.0,0.0,0.25,0.25)}
    best, best_d = "upper left", 1e9
    for loc, (x0,y0,x1,y1) in corners.items():
        d = ((xv>=xv.min()+x0*xr)&(xv<=xv.min()+x1*xr)&(sv>=sv.min()+y0*yr)&(sv<=sv.min()+y1*yr)).sum()
        if d < best_d: best_d = d; best = loc
    return best

def smooth_trend(xv, svals, n_bins=20):
    if len(xv) < n_bins * 3: return None, None
    try:
        from scipy.interpolate import PchipInterpolator
    except ImportError:
        return None, None
    xlo, xhi = np.percentile(xv, [1, 99])
    mask = (xv >= xlo) & (xv <= xhi)
    xc, sc = xv[mask], svals[mask]
    if len(xc) < n_bins * 2: return None, None
    q_edges = np.linspace(0, 100, n_bins+1)
    bin_med_x, bin_med_s = [], []
    for i in range(n_bins):
        lo, hi = np.percentile(xc, [q_edges[i], q_edges[i+1]])
        bm = (xc >= lo) & (xc < hi) if i < n_bins-1 else (xc >= lo) & (xc <= hi)
        if bm.sum() >= 3:
            bin_med_x.append(np.median(xc[bm])); bin_med_s.append(np.median(sc[bm]))
    if len(bin_med_x) < 5: return None, None
    bin_med_x = np.array(bin_med_x); bin_med_s = np.array(bin_med_s)
    order = np.argsort(bin_med_x); bx, bs = bin_med_x[order], bin_med_s[order]
    try:
        pchip = PchipInterpolator(bx, bs)
        xs = np.linspace(bx[0], bx[-1], 200); ys = pchip(xs)
        return xs, ys
    except:
        return None, None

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

def draw_dependence_panel(ax, xv, svd, clrs, lbl, proba, cbar_label, show_cbar_label):
    ax.scatter(xv, svd, c=clrs, s=5, alpha=0.62, linewidth=0, rasterized=True, zorder=2)
    ax.axhline(0, color=ZERO_CLR, linewidth=0.7, zorder=1)
    med = np.median(xv)
    ax.axvline(med, color=MEDIAN_CLR, linewidth=0.7, linestyle="--", alpha=0.75, zorder=1)
    xs, ys = smooth_trend(xv, svd, n_bins=20)
    if xs is not None:
        ax.plot(xs, ys, color=TREND_CLR, linewidth=1.2, alpha=0.90, zorder=3)
    tx, ty, has_trans = detect_transition(xv, svd)
    if has_trans and tx is not None:
        ax.axvline(tx, color=TRANS_CLR, linewidth=0.8, linestyle="dotted", alpha=0.75, zorder=1)
    ax.set_xlabel(lbl, fontsize=6.0, color=NAVY, labelpad=1)
    ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=5.0)
    divider = make_axes_locatable(ax)
    pcax = divider.append_axes("right", size="5%", pad=0.06)
    sm2 = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V7, norm=plt.Normalize(0,1)); sm2.set_array([])
    pcb = plt.colorbar(sm2, cax=pcax)
    pcb.outline.set_linewidth(0.3); pcb.set_ticks([0,1]); pcb.ax.tick_params(labelsize=4)
    if show_cbar_label: pcb.set_label(cbar_label, fontsize=4.8, color=GRAY, labelpad=2, rotation=90)
    loc = smart_legend_loc(xv, svd)
    hh = [Line2D([0],[0],color=TREND_CLR,lw=1.2,label="Trend fit")]
    if has_trans and tx is not None:
        hh.append(Line2D([0],[0],color=TRANS_CLR,lw=0.8,ls="dotted",label=f"Trans: {tx:.2f}"))
    hh.append(Line2D([0],[0],color=MEDIAN_CLR,lw=0.7,ls="--",label=f"Median: {med:.2f}"))
    ax.legend(handles=hh, fontsize=4.5, loc=loc, framealpha=0.60, edgecolor="none")
    return ax

# ============================================================
# MAIN
# ============================================================
print("=== Final colorbar polish ===\nLoading...")
data = load_shap_inputs()
order = np.argsort(data["ma"])[::-1]
tidx = order[:10]; n = len(tidx)
labels = [get_label(data["fn"][i]) for i in range(len(data["fn"]))]
proba = data.get("proba")
cbar_label = "P(HV-high)" if proba is not None else "Feature value"

# Select main-text dependence features
main_text_targets = ["atomic_radius_weighted_mean","metallic_radius_weighted_mean",
                     "FCC_stabilizer_sum","VEC"]
main_text_idx = []
for target in main_text_targets:
    for i, fn in enumerate(data["fn"]):
        if target in fn: main_text_idx.append(i); break
if len(main_text_idx) < 4: main_text_idx = order[:4]
print(f"Dependence: {[get_label(data['fn'][i]) for i in main_text_idx]}")

# ======== FIGURE — GridSpec for left + right panels only ========
fig = plt.figure(figsize=(10.8, 6.6))
# Two-column GridSpec: left panel + right panel. Colorbar placed via add_axes() between them.
outer = GridSpec(1, 2, figure=fig, width_ratios=[1.30, 1.85],
                 wspace=0.28, left=0.04, right=0.98, top=0.94, bottom=0.08)

# LEFT PANEL (identical to v7)
ax_left = fig.add_subplot(outer[0, 0])
ax_bar = ax_left.twiny()
bar_vals = data["ma"][tidx]; y = np.arange(n)
bar_xmax = max(bar_vals) * 1.32
ax_bar.barh(y, bar_vals, height=0.44, color=BAR_COLOR, alpha=BAR_ALPHA,
            edgecolor=BAR_EDGE, linewidth=0.3, zorder=0)
ax_bar.set_xlim(0, bar_xmax)
ax_bar.set_xlabel("Mean |SHAP|", fontsize=7.5, color=GRAY, labelpad=6)
ax_bar.tick_params(labelsize=6, colors=GRAY)
for fi in range(n):
    ax_bar.text(bar_vals[fi]+0.0004, y[fi], f"{bar_vals[fi]:.4f}",
                va="center", fontsize=4.8, color="#7A3A3E", clip_on=True)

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

# ======== MAIN COLORBAR — positioned precisely with add_axes() ========
# Get left panel right edge — get_position works without draw() in Agg backend
left_pos = ax_left.get_position()
right_panel_pos = outer[0, 1].get_position(fig)

# Position colorbar: close to left panel's right edge, with small gutter
cbar_gutter = 0.008   # ~0.9% figure width — tight but safe gap
cbar_width  = 0.016   # wider than v7's 0.048 ratio (~0.014 actual)
cbar_x0 = left_pos.x1 + cbar_gutter
cbar_y0 = left_pos.y0
cbar_height = left_pos.y1 - left_pos.y0

# Safety check: ensure colorbar doesn't overlap right panel
right_x0 = right_panel_pos.x0
if cbar_x0 + cbar_width > right_x0 - 0.01:
    cbar_width = right_x0 - cbar_x0 - 0.01

cax = fig.add_axes([cbar_x0, cbar_y0, cbar_width, cbar_height])
sm = plt.cm.ScalarMappable(cmap=SHAP_CMAP_V7, norm=plt.Normalize(0,1)); sm.set_array([])
cb = fig.colorbar(sm, cax=cax, orientation="vertical")
cb.set_label("Feature value", fontsize=6.8, color=GRAY, labelpad=5, rotation=90)
cb.set_ticks([0.0, 1.0])
cb.set_ticklabels(["Low", "High"])
cb.ax.tick_params(labelsize=5.8)
cb.outline.set_linewidth(0.4)

# ======== RIGHT: DEPENDENCE GRID (2x2, identical to v7) ========
right_gs = outer[0, 1].subgridspec(2, 2, wspace=0.40, hspace=0.48)
for di, feat_i in enumerate(main_text_idx):
    row, col = di // 2, di % 2
    ax = fig.add_subplot(right_gs[row, col])
    xv = data["X"].iloc[:, feat_i].values; svd = data["sv"][:, feat_i]
    lbl = labels[feat_i]
    if proba is not None:
        clrs = SHAP_CMAP_V7(np.clip(proba, 0, 1))
    else:
        vlo, vhi = np.percentile(xv, [1, 99])
        if vhi <= vlo: vhi = vlo + 1e-6
        clrs = SHAP_CMAP_V7(np.clip((xv-vlo)/(vhi-vlo), 0, 1))
    draw_dependence_panel(ax, xv, svd, clrs, lbl, proba, cbar_label, show_cbar_label=(col == 1))
    if col == 0: ax.set_ylabel("SHAP", fontsize=6.0, color=GRAY)

fig.text(0.74, 0.975, "SHAP dependence", fontsize=9.5, fontweight="bold", color=NAVY, ha="center")

# Save
for fmt, dpi_val in [("svg",300),("pdf",300),("png",1200)]:
    suf = "_1200dpi" if fmt=="png" else ""
    fig.savefig(os.path.join(FIG_DIR, f"shap_HV_high_advanced_intrinsic_panel_final_refined{suf}.{fmt}"),
                dpi=dpi_val, bbox_inches="tight", facecolor="white", edgecolor="none")
plt.close(fig)
print("  shap_HV_high_advanced_intrinsic_panel_final_polish — done")
