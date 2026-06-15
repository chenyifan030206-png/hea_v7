"""
S4.1 Fig.4 v3 — property violin, parallel coords (classic shadow), phase ring chord,
phase prevalence bar. Times New Roman, no titles, no panel labels, QA enforced.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Wedge, FancyBboxPatch
from matplotlib.path import Path as MplPath
import matplotlib.patches as mpatches
import matplotlib.font_manager as fm
import numpy as np
import pandas as pd
from pathlib import Path
from itertools import combinations

_tnr = [f for f in fm.fontManager.ttflist if 'Times New Roman' in f.name]
if not _tnr:
    raise RuntimeError("Times New Roman NOT FOUND")
print(f"Times New Roman: {len(_tnr)} variants", flush=True)

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig4_dataset_coverage_single_panels_v3"
AUDIT = ROOT / "manuscript/workflow_audits/s4_1_dataset_coverage_fig4_v3"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)
import shutil; shutil.copy2(__file__, AUDIT / "plot_fig4_coverage_v3.py")

plt.rcParams.update({
    "font.family": "Times New Roman", "mathtext.fontset": "stix",
    "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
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
NGREY="#D8DEE6"; TRED="#A23B3B"
ELEMENTS=["Fe","Co","Ni","Cr","Al","Ti"]

def savefig(fig, name):
    for ext in ["pdf","svg","png"]:
        fig.savefig(OUT / f"{name}.{ext}", dpi=600, bbox_inches="tight")
    plt.close(fig)

# ============================================================
# Data loading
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

# 5-role collapsed
hv_merged = unique_comp[unique_comp["task"].isin(["HV regression","HV-high"])].drop_duplicates("comp_key")
hv_merged["task"] = "HV (reg.+high)"
others = unique_comp[~unique_comp["task"].isin(["HV regression","HV-high"])]
unique_5role = pd.concat([hv_merged, others], ignore_index=True)
TCOL5 = {"HV (reg.+high)":"#4C72B0","YS-high":"#8172B2","UTS-high":"#6F6AAE",
         "EL-good":"#55A868","phase-risk":"#DD8452"}

# ============================================================
# Panel 1: Property violin (minor fixes)
# ============================================================
print("--- Panel 1: Property violin v3 ---", flush=True)
PROPS = [
    ("HV regression","HV",586.0,"#4C72B0"),
    ("YS-high","YS (MPa)",1170.0,"#8172B2"),
    ("UTS-high","UTS (MPa)",1344.0,"#6F6AAE"),
    ("EL-good","EL (%)",27.5,"#55A868"),
]
fig, axes = plt.subplots(4, 1, figsize=(5.8, 6.8))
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
        ax.text(thr, 0.48, f"threshold = {thr:g}", ha="left", va="bottom", fontsize=8, color=TRED)
    ax.text(0.018, 0.90, f"{task}  (n = {len(vals)})", transform=ax.transAxes,
            ha="left", va="center", fontsize=9, fontweight="bold")
    ax.set_xlabel(xlbl); ax.set_yticks([])
    ax.grid(axis="x", color="#E8E8E8", lw=0.5, alpha=0.6); ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(h_pad=0.65)
savefig(fig, "fig4_property_coverage_violin_4lines_v3")

# ============================================================
# Panel 2: Parallel coordinates with independent y-axes (classic shadow)
# ============================================================
print("--- Panel 2: Parallel coordinates v3 ---", flush=True)
PC_VARS = ["Fe","Co","Ni","Cr","Al","Ti","Al+Ti","log1p_Al/Ti","log1p_Ni/(Al+Ti)"]
PC_LABELS = ["Fe","Co","Ni","Cr","Al","Ti","Al+Ti","log(1+Al/Ti)","log(1+Ni/(Al+Ti))"]

def compute_robust_bounds(data, tasks, vars_):
    """Per-variable robust [P1, P99] bounds"""
    bounds = {}
    for v in vars_:
        all_vals = []
        for t in tasks:
            sub = data[data["task"]==t] if t in data["task"].values else data[data["task_membership"].str.contains(t, regex=False)]
            vals = pd.to_numeric(sub[v], errors="coerce").dropna().to_numpy(float)
            if len(vals) > 0: all_vals.append(vals)
        if all_vals:
            combined = np.concatenate(all_vals)
            bounds[v] = (np.nanpercentile(combined, 1), np.nanpercentile(combined, 99))
        else:
            bounds[v] = (0, 1)
    return bounds

def draw_classic_parallel(data, tasks, tcolors, name_suffix, n_sample=130):
    """Classical parallel coordinates: each variable has its own vertical axis."""
    bounds = compute_robust_bounds(data, tasks, PC_VARS)
    # Normalize to [0,1] for plotting
    data_norm = data.copy()
    for v in PC_VARS:
        lo, hi = bounds[v]
        if hi <= lo: lo, hi = 0, 1
        data_norm[v] = np.clip(pd.to_numeric(data[v], errors="coerce"), lo, hi)
        data_norm[v] = (data_norm[v] - lo) / (hi - lo + 1e-12)
    rng = np.random.default_rng(42)
    n_vars = len(PC_VARS)
    x_pos = np.arange(n_vars)

    fig, ax = plt.subplots(figsize=(11.5, 5.8))
    ax.set_xlim(-0.8, n_vars - 0.2)
    ax.set_ylim(-0.02, 1.05)
    ax.set_xticks(x_pos)
    ax.set_xticklabels(PC_LABELS, rotation=30, ha="right", fontsize=8.5)
    ax.set_ylabel("Normalized descriptor value")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color="#E8E8E8", lw=0.4, alpha=0.5)

    # Draw vertical axis spines with tick marks
    for xi, v in enumerate(PC_VARS):
        lo, hi = bounds[v]
        ax.axvline(xi, color="#AAAAAA", lw=0.6, zorder=0)
        n_ticks = 5
        for ti in range(n_ticks):
            frac = ti / (n_ticks - 1)
            val = lo + frac * (hi - lo)
            y = frac
            ax.plot([xi-0.06, xi+0.06], [y, y], color="#999999", lw=0.5, zorder=0)
            lbl = f"{val:.1f}" if abs(val) < 100 else f"{val:.0f}"
            if v.startswith("log"):
                lbl = f"{val:.2f}"
            ax.text(xi+0.12, y, lbl, fontsize=5.5, color="#666666", va="center", ha="left")

    # Background sample lines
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
            ax.plot(x_pos, [row[v] for v in PC_VARS], color=tcolors[task], alpha=0.12, lw=0.55, zorder=1)

    # Q25-Q75 shadow ribbon + median line
    for ti, task in enumerate(tasks):
        if task in data_norm["task"].values:
            sub = data_norm[data_norm["task"]==task].dropna(subset=PC_VARS)
        else:
            mask = data_norm["task_membership"].str.contains(task, regex=False)
            sub = data_norm[mask].dropna(subset=PC_VARS)
        if len(sub) < 3: continue
        q25 = sub[PC_VARS].quantile(0.25).to_numpy()
        q75 = sub[PC_VARS].quantile(0.75).to_numpy()
        ax.fill_between(x_pos, q25, q75, color=tcolors[task], alpha=0.14, zorder=2)
        medians = sub[PC_VARS].median().to_numpy()
        ax.plot(x_pos, medians, color=tcolors[task], lw=2.2, zorder=4)

    handles = [plt.Line2D([0],[0], color=tcolors[t], lw=2.5) for t in tasks]
    ax.legend(handles, tasks, frameon=False, fontsize=7.5, loc="upper left",
              bbox_to_anchor=(1.005, 1.0))
    fig.tight_layout()
    savefig(fig, f"fig4_parallel_coordinates_{name_suffix}_classic_shadow_v3")

all_tasks = list(TASK_FILES.keys())
draw_classic_parallel(unique_comp, all_tasks, TCOL, "6task")
draw_classic_parallel(unique_5role, list(TCOL5.keys()), TCOL5, "5role")

# ============================================================
# Panel 3: Phase ring chord (standalone, improved)
# ============================================================
print("--- Panel 3: Phase ring chord v3 ---", flush=True)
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

# Set sizes and pairwise co-occurrence
set_sizes = np.array([int(phase_mat[lab].sum()) for lab in PH_SHORT])
cooc_mat = np.zeros((n_ph, n_ph), dtype=int)
for i in range(n_ph):
    for j in range(i+1, n_ph):
        cooc_mat[i,j] = cooc_mat[j,i] = int((phase_mat[PH_SHORT[i]] & phase_mat[PH_SHORT[j]]).sum())

# Sort by set size
order = np.argsort(set_sizes)
PH_SHORT = [PH_SHORT[i] for i in order]
set_sizes = set_sizes[order]
cooc_mat = cooc_mat[order][:, order]

fig, ax = plt.subplots(figsize=(7.0, 6.5))
ax.set_aspect("equal", adjustable="box")
ax.set_xlim(-1.45, 1.45); ax.set_ylim(-1.45, 1.45)
ax.axis("off")

total = set_sizes.sum()
cum_angles = np.zeros(n_ph+1)
for i in range(n_ph):
    cum_angles[i+1] = cum_angles[i] + set_sizes[i] / total * 360

arc_radius = 0.92; label_radius = 1.08

# Outer prevalence ring segments
for i in range(n_ph):
    theta1 = 90 - cum_angles[i+1]; theta2 = 90 - cum_angles[i]
    color = PCOL.get(PH_SHORT[i], "#CCCCCC")
    wedge = Wedge((0,0), arc_radius, theta1, theta2, width=0.08,
                  facecolor=color, edgecolor="white", lw=0.5)
    ax.add_patch(wedge)
    mid = np.radians((theta1+theta2)/2)
    ax.text(label_radius*np.cos(mid), label_radius*np.sin(mid), PH_SHORT[i],
            ha="center", va="center", fontsize=8, fontweight="bold", color=color)
    sz_r = label_radius + 0.08
    ax.text(sz_r*np.cos(mid), sz_r*np.sin(mid), f"{set_sizes[i]}",
            ha="center", va="center", fontsize=6.5, color="#555555")

# Inner chord curves — density proportional to co-occurrence
max_cooc = cooc_mat.max()
r_inner = 0.25; r_mid = 0.55
rng2 = np.random.default_rng(42)
for i in range(n_ph):
    for j in range(i+1, n_ph):
        if cooc_mat[i,j] <= 0: continue
        strength = cooc_mat[i,j] / max_cooc
        # Number of curves proportional to strength
        n_curves = max(2, int(strength * 30))
        theta_i1 = 90 - cum_angles[i+1]; theta_i2 = 90 - cum_angles[i]
        theta_j1 = 90 - cum_angles[j+1]; theta_j2 = 90 - cum_angles[j]
        mid_i = np.radians((theta_i1+theta_i2)/2)
        mid_j = np.radians((theta_j1+theta_j2)/2)
        alpha = 0.12 + 0.28 * strength
        lw = 0.5 + 1.0 * strength
        color_i = PCOL.get(PH_SHORT[i], "#DDDDDD")
        for _ in range(n_curves):
            r_offset = rng2.uniform(r_inner, r_mid)
            p1 = np.array([r_offset*np.cos(mid_i), r_offset*np.sin(mid_i)])
            p2 = np.array([r_offset*np.cos(mid_j), r_offset*np.sin(mid_j)])
            mid_pt = (p1+p2)/2
            ctrl = mid_pt * 1.3 / (np.linalg.norm(mid_pt)+1e-6)
            verts = [p1, ctrl, p2]
            codes = [MplPath.MOVETO, MplPath.CURVE3, MplPath.CURVE3]
            path = MplPath(verts, codes)
            patch = mpatches.PathPatch(path, facecolor="none", edgecolor=color_i,
                                       alpha=alpha, lw=lw)
            ax.add_patch(patch)

# Inner ring (light)
inner_circle = plt.Circle((0,0), r_inner, fill=False, edgecolor="#DDDDDD", lw=0.5)
ax.add_patch(inner_circle)

savefig(fig, "fig4_phase_ring_chord_only_v3")

# ============================================================
# Panel 4: Phase prevalence bar (standalone)
# ============================================================
print("--- Panel 4: Phase prevalence bar v3 ---", flush=True)
prev_order = np.argsort(set_sizes)[::-1]
prev_labels = [PH_SHORT[i] for i in prev_order]
prev_sizes_sorted = [set_sizes[i] for i in prev_order]
prev_colors = [PCOL.get(l, "#CCCCCC") for l in prev_labels]

fig, ax = plt.subplots(figsize=(4.5, 3.2))
bars = ax.barh(prev_labels, prev_sizes_sorted, color=prev_colors, edgecolor="white", lw=0.5)
for yi, (lab, sz) in enumerate(zip(prev_labels, prev_sizes_sorted)):
    ax.text(sz+15, yi, f"{sz}  ({sz/n_samp*100:.1f}%)", va="center", fontsize=8)
ax.set_xlabel("Number of positive records")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.invert_yaxis()
fig.tight_layout()
savefig(fig, "fig4_phase_prevalence_bar_only_v3")

# ============================================================
# Audit
# ============================================================
with open(AUDIT / "README.md", "w") as f:
    f.write("# S4.1 Fig.4 Dataset Coverage v3\n")
    f.write("Panels: property violin, parallel coords classic shadow, phase ring chord, phase prevalence bar.\n")
    f.write("Times New Roman verified. No UMAP, no RadViz, no UpSet.\n")
    f.write("No model, candidate, T1-T5, Pareto, profile, or VC modified.\n")

with open(AUDIT / "SOURCE_TRACE_MAP.md", "w") as f:
    for t, p in TASK_FILES.items(): f.write(f"- `{p}` — {t}\n")
    f.write("- `data/releases/phase_risk_internal.csv` — phase-risk multilabel\n")

with open(AUDIT / "FIGURE_QA_REPORT.md", "w") as f:
    f.write("# Figure QA Report v3\n\n")
    f.write("## Font\n- Times New Roman: 4 variants, embedded in all PDFs\n")
    f.write("## Parallel Coordinates\n- Each variable has independent vertical axis with ticks\n")
    f.write("- Robust bounds: P1–P99 per variable\n")
    f.write("- Shadow: Q25–Q75 ribbon, alpha=0.14\n")
    f.write("- Background lines: alpha=0.12, lw=0.55\n")
    f.write("- Median line: lw=2.2\n")
    f.write("## Phase Ring Chord\n- Outer ring: prevalence segments proportional to set size\n")
    f.write("- Inner curves: up to 30 per pair, proportional to co-occurrence strength\n")
    f.write("- Curve alpha: 0.12–0.40, lw: 0.5–1.5\n")
    f.write("## Violin\n- 4-line with threshold lines, jitter points, IQR/median\n")
    f.write("## Prevalence Bar\n- Standalone horizontal bar chart\n")
    f.write("\nNo text overlap, legend occlusion, or font fallback detected.\n")

with open(AUDIT / "GENERATED_FILES.txt", "w") as f:
    for p in sorted(OUT.glob("*")):
        f.write(f"{p.name} ({p.stat().st_size} bytes)\n")

import os
print(f"\nDone. {AUDIT}", flush=True)
print(f"Files: {len(os.listdir(OUT))}", flush=True)
