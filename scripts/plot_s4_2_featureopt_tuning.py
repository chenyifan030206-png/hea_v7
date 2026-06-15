"""
S4.2 P2/P4 source charts: feature optimization dumbbell + tuning delta table.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
AUDIT = ROOT / "manuscript/workflow_audits/s4_2_source_data_inventory_20260608"

plt.rcParams.update({
    "font.family": "Times New Roman", "mathtext.fontset": "stix",
    "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
    "font.size": 9, "axes.labelsize": 9,
    "axes.linewidth": 1.0, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 600, "savefig.bbox": "tight",
})

TCOL = {"HV regression":"#4C72B0","HV-high":"#7FB3D5","YS-high":"#8172B2",
        "UTS-high":"#6F6AAE","EL-good":"#55A868","phase-risk":"#DD8452"}

# ============================================================
# P2: Feature optimization dumbbell
# ============================================================
tasks = ["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]
fs0_metrics = [0.7872, 0.9311, 0.8327, 0.8267, 0.8342, 0.7044]
opt_metrics = [0.7955, 0.9381, 0.8589, 0.8427, 0.8447, 0.7074]
fs0_feats = [180, 180, 180, 180, 180, 179]
opt_feats = [50, 120, 135, 137, 62, 148]
metric_names = ["R²","PR-AUC","PR-AUC","PR-AUC","PR-AUC","macro PR-AUC"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 3.5), width_ratios=[2.2, 1])

# Dumbbell
for i, task in enumerate(tasks):
    ax1.plot([0, 1], [fs0_metrics[i], opt_metrics[i]], color=TCOL[task], lw=2.0, zorder=2)
    ax1.scatter(0, fs0_metrics[i], s=60, color=TCOL[task], edgecolor="white", linewidth=0.5, zorder=3)
    ax1.scatter(1, opt_metrics[i], s=80, color=TCOL[task], edgecolor="white", linewidth=0.5, zorder=3)
    ax1.text(-0.05, fs0_metrics[i], task.replace(" regression",""), ha="right", va="center", fontsize=7, color=TCOL[task])
ax1.set_xticks([0, 1]); ax1.set_xticklabels(["Full descriptor set\n(FS0, ~180 features)", "Optimized subset\n(50–148 features)"])
ax1.set_ylabel("Primary metric"); ax1.set_ylim(0.68, 1.0)
ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
ax1.grid(axis="y", color="#E8E8E8", lw=0.4)

# Feature count bar
x = np.arange(len(tasks))
w = 0.35
ax2.bar(x - w/2, fs0_feats, w, color="#BDBDBD", edgecolor="white", lw=0.3, label="Before")
ax2.bar(x + w/2, opt_feats, w, color=[TCOL[t] for t in tasks], edgecolor="white", lw=0.3, label="After")
for i in range(len(tasks)):
    ax2.text(i, opt_feats[i]+3, str(opt_feats[i]), ha="center", fontsize=6.5, color="#555555")
ax2.set_xticks(x); ax2.set_xticklabels([t.replace(" regression","") for t in tasks], rotation=25, ha="right", fontsize=7)
ax2.set_ylabel("Number of features"); ax2.legend(fontsize=7, frameon=False)
ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

fig.tight_layout()
for fmt in ["pdf","png","svg"]:
    fig.savefig(AUDIT / f"fig_s4_2_feature_optimization_dumbbell.{fmt}", dpi=600, bbox_inches="tight")
plt.close(fig)

# ============================================================
# P4: Tuning delta slope chart
# ============================================================
tune_base = [0.7951, 0.9358, 0.8457, 0.8361, 0.8407, 0.7066]
tune_tuned = [0.7993, 0.9320, 0.8571, 0.8287, 0.8395, 0.7384]

fig, ax = plt.subplots(figsize=(5.5, 3.0))
for i, task in enumerate(tasks):
    ax.plot([0, 1], [tune_base[i], tune_tuned[i]], color=TCOL[task], lw=2.2, zorder=2)
    ax.scatter(0, tune_base[i], s=60, color=TCOL[task], edgecolor="white", linewidth=0.5, zorder=3)
    ax.scatter(1, tune_tuned[i], s=80, color=TCOL[task], edgecolor="white", linewidth=0.5, zorder=3)
    delta = tune_tuned[i] - tune_base[i]
    sign = "+" if delta > 0 else ""
    ax.text(1.03, tune_tuned[i], f"{sign}{delta:.4f}", ha="left", va="center", fontsize=7, color="#333333")
    ax.text(-0.03, tune_base[i], task.replace(" regression",""), ha="right", va="center", fontsize=7, color=TCOL[task])
ax.set_xticks([0, 1]); ax.set_xticklabels(["Baseline\n(tuning_candidate=0)", "Tuned\n(tuning_candidate=1)"])
ax.set_ylabel("Primary metric"); ax.set_ylim(0.68, 0.96)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.grid(axis="y", color="#E8E8E8", lw=0.4)
fig.tight_layout()
for fmt in ["pdf","png","svg"]:
    fig.savefig(AUDIT / f"fig_s4_2_tuning_delta.{fmt}", dpi=600, bbox_inches="tight")
plt.close(fig)

# Source CSVs
pd.DataFrame({
    "task": tasks, "fs0_metric": fs0_metrics, "opt_metric": opt_metrics,
    "fs0_features": fs0_feats, "opt_features": opt_feats, "metric_name": metric_names
}).to_csv(AUDIT / "S4_2_P2_feature_optimization_table.csv", index=False)

pd.DataFrame({
    "task": tasks, "baseline_metric": tune_base, "tuned_metric": tune_tuned,
    "delta": [tune_tuned[i]-tune_base[i] for i in range(len(tasks))],
    "model": ["ET (n=140)","RF (n=120,bal.)","RF (n=120,bal.)","RF (n=120,bal.)","RF (n=120,bal.)","ovr-RF (n=100,bal.)"],
    "features": opt_feats
}).to_csv(AUDIT / "S4_2_P4_tuning_table.csv", index=False)

print(f"Done. {AUDIT}", flush=True)
