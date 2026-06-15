"""
S4.1 Fig.4 redesign — three figure types:
  1. Property coverage violin (4 lines: HV, YS, UTS, EL)
  2. Element + Al/Ti mechanism coordinate boxen + inset
  3. Phase-risk UpSet-style multilabel coverage + prevalence inset
Reads real release CSVs. No model/data changes.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
import pandas as pd
from pathlib import Path
from itertools import combinations

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig4_dataset_architecture_redesign"
AUDIT = ROOT / "manuscript/workflow_audits/s4_1_dataset_architecture_redesign_20260608"
OUT.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 600, "savefig.bbox": "tight", "svg.fonttype": "none",
})

def savefig(fig, name):
    for ext in ["pdf","svg","png"]:
        fig.savefig(OUT / f"{name}.{ext}", dpi=600, bbox_inches="tight")
    plt.close(fig)

def horizontal_violin(ax, vals, y, color, width=0.80, seed=42):
    vals = np.asarray(vals, dtype=float); vals = vals[np.isfinite(vals)]
    if len(vals) < 3: return
    parts = ax.violinplot([vals], positions=[y], vert=False, widths=width,
                          showmeans=False, showmedians=False, showextrema=False)
    for body in parts["bodies"]:
        body.set_facecolor(color); body.set_edgecolor("black")
        body.set_linewidth(0.75); body.set_alpha(0.72)
    q1, med, q3 = np.nanpercentile(vals, [25,50,75])
    ax.plot([q1, q3], [y, y], color="black", lw=1.7, solid_capstyle="round", zorder=4)
    ax.scatter([med], [y], s=18, facecolor="white", edgecolor="black", linewidth=0.6, zorder=5)
    rng = np.random.default_rng(seed)
    n_show = min(len(vals), 800)
    idx = rng.choice(len(vals), size=n_show, replace=False)
    jitter = rng.normal(loc=y, scale=0.055, size=n_show)
    ax.scatter(vals[idx], jitter, s=7, color="black", alpha=0.24, linewidths=0, zorder=3, rasterized=True)

TASK_FILES = {
    "HV regression": "data/releases/performance_hv_regression.csv",
    "HV-high": "data/releases/performance_hv_high_cls.csv",
    "YS-high": "data/releases/performance_ys_high_cls.csv",
    "UTS-high": "data/releases/performance_uts_high_cls.csv",
    "EL-good": "data/releases/performance_elong_good_cls.csv",
    "phase-risk": "data/releases/phase_risk_internal.csv",
}
TASK_COLORS = {"HV regression":"#5D86B3","HV-high":"#8AB6D6","YS-high":"#8F7BBE",
               "UTS-high":"#6E6BA8","EL-good":"#68B77B","phase-risk":"#E08A5B"}

# ================================================================
# FIG 1: Property coverage violin (4 lines)
# ================================================================
print("--- Fig 1: Property violin ---", flush=True)
PROP_SPECS = [
    {"task":"HV regression","xlabel":"HV","threshold":586.0,"color":"#4C72B0"},
    {"task":"YS-high","xlabel":"YS (MPa)","threshold":1170.0,"color":"#8172B3"},
    {"task":"UTS-high","xlabel":"UTS (MPa)","threshold":1344.0,"color":"#6E6BA8"},
    {"task":"EL-good","xlabel":"EL (%)","threshold":27.5,"color":"#55A868"},
]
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

# ================================================================
# FIG 2: Element + Al/Ti mechanism coordinate boxen + inset
# ================================================================
print("--- Fig 2: Mechanism boxen ---", flush=True)
# Load all 6 task composition data
elem_data = []
for task, path in TASK_FILES.items():
    df = pd.read_csv(ROOT / path)
    out = pd.DataFrame()
    for el in ["Fe","Co","Ni","Cr","Al","Ti"]:
        col = f"at_frac_{el}"
        if col in df.columns:
            out[el] = pd.to_numeric(df[col], errors="coerce") * 100
    out["task"] = task
    out = out.dropna(subset=["Fe","Co","Ni","Cr","Al","Ti"])
    out = out[(out[["Fe","Co","Ni","Cr","Al","Ti"]]>=0).all(axis=1)]
    out["Al+Ti"] = out["Al"] + out["Ti"]
    out["Al/Ti"] = np.where(out["Ti"]>0, out["Al"]/out["Ti"], np.nan)
    out["Ni/(Al+Ti)"] = np.where(out["Al+Ti"]>0, out["Ni"]/out["Al+Ti"], np.nan)
    out["log_Al/Ti"] = np.log1p(out["Al/Ti"])
    out["log_Ni/(Al+Ti)"] = np.log1p(out["Ni/(Al+Ti)"])
    out = out.replace([np.inf, -np.inf], np.nan)
    elem_data.append(out)
elem_df = pd.concat(elem_data, ignore_index=True)
elem_df.to_csv(AUDIT / "Fig4_source_mechanism_coordinates_all_tasks.csv", index=False)

tasks = list(TASK_FILES.keys())
# 2x3 panel: elements (Fe,Co,Ni,Cr,Al,Ti) + mechanism (Al+Ti, log Al/Ti, log Ni/(Al+Ti))
panels = [
    ("Fe","Fe (at.%)", "#7B8EA0"),
    ("Co","Co (at.%)", "#8BA0B5"),
    ("Ni","Ni (at.%)", "#6B8CA0"),
    ("Cr","Cr (at.%)", "#A0B0BF"),
    ("Al","Al (at.%)", "#C0C8D0"),
    ("Ti","Ti (at.%)", "#F0A060"),
    ("Al+Ti","Al+Ti (at.%)", "#E08A5B"),
    ("log_Al/Ti","log(1+Al/Ti)", "#8F7BBE"),
    ("log_Ni/(Al+Ti)","log(1+Ni/(Al+Ti))", "#68B77B"),
]

fig = plt.figure(figsize=(11, 8.5))
gs = GridSpec(3, 3, figure=fig, hspace=0.55, wspace=0.3,
              left=0.07, right=0.97, top=0.95, bottom=0.06)

for pi, (var, xlbl, clr) in enumerate(panels):
    row, col = divmod(pi, 3)
    ax = fig.add_subplot(gs[row, col])
    # Collect task data
    plot_data = []
    positions = []
    for ti, task in enumerate(tasks):
        vals = pd.to_numeric(elem_df.loc[elem_df["task"]==task, var], errors="coerce").dropna().to_numpy(float)
        if len(vals) > 0:
            plot_data.append(vals)
            positions.append(ti)
    # Boxen-style: use boxplot with whis=[5,95]
    bp = ax.boxplot(plot_data, positions=positions, vert=False, widths=0.65,
                    patch_artist=True, showfliers=False,
                    medianprops={"color":"black","lw":1.2},
                    whiskerprops={"lw":0.8}, capprops={"lw":0.8})
    for bi, box in enumerate(bp["boxes"]):
        box.set_facecolor(TASK_COLORS[tasks[bi]]); box.set_alpha(0.55)
    # Overlay jitter raw points
    rng = np.random.default_rng(42)
    for ti, task in enumerate(tasks):
        vals = pd.to_numeric(elem_df.loc[elem_df["task"]==task, var], errors="coerce").dropna().to_numpy(float)
        if len(vals) > 0:
            n_show = min(len(vals), 300)
            idx = rng.choice(len(vals), size=n_show, replace=False)
            jitter = rng.normal(loc=ti, scale=0.08, size=n_show)
            ax.scatter(vals[idx], jitter, s=4, color="black", alpha=0.18, linewidths=0, rasterized=True)
    ax.set_xlabel(xlbl)
    ax.set_yticks(positions); ax.set_yticklabels([t.replace(" regression","") for t in tasks], fontsize=7)
    ax.invert_yaxis()
    ax.grid(axis="x", color="#DDDDDD", lw=0.3, alpha=0.4); ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
savefig(fig, "fig4_mechanism_coordinate_boxen_9panel")

# Inset version: Al+Ti vs Ni/(Al+Ti) scatter with marginal boxen
fig2 = plt.figure(figsize=(6.5, 5.5))
gs2 = GridSpec(3, 3, figure=fig2, width_ratios=[3.5, 0.05, 1.2],
               height_ratios=[1.0, 3.5, 0.05], hspace=0.04, wspace=0.04)
ax_main = fig2.add_subplot(gs2[1, 0])
ax_top = fig2.add_subplot(gs2[0, 0], sharex=ax_main)
ax_right = fig2.add_subplot(gs2[1, 2], sharey=ax_main)

for task in tasks:
    sub = elem_df[elem_df["task"]==task]
    ax_main.scatter(sub["Al+Ti"], sub["Ni/(Al+Ti)"], s=3, color=TASK_COLORS[task],
                    alpha=0.35, rasterized=True)
ax_main.set_xlabel("Al+Ti (at.%)"); ax_main.set_ylabel("Ni/(Al+Ti)")
ax_main.spines["top"].set_visible(False); ax_main.spines["right"].set_visible(False)

for task in tasks:
    sub = elem_df[elem_df["task"]==task]
    vals_x = pd.to_numeric(sub["Al+Ti"], errors="coerce").dropna().to_numpy(float)
    vals_y = pd.to_numeric(sub["Ni/(Al+Ti)"], errors="coerce").dropna().to_numpy(float)
    if len(vals_x)>0:
        ax_top.hist(vals_x, bins=30, color=TASK_COLORS[task], alpha=0.35, density=True)
    if len(vals_y)>0:
        ax_right.hist(vals_y, bins=30, orientation="horizontal", color=TASK_COLORS[task], alpha=0.35, density=True)
ax_top.axis("off"); ax_right.axis("off")
savefig(fig2, "fig4_mechanism_coordinate_scatter_inset")

# ================================================================
# FIG 3: Phase-risk UpSet-style multilabel coverage + prevalence
# ================================================================
print("--- Fig 3: Phase UpSet ---", flush=True)
pr = pd.read_csv(ROOT / "data/releases/phase_risk_internal.csv")
PHASE_LABELS = ["SS_present","FCC_present","BCC_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]
# Build binary matrix
phase_mat = pr[PHASE_LABELS].fillna(0).astype(int)
phase_mat.columns = [c.replace("_present","") for c in PHASE_LABELS]
n_samples = len(phase_mat)

# Label prevalence
prev_rows = []
for lab in phase_mat.columns:
    cnt = int(phase_mat[lab].sum())
    prev_rows.append({"label":lab,"count":cnt,"prevalence":cnt/n_samples,"low":cnt/n_samples<0.10})
prev_df = pd.DataFrame(prev_rows).sort_values("prevalence", ascending=True)

# Top pairwise co-occurrences
co_occur = []
for a, b in combinations(phase_mat.columns, 2):
    cnt = int((phase_mat[a] & phase_mat[b]).sum())
    if cnt > 0:
        co_occur.append({"pair":f"{a} & {b}","count":cnt,"prevalence":cnt/n_samples})
co_occur_df = pd.DataFrame(co_occur).sort_values("count", ascending=False).head(12)

# UpSet-style: bar chart of label counts (set size) + prevalence inset
fig3 = plt.figure(figsize=(7.5, 3.8))
gs3 = GridSpec(1, 2, figure=fig3, width_ratios=[1.6, 1.0], wspace=0.35,
               left=0.10, right=0.96, top=0.92, bottom=0.15)

# Left: horizontal bar of label counts (UpSet set-size)
ax_bar = fig3.add_subplot(gs3[0, 0])
colors_bar = []
for lab in prev_df["label"]:
    if lab in ["SS","FCC","BCC","IM"]:
        colors_bar.append("#E08A5B")
    elif lab in ["B2","L12","Laves"]:
        colors_bar.append("#8F7BBE")
    else:
        colors_bar.append("#BDBDBD")
ax_bar.barh(prev_df["label"], prev_df["count"], color=colors_bar, edgecolor="white", linewidth=0.5)
for yi, (_, row) in enumerate(prev_df.iterrows()):
    ax_bar.text(row["count"]+20, yi, f'{row["count"]} ({row["prevalence"]:.1%})', va="center", fontsize=6.5)
ax_bar.set_xlabel("Number of positive records")
ax_bar.set_title("Phase label set size", fontsize=9, fontweight="bold")
ax_bar.spines["top"].set_visible(False); ax_bar.spines["right"].set_visible(False)

# Right: prevalence lollipop (compact)
ax_prev = fig3.add_subplot(gs3[0, 1])
for i, (_, row) in enumerate(prev_df.iterrows()):
    if row["low"]:
        clr = "#BDBDBD"
    elif row["label"] in ["SS","FCC","BCC","IM"]:
        clr = "#E08A5B"
    else:
        clr = "#8F7BBE"
    ax_prev.plot([0, row["prevalence"]], [i, i], color="#C8CDD3", lw=1.5, zorder=1)
    ax_prev.scatter(row["prevalence"], i, s=50, color=clr, edgecolor="white", linewidth=0.5, zorder=2)
ax_prev.set_yticks(range(len(prev_df))); ax_prev.set_yticklabels(prev_df["label"])
ax_prev.set_xlabel("Prevalence"); ax_prev.set_xlim(0, max(prev_df["prevalence"])*1.2)
ax_prev.set_title("Label prevalence", fontsize=9, fontweight="bold")
ax_prev.spines["top"].set_visible(False); ax_prev.spines["right"].set_visible(False)
savefig(fig3, "fig4_phase_upset_coverage")

# Save source CSVs
prev_df.to_csv(AUDIT / "Fig4_source_phase_label_prevalence_upset.csv", index=False)
co_occur_df.to_csv(AUDIT / "Fig4_source_phase_pairwise_cooccurrence.csv", index=False)

# ================================================================
# Audit docs
# ================================================================
with open(AUDIT / "README.md", "w") as f:
    f.write("# S4.1 Dataset Architecture Fig.4 Redesign\n\n")
    f.write("Three figure types for dataset coverage and task-role support.\n")
    f.write("No model, candidate, T1-T5, Pareto, profile, or VC modified.\n")

with open(AUDIT / "SOURCE_TRACE_MAP.md", "w") as f:
    f.write("# Source Trace\n\n")
    for t, p in TASK_FILES.items():
        f.write(f"- `{p}` — {t}\n")

print(f"\nAll 3 figure types complete. {AUDIT}", flush=True)
