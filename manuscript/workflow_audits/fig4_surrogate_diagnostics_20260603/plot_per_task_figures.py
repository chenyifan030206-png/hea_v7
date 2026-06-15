"""
S4.1 per-task diagnostic figures — all 6 tasks.

Uses per-sample OOF predictions (recomputed). Figures:
  fig4a: HV regression parity-residual
  fig4b: HV-high binary classifier diagnostics
  fig4c: YS-high binary classifier diagnostics
  fig4d: UTS-high binary classifier diagnostics
  fig4e: EL-good binary classifier diagnostics
  fig4f: phase-risk labelwise diagnostics
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
import pandas as pd
import os, sys

from sklearn.metrics import (
    r2_score, mean_absolute_error, mean_squared_error,
    average_precision_score, roc_auc_score, f1_score,
    precision_score, recall_score, precision_recall_curve, roc_curve,
)
from scipy.stats import spearmanr, gaussian_kde

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT_DIR = os.path.join(ROOT, "manuscript", "latex", "drafts",
                         "s4_1_surrogate_performance_diagnostics_20260603")
FIG_DIR = os.path.join(ROOT, "manuscript", "latex", "figures", "fig4", "per_task_diagnostics")
FIG_AUDIT = os.path.join(ROOT, "manuscript", "workflow_audits",
                         "fig4_surrogate_diagnostics_20260603")
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(FIG_AUDIT, exist_ok=True)

# Style
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif"],
    "mathtext.fontset": "dejavuserif",
    "font.size": 8,
    "axes.titlesize": 9,
    "axes.labelsize": 8,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.dpi": 600,
    "savefig.bbox": "tight",
})

COL_TRAIN = "#4C72B0"
COL_TEST  = "#DD8452"
COL_OOF   = "#5B8DB8"
COL_LINE  = "#222222"
COL_GRID  = "#D9D9D9"
COL_FILL  = "#BDBDBD"
COL_POS   = "#DD8452"
COL_NEG   = "#4C72B0"

def save_fig(fig, name):
    for fmt, dpi in [("pdf", 600), ("png", 600), ("svg", 600)]:
        p = os.path.join(FIG_DIR, f"{name}.{fmt}")
        fig.savefig(p, dpi=dpi if fmt != "svg" else None, bbox_inches="tight")
        if fmt == "png":
            fig.savefig(os.path.join(FIG_AUDIT, f"{name}.{fmt}"),
                       dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved {name}.*", flush=True)

# ============================================================
# Load OOF data
# ============================================================
hv_df = pd.read_csv(os.path.join(AUDIT_DIR, "S4_1_HV_REGRESSION_OOF_PREDICTIONS.csv"))
bin_df = pd.read_csv(os.path.join(AUDIT_DIR, "S4_1_BINARY_OOF_PREDICTIONS.csv"))
pr_df = pd.read_csv(os.path.join(AUDIT_DIR, "S4_1_PHASE_RISK_OOF_PREDICTIONS.csv"))

# Average across seeds for per-sample predictions
hv_agg = hv_df.groupby("sample_id").agg({"y_true": "first", "y_pred": "mean"}).reset_index()
bin_agg = bin_df.groupby(["task", "sample_id"]).agg(
    {"y_true": "first", "y_score": "mean", "y_pred_0p5": "mean"}
).reset_index()
pr_agg = pr_df.groupby(["sample_id", "phase_label"]).agg(
    {"y_true": "first", "y_score": "mean", "y_pred_0p5": "mean"}
).reset_index()

print("Loaded OOF predictions", flush=True)
print(f"  HV reg: {len(hv_agg)} samples", flush=True)
print(f"  Binary: {len(bin_agg)} predictions across {bin_agg['task'].nunique()} tasks", flush=True)
print(f"  Phase-risk: {len(pr_agg)} predictions across {pr_agg['phase_label'].nunique()} labels", flush=True)

# ============================================================
# FIG 4A: HV regression parity-residual
# ============================================================
print("\n--- Fig 4a: HV regression ---", flush=True)

y = hv_agg["y_true"].to_numpy(float)
yp = hv_agg["y_pred"].to_numpy(float)
resid = yp - y

r2 = r2_score(y, yp)
mae = mean_absolute_error(y, yp)
rmse = np.sqrt(mean_squared_error(y, yp))
rho = spearmanr(y, yp).correlation

fig = plt.figure(figsize=(4.6, 4.6))
gs = GridSpec(3, 3, figure=fig, height_ratios=[0.55, 2.4, 0.75],
              width_ratios=[2.4, 0.18, 0.65], hspace=0.05, wspace=0.05)

ax_top = fig.add_subplot(gs[0, 0])
ax = fig.add_subplot(gs[1, 0])
ax_right = fig.add_subplot(gs[1, 2], sharey=ax)
ax_res = fig.add_subplot(gs[2, 0], sharex=ax)

# Main scatter
ax.scatter(y, yp, s=14, c=COL_OOF, alpha=0.60, edgecolor="none")

vmin = min(y.min(), yp.min())
vmax = max(y.max(), yp.max())
pad = 0.05 * (vmax - vmin)
vmin -= pad; vmax += pad

ax.plot([vmin, vmax], [vmin, vmax], "--", color="black", lw=0.8)
coef = np.polyfit(y, yp, 1)
xx = np.linspace(vmin, vmax, 200)
ax.plot(xx, coef[0]*xx + coef[1], color=COL_LINE, lw=1.1)

# Marginal histograms
bins = 22
ax_top.hist(y, bins=bins, color=COL_FILL, edgecolor="white", alpha=0.75)
ax_right.hist(yp, bins=bins, orientation="horizontal", color=COL_FILL, edgecolor="white", alpha=0.75)

# Residual plot
ax_res.scatter(y, resid, s=12, c=COL_OOF, alpha=0.55, edgecolor="none")
ax_res.axhline(0, color="black", lw=0.8, ls="--")

ax.set_xlim(vmin, vmax); ax.set_ylim(vmin, vmax)
ax.set_ylabel("Predicted HV")
ax_res.set_xlabel("Experimental HV")
ax_res.set_ylabel("Residual")

# Stats annotation
ax.text(0.04, 0.96,
        f"$R^2$ = {r2:.3f}\nMAE = {mae:.1f}\nRMSE = {rmse:.1f}\nSpearman $\\rho$ = {rho:.3f}",
        transform=ax.transAxes, va="top", ha="left", fontsize=7,
        bbox=dict(facecolor="white", edgecolor="none", alpha=0.80))

ax.set_title("HV regression", fontsize=9, fontweight="bold")
for a in [ax, ax_res]:
    a.grid(True, color=COL_GRID, lw=0.45, alpha=0.7)
    a.spines[["top", "right"]].set_visible(False)
for a in [ax_top, ax_right]:
    a.axis("off")

save_fig(fig, "fig4a_hv_regression_parity_residual")

# ============================================================
# FIG 4B-4E: Binary classifier diagnostics
# ============================================================
BIN_TASKS = ["HV-high", "YS-high", "UTS-high", "EL-good"]
BIN_NAMES = {
    "HV-high": "fig4b_hv_high_classifier_diagnostics",
    "YS-high": "fig4c_ys_high_classifier_diagnostics",
    "UTS-high": "fig4d_uts_high_classifier_diagnostics",
    "EL-good": "fig4e_el_good_classifier_diagnostics",
}

for task in BIN_TASKS:
    print(f"\n--- {BIN_NAMES[task]}: {task} ---", flush=True)

    df = bin_agg[bin_agg["task"] == task].copy()
    y = df["y_true"].astype(int).to_numpy()
    s = df["y_score"].astype(float).to_numpy()
    yp = (s >= 0.5).astype(int)

    prec, rec, _ = precision_recall_curve(y, s)
    fpr, tpr, _ = roc_curve(y, s)

    ap = average_precision_score(y, s)
    roc_auc = roc_auc_score(y, s)
    f1 = f1_score(y, yp, zero_division=0)
    p = precision_score(y, yp, zero_division=0)
    r = recall_score(y, yp, zero_division=0)
    prev = y.mean()

    fig, axes = plt.subplots(1, 3, figsize=(8.0, 2.35))

    # PR curve
    ax = axes[0]
    ax.plot(rec, prec, color=COL_OOF, lw=1.8)
    ax.axhline(prev, color="#999999", lw=0.8, ls="--")
    ax.set_xlabel("Recall"); ax.set_ylabel("Precision")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.02)
    ax.text(0.05, 0.08, f"PR-AUC = {ap:.3f}", transform=ax.transAxes, fontsize=7)
    ax.set_title("PR curve", fontsize=8, fontweight="bold")

    # ROC curve
    ax = axes[1]
    ax.plot(fpr, tpr, color=COL_TEST, lw=1.8)
    ax.plot([0, 1], [0, 1], color="#999999", lw=0.8, ls="--")
    ax.set_xlabel("False positive rate"); ax.set_ylabel("True positive rate")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.02)
    ax.text(0.05, 0.08, f"ROC-AUC = {roc_auc:.3f}", transform=ax.transAxes, fontsize=7)
    ax.set_title("ROC curve", fontsize=8, fontweight="bold")

    # Score distribution
    ax = axes[2]
    bins_s = np.linspace(0, 1, 24)
    ax.hist(s[y == 0], bins=bins_s, density=True, alpha=0.55, color=COL_NEG, label="negative")
    ax.hist(s[y == 1], bins=bins_s, density=True, alpha=0.55, color=COL_POS, label="positive")
    ax.axvline(0.5, color="black", lw=0.9, ls="--")
    ax.set_xlabel("Predicted score"); ax.set_ylabel("Density")
    ax.text(0.05, 0.95, f"F1 = {f1:.3f}\nP = {p:.3f}\nR = {r:.3f}",
            transform=ax.transAxes, va="top", fontsize=7)
    ax.legend(frameon=False, fontsize=6)
    ax.set_title("Score distribution", fontsize=8, fontweight="bold")

    for a in axes:
        a.grid(True, color=COL_GRID, lw=0.45, alpha=0.7)
        a.spines[["top", "right"]].set_visible(False)

    fig.suptitle(task, fontsize=9, fontweight="bold", y=1.03)
    fig.tight_layout()
    save_fig(fig, BIN_NAMES[task])

# ============================================================
# FIG 4F: phase-risk labelwise diagnostics
# ============================================================
print(f"\n--- Fig 4f: phase-risk ---", flush=True)

# Compute label-wise metrics from OOF
label_metrics = []
for label in sorted(pr_agg["phase_label"].unique()):
    sub = pr_agg[pr_agg["phase_label"] == label]
    y_lab = sub["y_true"].astype(int).to_numpy()
    s_lab = sub["y_score"].astype(float).to_numpy()
    prev_lab = y_lab.mean()

    if len(np.unique(y_lab)) < 2:
        label_metrics.append({
            "phase_label": label, "prevalence": prev_lab,
            "pr_auc": np.nan, "f1": np.nan, "status": "single_class"
        })
        continue

    pr_lab = average_precision_score(y_lab, s_lab)
    yp_lab = (s_lab >= 0.5).astype(int)
    f1_lab = f1_score(y_lab, yp_lab, zero_division=0)
    label_metrics.append({
        "phase_label": label, "prevalence": prev_lab,
        "pr_auc": pr_lab, "f1": f1_lab,
        "status": "ok" if prev_lab >= 0.10 else "low_prevalence"
    })

lab_df = pd.DataFrame(label_metrics)
lab_df = lab_df.sort_values("pr_auc", ascending=True, na_position="first")

# Micro PR-AUC
y_all = pr_agg["y_true"].astype(int).to_numpy().ravel()
s_all = pr_agg["y_score"].astype(float).to_numpy().ravel()
micro_pr_auc = average_precision_score(y_all, s_all)

fig = plt.figure(figsize=(8.5, 2.9))
gs = GridSpec(1, 3, figure=fig, wspace=0.35, left=0.06, right=0.96, top=0.82, bottom=0.18)

# Panel 1: label-wise PR-AUC bar
ax = fig.add_subplot(gs[0, 0])
colors_bar = ["#BDBDBD" if (row.prevalence < 0.10 or row.status != "ok")
              else "#8172B3" for _, row in lab_df.iterrows()]
labels = [r.replace("_present", "").replace("_", " ") for r in lab_df["phase_label"]]
pr_vals = lab_df["pr_auc"].to_numpy(float)
ax.barh(range(len(labels)), pr_vals, color=colors_bar, edgecolor="none")
for yi, val in enumerate(pr_vals):
    if not np.isnan(val):
        ax.text(val + 0.015, yi, f"{val:.3f}", va="center", fontsize=6)
ax.set_yticks(range(len(labels)))
ax.set_yticklabels(labels, fontsize=7)
ax.set_xlim(0, 1.08)
ax.set_xlabel("PR-AUC")
ax.set_title("Label-wise PR-AUC", fontsize=8, fontweight="bold")

# Panel 2: Prevalence vs PR-AUC
ax = fig.add_subplot(gs[0, 1])
prevs = lab_df["prevalence"].to_numpy(float)
ax.scatter(prevs, pr_vals, s=34, c="#8172B3", alpha=0.75, edgecolor="white", linewidth=0.4)
key_labels = ["L12_present", "B2_present", "Laves_present", "Sigma_present", "unknown_phase"]
for _, row in lab_df.iterrows():
    if row["phase_label"] in key_labels:
        lab_short = row["phase_label"].replace("_present", "").replace("unknown_phase", "Unknown")
        ax.text(row["prevalence"] + 0.008, row["pr_auc"], lab_short, fontsize=6, va="center")
ax.set_xlabel("Prevalence"); ax.set_ylabel("PR-AUC")
ax.set_xlim(0, max(prevs.max()*1.15, 0.12))
ax.set_ylim(0, 1.02)
ax.set_title("Prevalence effect", fontsize=8, fontweight="bold")

# Panel 3: Micro/macro summary
ax = fig.add_subplot(gs[0, 2])
ax.axis("off")
# Show a compact summary table with micro PR, label counts
text_lines = [
    f"micro PR-AUC = {micro_pr_auc:.3f}",
    "",
    "Labels (status):",
]
for _, row in lab_df.iterrows():
    lab_short = row["phase_label"].replace("_present", "").replace("_", " ")
    if row["status"] == "single_class":
        text_lines.append(f"{lab_short}: single-class")
    elif row["status"] == "low_prevalence":
        text_lines.append(f"{lab_short}: PR {row['pr_auc']:.2f}*")
    else:
        text_lines.append(f"{lab_short}: PR {row['pr_auc']:.3f}")
text_lines.append("")
text_lines.append("* low prevalence")
ax.text(0.05, 0.97, "\n".join(text_lines), va="top", fontsize=6.8, family="monospace",
        transform=ax.transAxes)
ax.set_title("Summary", fontsize=8, fontweight="bold")

for a in fig.axes:
    if a.axison:
        a.grid(True, color=COL_GRID, lw=0.45, alpha=0.7)
        a.spines[["top", "right"]].set_visible(False)

fig.suptitle("phase-risk", fontsize=9, fontweight="bold", y=1.02)
save_fig(fig, "fig4f_phase_risk_labelwise_diagnostics")

print("\n=== All 6 figures complete ===", flush=True)
