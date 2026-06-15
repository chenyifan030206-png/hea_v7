"""
S4.1 Fig.4 v2 — RadViz composition coverage + phase Chord circos map.
Plus property violin. No model/data changes.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.patches import Circle, Wedge, Arc, FancyBboxPatch
from matplotlib.path import Path as MplPath
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
from pathlib import Path
from itertools import combinations

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig4_dataset_architecture_redesign_v2"
AUDIT = ROOT / "manuscript/workflow_audits/s4_1_dataset_architecture_redesign_v2_20260608"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 600, "savefig.bbox": "tight", "svg.fonttype": "none",
})

TASK_FILES = {
    "HV regression": "data/releases/performance_hv_regression.csv",
    "HV-high": "data/releases/performance_hv_high_cls.csv",
    "YS-high": "data/releases/performance_ys_high_cls.csv",
    "UTS-high": "data/releases/performance_uts_high_cls.csv",
    "EL-good": "data/releases/performance_elong_good_cls.csv",
    "phase-risk": "data/releases/phase_risk_internal.csv",
}
TASK_COLORS = {"HV regression":"#4C72B0","HV-high":"#6BAED6","YS-high":"#8172B3",
               "UTS-high":"#6E6BA8","EL-good":"#55A868","phase-risk":"#DD8452"}
ELEMENTS = ["Fe","Co","Ni","Cr","Al","Ti"]

def savefig(fig, name):
    for ext in ["pdf","svg","png"]:
        fig.savefig(OUT / f"{name}.{ext}", dpi=600, bbox_inches="tight")
    plt.close(fig)

# ================================================================
# Data loading
# ================================================================
tables = []
for task, path in TASK_FILES.items():
    df = pd.read_csv(ROOT / path)
    out = pd.DataFrame()
    for el in ELEMENTS:
        col = f"at_frac_{el}"
        if col in df.columns:
            out[el] = pd.to_numeric(df[col], errors="coerce") * 100
    out["task"] = task
    out = out.dropna(subset=ELEMENTS)
    out = out[(out[ELEMENTS]>=0).all(axis=1)]
    out["Al+Ti"] = out["Al"]+out["Ti"]
    out["Al/Ti"] = np.where(out["Ti"]>0, out["Al"]/out["Ti"], np.nan)
    out["Ni/(Al+Ti)"] = np.where(out["Al+Ti"]>0, out["Ni"]/out["Al+Ti"], np.nan)
    out["log_Al/Ti"] = np.log1p(out["Al/Ti"])
    out["log_Ni/(Al+Ti)"] = np.log1p(out["Ni/(Al+Ti)"])
    out = out.replace([np.inf, -np.inf], np.nan)
    tables.append(out)
all_df = pd.concat(tables, ignore_index=True)

# Unique compositions
round_df = all_df[ELEMENTS].round(4)
all_df["comp_key"] = round_df.astype(str).agg("|".join, axis=1)
membership = all_df.groupby("comp_key")["task"].apply(lambda s: sorted(set(s))).reset_index()
unique_df = all_df.drop_duplicates("comp_key").copy()
unique_df = unique_df.merge(membership, on="comp_key", suffixes=("","_all"))
unique_df["task_membership"] = unique_df["task_all"].apply(lambda x: ";".join(x))

# Task-balanced
rng = np.random.default_rng(42)
balanced = []
for task in TASK_FILES:
    sub = all_df[all_df["task"]==task].drop_duplicates("comp_key").copy()
    n = min(250, len(sub)); idx = rng.choice(sub.index.to_numpy(), size=n, replace=False)
    balanced.append(sub.loc[idx])
balanced_df = pd.concat(balanced, ignore_index=True)

# ================================================================
# FIG A: RadViz composition-task coverage map
# ================================================================
print("--- Fig A: RadViz ---", flush=True)
angles = np.linspace(0, 2*np.pi, len(ELEMENTS), endpoint=False) + np.pi/2
anchors = pd.DataFrame({"element":ELEMENTS, "ax":np.cos(angles), "ay":np.sin(angles)})

def radviz_xy(df):
    W = df[ELEMENTS].to_numpy(dtype=float)
    row_sum = W.sum(axis=1, keepdims=True)
    W = np.divide(W, row_sum, out=np.zeros_like(W), where=row_sum>0)
    A = anchors[["ax","ay"]].to_numpy(dtype=float)
    XY = W @ A
    return XY[:,0], XY[:,1]

unique_df["RV1"], unique_df["RV2"] = radviz_xy(unique_df)
balanced_df["RV1"], balanced_df["RV2"] = radviz_xy(balanced_df)

unique_df.to_csv(AUDIT / "Fig4_source_radviz_unique.csv", index=False)
balanced_df.to_csv(AUDIT / "Fig4_source_radviz_balanced.csv", index=False)

def draw_radviz_base(ax):
    ax.add_patch(Circle((0,0), 1.0, fill=False, edgecolor="#777777", lw=0.8))
    for _, r in anchors.iterrows():
        ax.scatter(r["ax"], r["ay"], s=28, facecolor="white", edgecolor="black", zorder=5)
        ax.text(r["ax"]*1.12, r["ay"]*1.12, r["element"], ha="center", va="center", fontsize=9, fontweight="bold")
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.25, 1.25)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)

# Unique version
fig, ax = plt.subplots(figsize=(5.2, 5.0))
draw_radviz_base(ax)
ax.scatter(unique_df["RV1"], unique_df["RV2"], s=7, c="#D5DCE3", alpha=0.45, linewidths=0, rasterized=True, zorder=2)
for task, color in TASK_COLORS.items():
    mask = unique_df["task_membership"].str.contains(task, regex=False)
    sub = unique_df[mask]
    ax.scatter(sub["RV1"], sub["RV2"], s=9, c=color, alpha=0.58, linewidths=0, rasterized=True, label=task, zorder=3)
ax.legend(frameon=False, fontsize=7, loc="lower left", bbox_to_anchor=(0.02,0.02))
savefig(fig, "fig4_radviz_composition_task_coverage_unique")

# Balanced version
fig, ax = plt.subplots(figsize=(5.2, 5.0))
draw_radviz_base(ax)
ax.scatter(unique_df["RV1"], unique_df["RV2"], s=6, c="#D5DCE3", alpha=0.35, linewidths=0, rasterized=True)
for task, color in TASK_COLORS.items():
    sub = balanced_df[balanced_df["task"]==task]
    ax.scatter(sub["RV1"], sub["RV2"], s=10, c=color, alpha=0.62, linewidths=0, rasterized=True, label=task)
ax.legend(frameon=False, fontsize=7, loc="lower left", bbox_to_anchor=(0.02,0.02))
savefig(fig, "fig4_radviz_composition_task_coverage_balanced")

# With inset: RadViz + compact boxen for Al+Ti, log Al/Ti, log Ni/(Al+Ti)
fig = plt.figure(figsize=(7.5, 5.2))
gs = GridSpec(1, 2, figure=fig, width_ratios=[2.5, 1.2], wspace=0.15,
              left=0.04, right=0.97, top=0.95, bottom=0.06)
ax_rv = fig.add_subplot(gs[0, 0])
draw_radviz_base(ax_rv)
ax_rv.scatter(unique_df["RV1"], unique_df["RV2"], s=7, c="#D5DCE3", alpha=0.45, linewidths=0, rasterized=True, zorder=2)
for task, color in TASK_COLORS.items():
    mask = unique_df["task_membership"].str.contains(task, regex=False)
    sub = unique_df[mask]
    ax_rv.scatter(sub["RV1"], sub["RV2"], s=9, c=color, alpha=0.58, linewidths=0, rasterized=True, label=task, zorder=3)
ax_rv.legend(frameon=False, fontsize=6.5, loc="lower left", bbox_to_anchor=(0.02,0.02))

# Inset: 3 compact boxen
ax_ins = fig.add_subplot(gs[0, 1])
tasks_short = [t.replace(" regression","") for t in TASK_FILES]
inset_vars = [("Al+Ti","Al+Ti (at.%)"),("log_Al/Ti","log(1+Al/Ti)"),("log_Ni/(Al+Ti)","log(1+Ni/(Al+Ti))")]
for vi, (var, xlbl) in enumerate(inset_vars):
    ax = fig.add_subplot(gs[0, 1]) if vi == 0 else None
    # Use a sub-approach: 3 subplots in a column within the inset space
    pass
# Simplified: single compact boxen of log ratios in inset
ax_inner = fig.add_axes([0.62, 0.15, 0.30, 0.75])
for yi, task in enumerate(TASK_FILES):
    vals = pd.to_numeric(unique_df.loc[unique_df["task_membership"].str.contains(task, regex=False), "log_Al/Ti"], errors="coerce").dropna().to_numpy(float)
    if len(vals)>0:
        bp = ax_inner.boxplot([vals], positions=[yi*2], vert=False, widths=0.7, patch_artist=True,
                              showfliers=False, medianprops={"color":"black","lw":0.8})
        bp["boxes"][0].set_facecolor(TASK_COLORS[task]); bp["boxes"][0].set_alpha(0.5)
    vals2 = pd.to_numeric(unique_df.loc[unique_df["task_membership"].str.contains(task, regex=False), "log_Ni/(Al+Ti)"], errors="coerce").dropna().to_numpy(float)
    if len(vals2)>0:
        bp2 = ax_inner.boxplot([vals2], positions=[yi*2+1], vert=False, widths=0.7, patch_artist=True,
                               showfliers=False, medianprops={"color":"black","lw":0.8})
        bp2["boxes"][0].set_facecolor(TASK_COLORS[task]); bp2["boxes"][0].set_alpha(0.5)
n_inset = len(TASK_FILES)
ax_inner.set_yticks(np.arange(n_inset*2))
ax_inner.set_yticklabels(sum([["",""] for _ in range(n_inset)], []), fontsize=5)
# Add labels manually at group centers
for ti, task in enumerate(TASK_FILES):
    ax_inner.text(-0.35, ti*2+0.5, task.replace(" regression",""), fontsize=4.8, va="center", ha="right", color=TASK_COLORS[task])
ax_inner.set_xlabel("log(1+x)", fontsize=7)
ax_inner.spines["top"].set_visible(False); ax_inner.spines["right"].set_visible(False)
savefig(fig, "fig4_radviz_composition_task_coverage_with_inset")

# ================================================================
# FIG B: Phase-risk Chord / Circos co-occurrence map
# ================================================================
print("--- Fig B: Phase Chord ---", flush=True)
pr = pd.read_csv(ROOT / "data/releases/phase_risk_internal.csv")
PHASE_LABELS = ["FCC_present","BCC_present","SS_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present"]
LABEL_SHORT = [c.replace("_present","") for c in PHASE_LABELS]

# Build binary matrix
phase_mat = pr[PHASE_LABELS].fillna(0).astype(int)
phase_mat.columns = LABEL_SHORT
# Add unknown_phase (already 0/1)
if "unknown_phase" in pr.columns:
    phase_mat["Unknown"] = pr["unknown_phase"].fillna(0).astype(int)
LABEL_SHORT = list(phase_mat.columns)
n_labels = len(LABEL_SHORT)
n_samples = len(phase_mat)

# Label set sizes and co-occurrence matrix
set_sizes = np.array([int(phase_mat[lab].sum()) for lab in LABEL_SHORT])
cooc_mat = np.zeros((n_labels, n_labels), dtype=int)
for i in range(n_labels):
    for j in range(i+1, n_labels):
        cooc_mat[i,j] = cooc_mat[j,i] = int((phase_mat[LABEL_SHORT[i]] & phase_mat[LABEL_SHORT[j]]).sum())

# Chord colors
chord_colors = {
    "FCC":"#F0A060","BCC":"#E08850","SS":"#D07840","IM":"#C06830",
    "B2":"#8F7BBE","L12":"#9F6BB0","Laves":"#7F5BA0","Sigma":"#BDBDBD","Unknown":"#999999"
}

# Sort by set size
order = np.argsort(set_sizes)[::-1]
LABEL_SHORT = [LABEL_SHORT[i] for i in order]
set_sizes = set_sizes[order]
# Reorder co-occurrence matrix
cooc_mat = cooc_mat[order][:, order]

# Draw chord diagram
fig, ax = plt.subplots(figsize=(6.0, 5.5))
ax.set_aspect("equal", adjustable="box")
ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.35, 1.35)
ax.axis("off")

# Arc angles proportional to set size
total = set_sizes.sum()
cum_angles = np.zeros(n_labels+1)
for i in range(n_labels):
    cum_angles[i+1] = cum_angles[i] + set_sizes[i]/total * 360

arc_radius = 0.95
label_radius = 1.08

# Draw arcs for each label
for i in range(n_labels):
    theta1 = 90 - cum_angles[i+1]
    theta2 = 90 - cum_angles[i]
    color = chord_colors.get(LABEL_SHORT[i], "#CCCCCC")
    arc = Arc((0,0), arc_radius*2, arc_radius*2, theta1=theta1, theta2=theta2,
              color=color, lw=8)
    ax.add_patch(arc)
    # Label
    mid = np.radians((theta1+theta2)/2)
    ax.text(label_radius*np.cos(mid), label_radius*np.sin(mid), LABEL_SHORT[i],
            ha="center", va="center", fontsize=7.5, fontweight="bold", color=color)
    # Set size
    sz_r = label_radius + 0.08
    ax.text(sz_r*np.cos(mid), sz_r*np.sin(mid), str(set_sizes[i]),
            ha="center", va="center", fontsize=6, color="#555555")

# Draw chords for top co-occurrences (normalize by min set size)
max_cooc = cooc_mat.max()
for i in range(n_labels):
    for j in range(i+1, n_labels):
        if cooc_mat[i,j] > 0 and cooc_mat[i,j]/max_cooc > 0.05:
            theta_i1 = 90 - cum_angles[i+1]; theta_i2 = 90 - cum_angles[i]
            theta_j1 = 90 - cum_angles[j+1]; theta_j2 = 90 - cum_angles[j]
            mid_i = np.radians((theta_i1+theta_i2)/2)
            mid_j = np.radians((theta_j1+theta_j2)/2)
            alpha = min(0.6, 0.15 + 0.45*cooc_mat[i,j]/max_cooc)
            color_i = chord_colors.get(LABEL_SHORT[i], "#CCCCCC")
            # Draw bezier chord
            r_inner = 0.55
            p1 = np.array([r_inner*np.cos(mid_i), r_inner*np.sin(mid_i)])
            p2 = np.array([r_inner*np.cos(mid_j), r_inner*np.sin(mid_j)])
            mid_pt = (p1+p2)/2
            ctrl = mid_pt * 1.3 / (np.linalg.norm(mid_pt)+1e-6)
            verts = [p1, ctrl, p2]
            codes = [MplPath.MOVETO, MplPath.CURVE3, MplPath.CURVE3]
            path = MplPath(verts, codes)
            patch = mpatches.PathPatch(path, facecolor="none", edgecolor=color_i,
                                       alpha=alpha, lw=1.2*cooc_mat[i,j]/max_cooc*3)
            ax.add_patch(patch)

# Prevalence inset
ax_prev_ins = fig.add_axes([0.62, 0.08, 0.30, 0.22])
prev_df = pd.DataFrame({"label":LABEL_SHORT, "count":set_sizes,
                         "prevalence":set_sizes/n_samples}).sort_values("prevalence", ascending=True)
colors_prev = [chord_colors.get(l, "#CCCCCC") for l in prev_df["label"]]
ax_prev_ins.barh(prev_df["label"], prev_df["prevalence"], color=colors_prev, edgecolor="white", lw=0.3)
for yi, (_, row) in enumerate(prev_df.iterrows()):
    ax_prev_ins.text(row["prevalence"]+0.01, yi, f'{row["prevalence"]:.1%}', va="center", fontsize=5.5)
ax_prev_ins.set_xlabel("Prevalence", fontsize=6); ax_prev_ins.tick_params(labelsize=5.5)
ax_prev_ins.spines["top"].set_visible(False); ax_prev_ins.spines["right"].set_visible(False)
ax_prev_ins.set_title("Label prevalence", fontsize=7, fontweight="bold")

savefig(fig, "fig4_phase_chord_cooccurrence")

# Save source CSVs
pd.DataFrame({"label":LABEL_SHORT,"set_size":set_sizes,"prevalence":set_sizes/n_samples}).to_csv(
    AUDIT/"Fig4_source_phase_chord_set_sizes.csv", index=False)
cooc_df = pd.DataFrame(cooc_mat, index=LABEL_SHORT, columns=LABEL_SHORT)
cooc_df.to_csv(AUDIT/"Fig4_source_phase_chord_cooccurrence_matrix.csv")

# ================================================================
# FIG C: Property coverage violin (4 lines) — kept from previous
# ================================================================
print("--- Fig C: Property violin ---", flush=True)
PROP_SPECS = [
    {"task":"HV regression","xlabel":"HV","threshold":586.0,"color":"#4C72B0"},
    {"task":"YS-high","xlabel":"YS (MPa)","threshold":1170.0,"color":"#8172B3"},
    {"task":"UTS-high","xlabel":"UTS (MPa)","threshold":1344.0,"color":"#6E6BA8"},
    {"task":"EL-good","xlabel":"EL (%)","threshold":27.5,"color":"#55A868"},
]
def horizontal_violin(ax, vals, y, color, width=0.80, seed=42):
    vals = np.asarray(vals, dtype=float); vals = vals[np.isfinite(vals)]
    if len(vals) < 3: return
    parts = ax.violinplot([vals], positions=[y], vert=False, widths=width,
                          showmeans=False, showmedians=False, showextrema=False)
    for body in parts["bodies"]:
        body.set_facecolor(color); body.set_edgecolor("black"); body.set_linewidth(0.75); body.set_alpha(0.72)
    q1, med, q3 = np.nanpercentile(vals, [25,50,75])
    ax.plot([q1, q3], [y, y], color="black", lw=1.7, solid_capstyle="round", zorder=4)
    ax.scatter([med], [y], s=18, facecolor="white", edgecolor="black", linewidth=0.6, zorder=5)
    rng = np.random.default_rng(seed)
    n_show = min(len(vals), 800)
    idx = rng.choice(len(vals), size=n_show, replace=False)
    jitter = rng.normal(loc=y, scale=0.055, size=n_show)
    ax.scatter(vals[idx], jitter, s=7, color="black", alpha=0.24, linewidths=0, zorder=3, rasterized=True)

fig, axes = plt.subplots(4, 1, figsize=(5.4, 6.1))
rows1 = []
for i, (ax, spec) in enumerate(zip(axes, PROP_SPECS)):
    df = pd.read_csv(ROOT / TASK_FILES[spec["task"]])
    vals = pd.to_numeric(df["target_value"], errors="coerce").dropna().to_numpy(float)
    horizontal_violin(ax, vals, y=0, color=spec["color"], seed=100+i)
    ax.axvline(spec["threshold"], color="#8B2E2E", ls="--", lw=1.0, alpha=0.9)
    ax.text(spec["threshold"], 0.43, f"threshold={spec['threshold']:g}",
            ha="left", va="bottom", fontsize=7, color="#8B2E2E")
    ax.text(0.01, 0.87, f"{spec['task']} (n={len(vals)})",
            transform=ax.transAxes, ha="left", fontsize=8, fontweight="bold")
    ax.set_xlabel(spec["xlabel"]); ax.set_yticks([])
    ax.grid(axis="x", color="#DDDDDD", lw=0.4, alpha=0.45); ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    rows1.append({"task":spec["task"],"n":len(vals),"min":np.nanmin(vals),
        "q1":np.nanpercentile(vals,25),"median":np.nanmedian(vals),
        "q3":np.nanpercentile(vals,75),"max":np.nanmax(vals),"threshold":spec["threshold"]})
fig.tight_layout(h_pad=0.55)
savefig(fig, "fig4_property_coverage_violin_4lines")
pd.DataFrame(rows1).to_csv(AUDIT / "Fig4_source_property_coverage_violin_4lines.csv", index=False)

# Audit
with open(AUDIT / "README.md", "w") as f:
    f.write("# S4.1 Dataset Architecture Redesign v2\n")
    f.write("RadViz composition coverage + Phase chord co-occurrence + Property violin.\n")
    f.write("No model, candidate, T1-T5, Pareto, profile, or VC modified.\n")

with open(AUDIT / "SOURCE_TRACE_MAP.md", "w") as f:
    for t, p in TASK_FILES.items(): f.write(f"- `{p}` — {t}\n")

print(f"\nDone. {AUDIT}", flush=True)
