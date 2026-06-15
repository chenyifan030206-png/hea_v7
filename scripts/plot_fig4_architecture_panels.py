"""
S4.1 Fig.4 single panels — property violin, mechanism-coordinate violin,
element violin, binary label balance, phase label lollipop.
Reads real release CSVs. No model/data changes.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path
import os

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript/latex/figures/fig4_dataset_architecture_single_panels"
AUDIT = ROOT / "manuscript/workflow_audits/s4_1_dataset_architecture_fig4_20260608"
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
TASK_COLORS = {"HV regression":"#5D86B3","HV-high":"#8AB6D6","YS-high":"#8F7BBE",
               "UTS-high":"#6E6BA8","EL-good":"#68B77B","phase-risk":"#E08A5B"}
PROPERTY_SPECS = [
    {"task":"HV regression","xlabel":"HV","threshold":586.0,"color":"#4C72B0"},
    {"task":"YS-high","xlabel":"YS (MPa)","threshold":1170.0,"color":"#8172B3"},
    {"task":"UTS-high","xlabel":"UTS (MPa)","threshold":1344.0,"color":"#6E6BA8"},
    {"task":"EL-good","xlabel":"EL (%)","threshold":27.5,"color":"#55A868"},
]
PHASE_LABELS = ["FCC_present","BCC_present","SS_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]

def savefig(fig, name):
    for ext in ["pdf","svg","png"]:
        fig.savefig(OUT / f"{name}.{ext}", dpi=600, bbox_inches="tight")
    plt.close(fig)

def horizontal_violin(ax, vals, y, color, width=0.72, point_alpha=0.25, seed=42):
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
    jitter = rng.normal(loc=y, scale=0.055, size=min(len(vals),800))
    ax.scatter(vals[:800], jitter, s=7, color="black", alpha=point_alpha, linewidths=0, zorder=3, rasterized=True)

# ============================================================
# 1. Property distribution violin
# ============================================================
print("--- 1. Property violin ---", flush=True)
fig, axes = plt.subplots(4, 1, figsize=(5.4, 6.2))
summary_rows = []
for i, (ax, spec) in enumerate(zip(axes, PROPERTY_SPECS)):
    df = pd.read_csv(ROOT / TASK_FILES[spec["task"]])
    vals = pd.to_numeric(df["target_value"], errors="coerce").dropna().to_numpy(float)
    horizontal_violin(ax, vals, y=0, color=spec["color"], width=0.82, seed=100+i)
    if spec["threshold"]:
        ax.axvline(spec["threshold"], color="#8B2E2E", lw=1.0, ls="--", alpha=0.9)
        ax.text(spec["threshold"], 0.42, f"threshold={spec['threshold']:g}",
                fontsize=7, color="#8B2E2E", ha="left", va="bottom")
    ax.text(0.01, 0.86, f"{spec['task']} (n={len(vals)})",
            transform=ax.transAxes, ha="left", fontsize=8, fontweight="bold")
    ax.set_xlabel(spec["xlabel"]); ax.set_yticks([])
    ax.grid(axis="x", color="#DDDDDD", lw=0.4, alpha=0.5); ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    summary_rows.append({"task":spec["task"],"n":len(vals),"min":np.nanmin(vals),
        "q1":np.nanpercentile(vals,25),"median":np.nanmedian(vals),
        "q3":np.nanpercentile(vals,75),"max":np.nanmax(vals),"threshold":spec["threshold"]})
fig.tight_layout(h_pad=0.55)
savefig(fig, "fig4_property_distribution_violin_nature_style")
pd.DataFrame(summary_rows).to_csv(AUDIT / "Fig4_source_property_violin_nature_summary.csv", index=False)

# ============================================================
# 2. Mechanism-coordinate violin by task
# ============================================================
print("--- 2. Mechanism-coordinate violin ---", flush=True)
all_elem = []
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
    out["Al+Ti"] = out["Al"]+out["Ti"]
    out["Al/Ti"] = np.where(out["Ti"]>0, out["Al"]/out["Ti"], np.nan)
    out["Ni/(Al+Ti)"] = np.where(out["Al+Ti"]>0, out["Ni"]/out["Al+Ti"], np.nan)
    out["log1p_Al/Ti"] = np.log1p(out["Al/Ti"])
    out["log1p_Ni/(Al+Ti)"] = np.log1p(out["Ni/(Al+Ti)"])
    out = out.replace([np.inf, -np.inf], np.nan)
    all_elem.append(out)
task_df = pd.concat(all_elem, ignore_index=True)
task_df.to_csv(AUDIT / "Fig4_source_mechanism_coordinates_by_task.csv", index=False)

tasks = list(TASK_FILES.keys())
def plot_mechanism(version):
    if version == "log":
        specs = [("Al+Ti","Al+Ti (at.%)"),("log1p_Al/Ti","log(1+Al/Ti)"),("log1p_Ni/(Al+Ti)","log(1+Ni/(Al+Ti))")]
        name = "fig4_mechanism_coordinate_violin_by_task_logratio_nature_style"
    else:
        specs = [("Al+Ti","Al+Ti (at.%)"),("Al/Ti","Al/Ti"),("Ni/(Al+Ti)","Ni/(Al+Ti)")]
        name = "fig4_mechanism_coordinate_violin_by_task_raw_nature_style"
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 4.6), sharey=True)
    for ax, (var, xlbl) in zip(axes, specs):
        for yi, task in enumerate(tasks):
            vals = pd.to_numeric(task_df.loc[task_df["task"]==task, var], errors="coerce").dropna().to_numpy(float)
            if len(vals)>0:
                horizontal_violin(ax, vals, y=yi, color=TASK_COLORS[task], width=0.68, point_alpha=0.18, seed=200+yi)
        ax.set_xlabel(xlbl)
        ax.set_yticks(range(len(tasks))); ax.set_yticklabels(tasks); ax.invert_yaxis()
        ax.grid(axis="x", color="#DDDDDD", lw=0.4, alpha=0.45); ax.set_axisbelow(True)
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.tight_layout(w_pad=1.05)
    savefig(fig, name)
plot_mechanism("log")
plot_mechanism("raw")

# ============================================================
# 3. Elemental composition violin (unique + task-balanced)
# ============================================================
print("--- 3. Element violin ---", flush=True)
rng = np.random.default_rng(42)
elems = ["Fe","Co","Ni","Cr","Al","Ti"]
el_colors = {"Fe":"#7B8EA0","Co":"#8BA0B5","Ni":"#6B8CA0","Cr":"#A0B0BF","Al":"#C0C8D0","Ti":"#F0A060"}

comp_key = task_df[elems].round(4).astype(str).agg("|".join, axis=1)
task_df["comp_key"] = comp_key
unique = task_df.drop_duplicates("comp_key").copy()
# task-balanced
balanced = []
for task in tasks:
    sub = unique[unique["task"]==task].copy()
    n = min(200, len(sub))
    idx = rng.choice(sub.index.to_numpy(), size=n, replace=False)
    balanced.append(sub.loc[idx])
balanced_df = pd.concat(balanced, ignore_index=True)

for ver, data, lname in [("unique", unique, "unique"), ("task_balanced", balanced_df, "task balanced")]:
    fig, axes = plt.subplots(1, 6, figsize=(8.5, 3.5), sharey=True)
    for ax, el in zip(axes, elems):
        vals = pd.to_numeric(data[el], errors="coerce").dropna().to_numpy(float)
        horizontal_violin(ax, vals, y=0, color=el_colors[el], width=0.85, point_alpha=0.2, seed=300)
        ax.set_title(el, fontsize=9, fontweight="bold")
        ax.set_xlabel("at.%"); ax.set_yticks([])
        ax.grid(axis="x", color="#DDDDDD", lw=0.4, alpha=0.4); ax.set_axisbelow(True)
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.suptitle(f"Elemental composition ({lname})", fontweight="bold", y=1.02)
    fig.tight_layout()
    savefig(fig, f"fig4_elemental_composition_violin_{ver}_nature_style")
    data[elems].to_csv(AUDIT / f"Fig4_source_element_violin_{ver}.csv", index=False)

# ============================================================
# 4. Binary label balance diverging
# ============================================================
print("--- 4. Binary label balance ---", flush=True)
bin_tasks = ["HV-high","YS-high","UTS-high","EL-good"]
bin_colors = ["#4C72B0","#8172B3","#6E6BA8","#55A868"]
bin_neg_colors = ["#C8D5E8","#D5CFE8","#D0CFE5","#C8E0CE"]
bin_rows = []
fig, ax = plt.subplots(figsize=(4.5, 2.2))
for i, tname in enumerate(bin_tasks):
    df = pd.read_csv(ROOT / TASK_FILES[tname])
    y = df["label"].fillna(0).astype(int)
    n_pos, n_neg = int(y.sum()), int((1-y).sum())
    total = n_pos + n_neg
    pct_p = n_pos / total; pct_n = 1 - pct_p
    ax.barh(i, pct_n, color=bin_neg_colors[i])
    ax.barh(i, pct_p, left=pct_n, color=bin_colors[i])
    ax.text(pct_n/2, i, str(n_neg), ha="center", va="center", fontsize=7)
    ax.text(pct_n+pct_p/2, i, str(n_pos), ha="center", va="center", fontsize=7)
    ax.text(0.5, i-0.35, f"{pct_p:.0%} positive", ha="center", fontsize=6, color="#555555")
    bin_rows.append({"task":tname,"n_pos":n_pos,"n_neg":n_neg,"positive_fraction":pct_p})
ax.set_yticks(range(4)); ax.set_yticklabels(bin_tasks); ax.set_xlim(0,1)
ax.set_xlabel("Fraction"); ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
savefig(fig, "fig4_binary_label_balance_diverging_refined")
pd.DataFrame(bin_rows).to_csv(AUDIT / "Fig4_source_binary_label_balance_refined.csv", index=False)

# ============================================================
# 5. Phase label prevalence lollipop
# ============================================================
print("--- 5. Phase label prevalence ---", flush=True)
pr = pd.read_csv(ROOT / "data/releases/phase_risk_internal.csv")
phase_labels = ["SS_present","FCC_present","BCC_present","IM_present",
                "B2_present","L12_present","Laves_present","Sigma_present","unknown_phase"]
ph_rows = []
for lab in phase_labels:
    if lab in pr.columns:
        cnt = int(pr[lab].fillna(0).astype(int).sum())
        prev = cnt / len(pr)
        ph_rows.append({"label":lab.replace("_present",""),"count":cnt,"prevalence":prev,"low":prev<0.10})
ph_df = pd.DataFrame(ph_rows).sort_values("prevalence", ascending=True)

fig, ax = plt.subplots(figsize=(4.5, 3.0))
for i, (_, row) in enumerate(ph_df.iterrows()):
    if row["low"]:
        clr = "#BDBDBD"
    elif row["label"] in ["SS","FCC","BCC","IM"]:
        clr = "#E08A5B"
    else:
        clr = "#8F7BBE"
    ax.plot([0, row["prevalence"]], [i, i], color="#C8CDD3", lw=1.5, zorder=1)
    ax.scatter(row["prevalence"], i, s=60, color=clr, edgecolor="white", linewidth=0.6, zorder=2)
    ax.text(row["prevalence"]+0.01, i, f'{row["prevalence"]:.3f} (n={row["count"]})', va="center", fontsize=6.5)
ax.set_yticks(range(len(ph_df))); ax.set_yticklabels(ph_df["label"])
ax.set_xlabel("Prevalence"); ax.set_xlim(0, max(ph_df["prevalence"])*1.25)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
savefig(fig, "fig4_phase_label_prevalence_lollipop_refined")
ph_df.to_csv(AUDIT / "Fig4_source_phase_label_prevalence_refined.csv", index=False)

# ---- Audit docs ----
with open(AUDIT / "SOURCE_TRACE_MAP.md", "w") as f:
    f.write("# Source Trace Map\n\n")
    for t, p in TASK_FILES.items():
        f.write(f"- `{p}` — {t}\n")
    f.write("\nNo model, candidate, T1-T5, Pareto, profile, or VC artifacts modified.\n")

with open(AUDIT / "FIG4_PANEL_RECOMMENDATION.md", "w") as f:
    f.write("# Fig.4 Panel Recommendation\n\n")
    f.write("## Main figure candidates\n")
    f.write("- Property distribution violin (fig4_property_distribution_violin_nature_style)\n")
    f.write("- Mechanism-coordinate violin log-ratio (fig4_mechanism_coordinate_violin_by_task_logratio_nature_style)\n")
    f.write("- Binary label balance diverging (fig4_binary_label_balance_diverging_refined)\n")
    f.write("- Phase label prevalence lollipop (fig4_phase_label_prevalence_lollipop_refined)\n")
    f.write("\n## SI candidates\n")
    f.write("- Elemental composition violin unique + task-balanced\n")
    f.write("- Mechanism-coordinate violin raw\n")
    f.write("- Phase-risk UMAP (separate script via isolated venv)\n")

print(f"Done. {AUDIT}", flush=True)
