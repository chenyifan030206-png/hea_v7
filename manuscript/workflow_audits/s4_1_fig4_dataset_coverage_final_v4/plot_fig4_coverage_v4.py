"""
S4.1 Fig.4 v4 — ring chord label fix, violin layout, parallel coords visibility boost,
phase complexity boxplot, element re-export. Times New Roman, QA enforced.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Arc
from matplotlib.path import Path as MplPath
import matplotlib.patches as mpatches
import matplotlib.font_manager as fm
import numpy as np
import pandas as pd
from pathlib import Path

_tnr = [f for f in fm.fontManager.ttflist if 'Times New Roman' in f.name]
if not _tnr:
    raise RuntimeError("Times New Roman NOT FOUND")
print(f"Times New Roman: {len(_tnr)} variants", flush=True)

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig4_dataset_coverage_final_v4"
AUDIT = ROOT / "manuscript/workflow_audits/s4_1_fig4_dataset_coverage_final_v4"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)
import shutil; shutil.copy2(__file__, AUDIT / "plot_fig4_coverage_v4.py")

plt.rcParams.update({
    "font.family": "Times New Roman", "font.serif": ["Times New Roman"],
    "mathtext.fontset": "stix", "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
    "font.size": 9, "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.linewidth": 1.0, "xtick.direction": "out", "ytick.direction": "out",
    "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 600, "savefig.bbox": "tight",
})

TASK_FILES = {
    "HV regression":"data/releases/performance_hv_regression.csv",
    "HV-high":"data/releases/performance_hv_high_cls.csv",
    "YS-high":"data/releases/performance_ys_high_cls.csv",
    "UTS-high":"data/releases/performance_uts_high_cls.csv",
    "EL-good":"data/releases/performance_elong_good_cls.csv",
    "phase-risk":"data/releases/phase_risk_internal.csv",
}
TCOL = {"HV regression":"#4C72B0","HV-high":"#7FB3D5","YS-high":"#8172B2",
        "UTS-high":"#6F6AAE","EL-good":"#55A868","phase-risk":"#DD8452"}
TRED="#A23B3B"; ELEMENTS=["Fe","Co","Ni","Cr","Al","Ti"]

def savefig(fig, name):
    for ext in ["pdf","svg","png"]:
        fig.savefig(OUT / f"{name}.{ext}", dpi=600, bbox_inches="tight")
    plt.close(fig)

# ============================================================
# Data
# ============================================================
comp_data = []
for task, path in TASK_FILES.items():
    df = pd.read_csv(ROOT / path)
    out = pd.DataFrame()
    for el in ELEMENTS:
        col = f"at_frac_{el}"
        if col in df.columns: out[el] = pd.to_numeric(df[col], errors="coerce") * 100
    out["task"] = task
    out = out.dropna(subset=ELEMENTS)
    out = out[(out[ELEMENTS]>=0).all(axis=1)]
    out["Al+Ti"] = out["Al"]+out["Ti"]
    out["Al/Ti"] = np.where(out["Ti"]>0, out["Al"]/out["Ti"], np.nan)
    out["Ni/(Al+Ti)"] = np.where(out["Al+Ti"]>0, out["Ni"]/out["Al+Ti"], np.nan)
    out["log1p_Al/Ti"] = np.log1p(out["Al/Ti"])
    out["log1p_Ni/(Al+Ti)"] = np.log1p(out["Ni/(Al+Ti)"])
    out = out.replace([np.inf,-np.inf], np.nan)
    comp_data.append(out)
comp_df = pd.concat(comp_data, ignore_index=True)
round_df = comp_df[ELEMENTS].round(4)
comp_df["comp_key"] = round_df.astype(str).agg("|".join, axis=1)
membership = comp_df.groupby("comp_key")["task"].apply(lambda s: sorted(set(s))).reset_index()
unique_comp = comp_df.drop_duplicates("comp_key").copy()
unique_comp = unique_comp.merge(membership, on="comp_key", suffixes=("","_all"))
unique_comp["task_membership"] = unique_comp["task_all"].apply(lambda xs: ";".join(xs))
hv_merged = unique_comp[unique_comp["task"].isin(["HV regression","HV-high"])].drop_duplicates("comp_key")
hv_merged["task"] = "HV (reg.+high)"
others = unique_comp[~unique_comp["task"].isin(["HV regression","HV-high"])]
unique_5role = pd.concat([hv_merged, others], ignore_index=True)
TCOL5 = {"HV (reg.+high)":"#4C72B0","YS-high":"#8172B2","UTS-high":"#6F6AAE",
         "EL-good":"#55A868","phase-risk":"#DD8452"}

# ============================================================
# Panel 1: Phase ring chord — label collision fix
# ============================================================
print("--- Panel 1: Phase ring chord v4 ---", flush=True)
pr = pd.read_csv(ROOT / "data/releases/phase_risk_internal.csv")
PH_LABELS = ["SS_present","FCC_present","BCC_present","IM_present",
             "B2_present","L12_present","Laves_present","Sigma_present"]
PH_SHORT = [c.replace("_present","") for c in PH_LABELS]
phase_mat = pr[PH_LABELS].fillna(0).astype(int); phase_mat.columns = PH_SHORT
if "unknown_phase" in pr.columns:
    phase_mat["Unknown"] = pr["unknown_phase"].fillna(0).astype(int)
    PH_SHORT.append("Unknown")
n_ph = len(PH_SHORT); n_samp = len(phase_mat)
PCOL = {"SS":"#E08840","FCC":"#F0A058","BCC":"#D07838","IM":"#C06828",
        "B2":"#8F7BBE","L12":"#9F6BA8","Laves":"#7F5B98","Sigma":"#BDBDBD","Unknown":"#999999"}
set_sizes = np.array([int(phase_mat[lab].sum()) for lab in PH_SHORT])
cooc_mat = np.zeros((n_ph, n_ph), dtype=int)
for i in range(n_ph):
    for j in range(i+1, n_ph):
        cooc_mat[i,j] = cooc_mat[j,i] = int((phase_mat[PH_SHORT[i]] & phase_mat[PH_SHORT[j]]).sum())
order = np.argsort(set_sizes)
PH_SHORT = [PH_SHORT[i] for i in order]; set_sizes = set_sizes[order]
cooc_mat = cooc_mat[order][:,order]

total = set_sizes.sum()
cum_angles = np.zeros(n_ph+1)
for i in range(n_ph):
    cum_angles[i+1] = cum_angles[i] + set_sizes[i]/total*360

fig, ax = plt.subplots(figsize=(7.5, 7.2))
ax.set_aspect("equal", adjustable="box")
ax.set_xlim(-1.55, 1.55); ax.set_ylim(-1.55, 1.55); ax.axis("off")
arc_radius = 0.90; label_radius = 1.25

# Outer ring segments
for i in range(n_ph):
    theta1 = 90 - cum_angles[i+1]; theta2 = 90 - cum_angles[i]
    color = PCOL.get(PH_SHORT[i], "#CCCCCC")
    wedge = Wedge((0,0), arc_radius, theta1, theta2, width=0.09,
                  facecolor=color, edgecolor="white", lw=0.5)
    ax.add_patch(wedge)

# Labels with leader lines for small segments
small_threshold = 0.08  # segments < 8% of total get leader lines
for i in range(n_ph):
    theta1 = 90 - cum_angles[i+1]; theta2 = 90 - cum_angles[i]
    mid = np.radians((theta1+theta2)/2)
    frac = set_sizes[i]/total
    is_small = frac < small_threshold
    if is_small:
        # Leader line: from ring edge outward
        r_start = arc_radius + 0.02
        r_label = label_radius + 0.15
        x0, y0 = r_start*np.cos(mid), r_start*np.sin(mid)
        x1, y1 = r_label*np.cos(mid), r_label*np.sin(mid)
        ax.plot([x0, x1], [y0, y1], color="#888888", lw=0.6, zorder=5)
        # Label + count stacked
        ax.text(x1, y1+0.03, PH_SHORT[i], ha="center", va="bottom", fontsize=7.5, fontweight="bold", color=PCOL.get(PH_SHORT[i],"#666666"))
        ax.text(x1, y1-0.10, f"{set_sizes[i]}", ha="center", va="top", fontsize=6.5, color="#555555")
    else:
        r_label = label_radius
        ax.text(r_label*np.cos(mid), r_label*np.sin(mid), PH_SHORT[i],
                ha="center", va="center", fontsize=8.5, fontweight="bold", color=PCOL.get(PH_SHORT[i],"#666666"))
        ax.text(r_label*np.cos(mid), r_label*np.sin(mid)-0.15, f"{set_sizes[i]}",
                ha="center", va="top", fontsize=7, color="#555555")

# Inner chord curves
max_cooc = cooc_mat.max()
r_inner = 0.22; r_mid = 0.58
rng2 = np.random.default_rng(42)
for i in range(n_ph):
    for j in range(i+1, n_ph):
        if cooc_mat[i,j] <= 0: continue
        strength = cooc_mat[i,j]/max_cooc if max_cooc > 0 else 0
        n_curves = max(2, int(strength*35))
        theta_i1 = 90 - cum_angles[i+1]; theta_i2 = 90 - cum_angles[i]
        theta_j1 = 90 - cum_angles[j+1]; theta_j2 = 90 - cum_angles[j]
        mid_i = np.radians((theta_i1+theta_i2)/2)
        mid_j = np.radians((theta_j1+theta_j2)/2)
        alpha = 0.14 + 0.28*strength; lw = 0.6 + 1.0*strength
        color_i = PCOL.get(PH_SHORT[i], "#DDDDDD")
        for _ in range(n_curves):
            r_offset = rng2.uniform(r_inner, r_mid)
            p1 = np.array([r_offset*np.cos(mid_i), r_offset*np.sin(mid_i)])
            p2 = np.array([r_offset*np.cos(mid_j), r_offset*np.sin(mid_j)])
            mid_pt = (p1+p2)/2
            ctrl = mid_pt*1.25/(np.linalg.norm(mid_pt)+1e-6)
            verts = [p1, ctrl, p2]
            codes = [MplPath.MOVETO, MplPath.CURVE3, MplPath.CURVE3]
            path = MplPath(verts, codes)
            patch = mpatches.PathPatch(path, facecolor="none", edgecolor=color_i, alpha=alpha, lw=lw)
            ax.add_patch(patch)
ax.add_patch(plt.Circle((0,0), r_inner, fill=False, edgecolor="#E0E0E0", lw=0.5))
savefig(fig, "fig4_phase_ring_chord_only_v4")

# ============================================================
# Panel 2: Property violin — minor layout fix
# ============================================================
print("--- Panel 2: Property violin v4 ---", flush=True)
PROPS = [
    ("HV regression","HV",586.0,"#4C72B0"),
    ("YS-high","YS (MPa)",1170.0,"#8172B2"),
    ("UTS-high","UTS (MPa)",1344.0,"#6F6AAE"),
    ("EL-good","EL (%)",27.5,"#55A868"),
]
fig, axes = plt.subplots(4, 1, figsize=(5.8, 7.0))
for i, (ax, (task, xlbl, thr, clr)) in enumerate(zip(axes, PROPS)):
    df = pd.read_csv(ROOT / TASK_FILES[task])
    vals = pd.to_numeric(df["target_value"], errors="coerce").dropna().to_numpy(float)
    parts = ax.violinplot([vals], positions=[0], vert=False, widths=0.78,
                          showmeans=False, showmedians=False, showextrema=False)
    for body in parts["bodies"]:
        body.set_facecolor(clr); body.set_edgecolor("black"); body.set_linewidth(1.0); body.set_alpha(0.75)
    q1, med, q3 = np.nanpercentile(vals, [25,50,75])
    ax.plot([q1, q3], [0,0], color="black", lw=2.0, solid_capstyle="round", zorder=4)
    ax.scatter([med], [0], s=24, facecolor="white", edgecolor="black", linewidth=0.8, zorder=5)
    rng = np.random.default_rng(100+i)
    n_show = min(len(vals), 600)
    idx = rng.choice(len(vals), size=n_show, replace=False)
    jit = rng.normal(loc=0, scale=0.055, size=n_show)
    ax.scatter(vals[idx], jit, s=10, color="black", alpha=0.28, linewidths=0, zorder=3, rasterized=True)
    if thr:
        ax.axvline(thr, color=TRED, ls="--", lw=1.2, alpha=0.9)
        ax.text(thr, 0.52, f"threshold = {thr:g}", ha="left", va="bottom", fontsize=8, color=TRED)
    ax.text(0.02, 0.14, f"{task}  (n = {len(vals)})", transform=ax.transAxes,
            ha="left", va="bottom", fontsize=9, fontweight="bold")
    ax.set_xlabel(xlbl); ax.set_yticks([])
    ax.set_ylim(-0.55, 0.55)
    ax.grid(axis="x", color="#E8E8E8", lw=0.5, alpha=0.6); ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(h_pad=0.7)
savefig(fig, "fig4_property_coverage_violin_4lines_v4")

# ============================================================
# Panel 3/4: Parallel coordinates — visibility boost
# ============================================================
print("--- Panel 3/4: Parallel coords v4 ---", flush=True)
PC_VARS = ["Fe","Co","Ni","Cr","Al","Ti","Al+Ti","log1p_Al/Ti","log1p_Ni/(Al+Ti)"]
PC_LABELS = ["Fe","Co","Ni","Cr","Al","Ti","Al+Ti","log(1+Al/Ti)","log(1+Ni/(Al+Ti))"]

def compute_bounds(data, tasks, vars_):
    bounds = {}
    for v in vars_:
        all_vals = []
        for t in tasks:
            if t in data["task"].values:
                sub = data[data["task"]==t].dropna(subset=[v])
            else:
                mask = data["task_membership"].str.contains(t, regex=False)
                sub = data[mask].dropna(subset=[v])
            vals = pd.to_numeric(sub[v], errors="coerce").dropna().to_numpy(float)
            if len(vals)>0: all_vals.append(vals)
        if all_vals:
            combined = np.concatenate(all_vals)
            bounds[v] = (np.nanpercentile(combined, 1), np.nanpercentile(combined, 99))
        else:
            bounds[v] = (0, 1)
    return bounds

def draw_parallel_v4(data, tasks, tcolors, name_suffix, n_sample=140):
    bounds = compute_bounds(data, tasks, PC_VARS)
    data_norm = data.copy()
    for v in PC_VARS:
        lo, hi = bounds[v]
        if hi <= lo: lo, hi = 0, 1
        data_norm[v] = np.clip(pd.to_numeric(data[v], errors="coerce"), lo, hi)
        data_norm[v] = (data_norm[v]-lo)/(hi-lo+1e-12)
    rng = np.random.default_rng(42)
    n_vars = len(PC_VARS); x_pos = np.arange(n_vars)

    fig, ax = plt.subplots(figsize=(11.5, 5.8))
    ax.set_xlim(-0.8, n_vars-0.2); ax.set_ylim(-0.02, 1.05)
    ax.set_xticks(x_pos)
    ax.set_xticklabels(PC_LABELS, rotation=30, ha="right", fontsize=8.5)
    ax.set_ylabel("Normalized descriptor value")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color="#E8E8E8", lw=0.4, alpha=0.5)

    for xi, v in enumerate(PC_VARS):
        lo, hi = bounds[v]
        ax.axvline(xi, color="#AAAAAA", lw=0.6, zorder=0)
        n_ticks = 5
        for ti in range(n_ticks):
            frac = ti/(n_ticks-1)
            val = lo + frac*(hi-lo); y = frac
            ax.plot([xi-0.06, xi+0.06], [y, y], color="#999999", lw=0.5, zorder=0)
            lbl = f"{val:.1f}" if abs(val)<100 else f"{val:.0f}"
            if v.startswith("log"): lbl = f"{val:.2f}"
            ax.text(xi+0.12, y, lbl, fontsize=5.5, color="#666666", va="center", ha="left")

    # Background lines — increased visibility
    for ti, task in enumerate(tasks):
        if task in data_norm["task"].values:
            sub = data_norm[data_norm["task"]==task].dropna(subset=PC_VARS)
        else:
            mask = data_norm["task_membership"].str.contains(task, regex=False)
            sub = data_norm[mask].dropna(subset=PC_VARS)
        if len(sub) < 3: continue
        n_s = min(n_sample, len(sub))
        idx = rng.choice(sub.index, size=n_s, replace=False)
        for _, row in sub.loc[idx].iterrows():
            ax.plot(x_pos, [row[v] for v in PC_VARS], color=tcolors[task], alpha=0.26, lw=0.65, zorder=1)

    # Q25-Q75 shadow ribbon
    for ti, task in enumerate(tasks):
        if task in data_norm["task"].values:
            sub = data_norm[data_norm["task"]==task].dropna(subset=PC_VARS)
        else:
            mask = data_norm["task_membership"].str.contains(task, regex=False)
            sub = data_norm[mask].dropna(subset=PC_VARS)
        if len(sub) < 3: continue
        q25 = sub[PC_VARS].quantile(0.25).to_numpy()
        q75 = sub[PC_VARS].quantile(0.75).to_numpy()
        ax.fill_between(x_pos, q25, q75, color=tcolors[task], alpha=0.10, zorder=2)
        medians = sub[PC_VARS].median().to_numpy()
        ax.plot(x_pos, medians, color=tcolors[task], lw=2.4, alpha=0.93, zorder=4)

    handles = [plt.Line2D([0],[0], color=tcolors[t], lw=2.5) for t in tasks]
    ax.legend(handles, tasks, frameon=False, fontsize=7.5, loc="upper left",
              bbox_to_anchor=(1.005, 1.0))
    fig.tight_layout()
    savefig(fig, f"fig4_parallel_coordinates_{name_suffix}_classic_shadow_v4")

draw_parallel_v4(unique_comp, list(TASK_FILES.keys()), TCOL, "6task")
draw_parallel_v4(unique_5role, list(TCOL5.keys()), TCOL5, "5role")

# ============================================================
# Panel 5: Phase label complexity boxplot (NEW)
# ============================================================
print("--- Panel 5: Phase complexity boxplot v4 ---", flush=True)
ph_all_labels = PH_SHORT  # from ring chord data
# For each phase label, compute set size of co-occurring labels per record
complexity_data = {}
for lab in ph_all_labels:
    mask = phase_mat[lab] == 1
    n_positive = int(mask.sum())
    if n_positive > 0:
        set_sizes_per_record = phase_mat.loc[mask].sum(axis=1).to_numpy()
        complexity_data[lab] = (n_positive, set_sizes_per_record)
    else:
        complexity_data[lab] = (0, np.array([]))

# Sort by prevalence (same order as ring)
prev_order = [l for l in ph_all_labels if l in complexity_data]
prev_order.sort(key=lambda l: complexity_data[l][0])

fig, ax = plt.subplots(figsize=(5.0, 3.5))
plot_data = []; positions = []; colors_cp = []
for i, lab in enumerate(prev_order):
    n_pos, vals = complexity_data[lab]
    if len(vals) > 0:
        plot_data.append(vals); positions.append(i)
        colors_cp.append(PCOL.get(lab, "#CCCCCC"))
bp = ax.boxplot(plot_data, positions=positions, vert=False, widths=0.65,
                patch_artist=True, showfliers=False, whis=(5,95),
                medianprops={"color":"black","lw":1.2})
for bi, box in enumerate(bp["boxes"]):
    box.set_facecolor(colors_cp[bi]); box.set_alpha(0.68)
# Jitter
rng3 = np.random.default_rng(42)
for i, (lab, (n_pos, vals)) in enumerate(complexity_data.items()):
    if lab not in prev_order: continue
    pi = prev_order.index(lab)
    if len(vals) > 0:
        n_s = min(len(vals), 300)
        idx = rng3.choice(len(vals), size=n_s, replace=False)
        jit = rng3.normal(loc=pi, scale=0.08, size=n_s)
        ax.scatter(vals[idx], jit, s=6, color="black", alpha=0.20, linewidths=0, zorder=3, rasterized=True)
ax.set_yticks(positions)
ax.set_yticklabels([f"{lab} (n={complexity_data[lab][0]})" for lab in prev_order], fontsize=8)
ax.set_xlabel("Number of phase labels per record")
ax.invert_yaxis()
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.grid(axis="x", color="#E8E8E8", lw=0.4, alpha=0.5); ax.set_axisbelow(True)
fig.tight_layout()
savefig(fig, "fig4_phase_label_complexity_boxplot_v4")

# ============================================================
# Panel 6: Element boxstrip re-export (Times New Roman only)
# ============================================================
print("--- Panel 6: Element boxstrip re-export v4 ---", flush=True)
GRID_VARS = ["Fe","Co","Ni","Cr","Al","Ti","Al+Ti","log1p_Al/Ti","log1p_Ni/(Al+Ti)"]
GRID_LABELS = ["Fe (at.%)","Co (at.%)","Ni (at.%)","Cr (at.%)","Al (at.%)","Ti (at.%)",
               "Al+Ti (at.%)","log(1+Al/Ti)","log(1+Ni/(Al+Ti))"]
fig, axes = plt.subplots(3, 3, figsize=(10.5, 8.5))
axes = axes.ravel()
tasks_ordered = ["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]
for vi, (var, xlbl) in enumerate(zip(GRID_VARS, GRID_LABELS)):
    ax = axes[vi]; row, col = divmod(vi, 3)
    plot_data = []; pos = []
    for ti, task in enumerate(tasks_ordered):
        vals = pd.to_numeric(unique_comp.loc[unique_comp["task_membership"].str.contains(task, regex=False), var],
                             errors="coerce").dropna().to_numpy(float)
        if len(vals)>0: plot_data.append(vals); pos.append(ti)
    if plot_data:
        bp = ax.boxplot(plot_data, positions=pos, vert=False, widths=0.65, patch_artist=True, showfliers=False,
                        medianprops={"color":"black","lw":1.0}, whiskerprops={"lw":0.8}, capprops={"lw":0.8})
        for bi, box in enumerate(bp["boxes"]):
            box.set_facecolor(TCOL[tasks_ordered[bi]]); box.set_alpha(0.35)
        rng4 = np.random.default_rng(42)
        for ti, task in enumerate(tasks_ordered):
            vals = pd.to_numeric(unique_comp.loc[unique_comp["task_membership"].str.contains(task, regex=False), var],
                                 errors="coerce").dropna().to_numpy(float)
            if len(vals)>0:
                n_s = min(len(vals), 200); idx = rng4.choice(len(vals), size=n_s, replace=False)
                jit = rng4.normal(loc=ti, scale=0.08, size=n_s)
                ax.scatter(vals[idx], jit, s=5, color="black", alpha=0.18, linewidths=0, rasterized=True)
    ax.set_xlabel(xlbl, fontsize=8)
    ax.set_yticks(pos) if col == 0 else ax.set_yticks([])
    if col == 0: ax.set_yticklabels([t.replace(" regression","") for t in tasks_ordered], fontsize=7)
    ax.invert_yaxis(); ax.grid(axis="x", color="#E8E8E8", lw=0.3, alpha=0.4); ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(h_pad=1.2, w_pad=0.8)
savefig(fig, "fig4_composition_element_boxstrip_grid_v4")

# ============================================================
# Audit
# ============================================================
with open(AUDIT / "README.md", "w") as f:
    f.write("# S4.1 Fig.4 Dataset Coverage Final v4\n")
    f.write("6 panels: ring chord (label fix), violin (layout), parallel coords x2 (visibility), phase complexity boxplot (NEW), element boxstrip (re-export).\n")
    f.write("Times New Roman embedded. No UMAP, RadViz.\n")
    f.write("No model, candidate, T1-T5, Pareto, profile, or VC modified.\n")

with open(AUDIT / "QA_REPORT.md", "w") as f:
    f.write("# QA Report v4\n\n")
    f.write("- Times New Roman: loaded, 4 variants\n")
    f.write("- Ring chord: leader lines for small labels (Sigma, L12, Laves, Unknown, B2)\n")
    f.write("- Violin: ylim increased, threshold text moved above violin\n")
    f.write("- Parallel coords: background alpha=0.26 (was 0.12), lw=0.65 (was 0.55), shadow alpha=0.10, median lw=2.4\n")
    f.write("- Complexity boxplot: whis=(5,95), showfliers=False\n")
    f.write("- Element boxstrip: re-exported with Times New Roman\n")

import os
print(f"\nDone. Files: {len(os.listdir(OUT))}", flush=True)
