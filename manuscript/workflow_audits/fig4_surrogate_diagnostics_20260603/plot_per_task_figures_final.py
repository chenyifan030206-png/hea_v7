"""
S4.1 per-task diagnostic figures — FINAL version.

Key fixes vs v2/v3:
  - ALL panel letters (a, b, c, d) removed from titles and annotations.
  - HV regression: KDE overlay on marginal histograms, refined residual.
  - Binary: 2x2 panels (PR, ROC, Calibration, Confusion matrix), clean titles.
  - Phase-risk: label-wise PR-AUC + prevalence bars + prevalence scatter +
    micro-average performance (ROC as twin-axis, not a separate big panel).

Reuses existing OOF predictions. No model changes.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
import pandas as pd
import os

from sklearn.metrics import (
    r2_score, mean_absolute_error, mean_squared_error,
    average_precision_score, roc_auc_score, f1_score,
    precision_score, recall_score,
    precision_recall_curve, roc_curve, confusion_matrix, brier_score_loss,
)
from sklearn.calibration import calibration_curve
from scipy.stats import spearmanr
# gaussian_kde may be unavailable in some scipy builds; fall back to hist-only

def _simple_kde(data, x_grid, bw=None):
    """Manual Gaussian KDE to avoid scipy.stats.gaussian_kde issues."""
    n = len(data)
    if bw is None:
        bw = 1.06 * np.std(data) * n ** (-0.2)
    # compute via broadcasting on grid
    diff = (x_grid[:, None] - data[None, :]) / bw
    dens = np.mean(np.exp(-0.5 * diff ** 2), axis=1) / (bw * np.sqrt(2 * np.pi))
    return dens


BASE = r"C:\Users\user\Desktop\科研小论文\hea_v7"
IN_DIR = os.path.join(BASE, "manuscript", "latex", "drafts",
                      "s4_1_surrogate_performance_diagnostics_20260603")
OUT_DIR = os.path.join(BASE, "manuscript", "latex", "figures", "fig4",
                       "per_task_diagnostics_final")
os.makedirs(OUT_DIR, exist_ok=True)

# ---- Global style ----
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 7,
    "axes.titlesize": 8,
    "axes.labelsize": 7,
    "xtick.labelsize": 6,
    "ytick.labelsize": 6,
    "legend.fontsize": 6,
    "axes.linewidth": 0.8,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.dpi": 600,
    "savefig.bbox": "tight",
})

COL_BLUE       = "#4C72B0"
COL_LIGHT_BLUE = "#5B8DB8"
COL_ORANGE     = "#DD8452"
COL_GREEN      = "#55A868"
COL_PURPLE     = "#8172B3"
COL_GRAY       = "#BDBDBD"
COL_HIST       = "#C9CDD2"
COL_DARK       = "#222222"
COL_GRID       = "#DADADA"
COL_KDE        = "#8A8F96"

def save_fig(fig, name):
    for fmt in ["pdf", "png", "svg"]:
        p = os.path.join(OUT_DIR, f"{name}.{fmt}")
        fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    print(f"  {name}.* saved", flush=True)

# ---- Load OOF data ----
hv_df  = pd.read_csv(os.path.join(IN_DIR, "S4_1_HV_REGRESSION_OOF_PREDICTIONS.csv"))
bin_df = pd.read_csv(os.path.join(IN_DIR, "S4_1_BINARY_OOF_PREDICTIONS.csv"))
pr_df  = pd.read_csv(os.path.join(IN_DIR, "S4_1_PHASE_RISK_OOF_PREDICTIONS.csv"))
pr_lab = pd.read_csv(os.path.join(IN_DIR, "S4_1_PHASE_RISK_LABELWISE_METRICS.csv"))

# Average across seeds
hv_agg = hv_df.groupby("sample_id").agg({"y_true": "first", "y_pred": "mean"}).reset_index()
bin_agg = bin_df.groupby(["task", "sample_id"]).agg(
    {"y_true": "first", "y_score": "mean", "y_pred_0p5": "mean"}).reset_index()
pr_agg = pr_df.groupby(["sample_id", "phase_label"]).agg(
    {"y_true": "first", "y_score": "mean", "y_pred_0p5": "mean"}).reset_index()

print("Loaded OOF data", flush=True)

# ================================================================
# FIG 4A: HV regression — parity + residual FINAL
# ================================================================
print("\n--- fig4a: HV regression final ---", flush=True)

y   = hv_agg["y_true"].to_numpy(float)
yp  = hv_agg["y_pred"].to_numpy(float)
res = yp - y

r2   = r2_score(y, yp)
mae  = mean_absolute_error(y, yp)
rmse = np.sqrt(mean_squared_error(y, yp))
rho  = spearmanr(y, yp).correlation

fig = plt.figure(figsize=(4.15, 4.85))
gs = GridSpec(3, 3, figure=fig,
              height_ratios=[0.48, 2.55, 0.82],
              width_ratios=[2.55, 0.05, 0.58],
              hspace=0.05, wspace=0.04)

ax_top   = fig.add_subplot(gs[0, 0])
ax       = fig.add_subplot(gs[1, 0])
ax_right = fig.add_subplot(gs[1, 2], sharey=ax)
ax_res   = fig.add_subplot(gs[2, 0], sharex=ax)

vmin = min(y.min(), yp.min())
vmax = max(y.max(), yp.max())
pad  = 0.065 * (vmax - vmin)
vmin -= pad; vmax += pad

# --- Main scatter ---
ax.scatter(y, yp, s=13, color=COL_LIGHT_BLUE, alpha=0.58,
           edgecolor="none", label="OOF prediction")
ax.plot([vmin, vmax], [vmin, vmax], "--", color="black", lw=0.9)
coef = np.polyfit(y, yp, 1)
xx = np.linspace(vmin, vmax, 300)
ax.plot(xx, coef[0]*xx + coef[1], color=COL_DARK, lw=1.25)
ax.set_xlim(vmin, vmax); ax.set_ylim(vmin, vmax)
ax.set_ylabel("Predicted HV")
ax.tick_params(labelbottom=False)
ax.grid(True, color=COL_GRID, lw=0.45, alpha=0.75)
ax.legend(frameon=False, loc="lower right", fontsize=5.8, handlelength=1.2)

# Metrics inset
metric_text = (
    f"$R^2$ = {r2:.3f}\n"
    f"MAE = {mae:.1f}\n"
    f"RMSE = {rmse:.1f}\n"
    f"Spearman $\\rho$ = {rho:.3f}"
)
ax.text(0.045, 0.955, metric_text, transform=ax.transAxes,
        ha="left", va="top", fontsize=7,
        bbox=dict(facecolor="white", edgecolor="none", alpha=0.84, pad=2.0))

# --- Top histogram + KDE ---
bins = 26
cnts, edges, _ = ax_top.hist(y, bins=bins, color=COL_HIST,
                              edgecolor="white", linewidth=0.35, alpha=0.80)
try:
    xs = np.linspace(vmin, vmax, 300)
    dens = _simple_kde(y, xs)
    dens_s = dens / dens.max() * cnts.max() * 0.95
    ax_top.plot(xs, dens_s, color=COL_KDE, lw=1.0)
except Exception:
    pass
ax_top.set_xlim(vmin, vmax); ax_top.axis("off")

# --- Right histogram + KDE ---
cnts_r, edges_r, _ = ax_right.hist(yp, bins=bins, orientation="horizontal",
                                    color=COL_HIST, edgecolor="white",
                                    linewidth=0.35, alpha=0.80)
try:
    ys = np.linspace(vmin, vmax, 300)
    dens_y = _simple_kde(yp, ys)
    dens_ys = dens_y / dens_y.max() * cnts_r.max() * 0.95
    ax_right.plot(dens_ys, ys, color=COL_KDE, lw=1.0)
except Exception:
    pass
ax_right.set_ylim(vmin, vmax); ax_right.axis("off")

# --- Residual ---
rmin = res.min(); rmax = res.max()
rpad = 0.08 * (rmax - rmin) if rmax > rmin else 1.0
ax_res.scatter(y, res, s=11, color=COL_LIGHT_BLUE, alpha=0.52, edgecolor="none")
ax_res.axhline(0, color="black", ls="--", lw=0.9)
ax_res.set_xlim(vmin, vmax)
ax_res.set_ylim(rmin - rpad, rmax + rpad)
ax_res.set_xlabel("Experimental HV")
ax_res.set_ylabel("Residual")
ax_res.grid(True, color=COL_GRID, lw=0.45, alpha=0.75)
# small residual metrics
ax_res.text(0.98, 0.92, f"MAE = {mae:.1f}\nRMSE = {rmse:.1f}",
            transform=ax_res.transAxes, ha="right", va="top", fontsize=6.2,
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.78, pad=1.5))

for a in [ax, ax_res]:
    a.spines["top"].set_visible(False)
    a.spines["right"].set_visible(False)

fig.suptitle("HV regression", y=0.985, fontsize=9, fontweight="bold")
fig.subplots_adjust(left=0.15, right=0.965, bottom=0.10, top=0.925)
save_fig(fig, "fig4a_hv_regression_parity_residual_final")

# ================================================================
# FIGS 4B-4E: Binary classifier diagnostics FINAL
#   Panels: Precision-recall | ROC | Calibration | Confusion matrix
#   NO panel letters.
# ================================================================
BIN_TASKS = ["HV-high", "YS-high", "UTS-high", "EL-good"]
BIN_FNAMES = {
    "HV-high":  "fig4_hv_high_classifier_diagnostics_final",
    "YS-high":  "fig4_ys_high_classifier_diagnostics_final",
    "UTS-high": "fig4_uts_high_classifier_diagnostics_final",
    "EL-good":  "fig4_el_good_classifier_diagnostics_final",
}

for task in BIN_TASKS:
    print(f"\n--- {BIN_FNAMES[task]}: {task} ---", flush=True)

    df = bin_agg[bin_agg["task"] == task].copy()
    yt = df["y_true"].astype(int).to_numpy()
    sc = df["y_score"].astype(float).to_numpy()
    yp = (sc >= 0.5).astype(int)

    prec, rec, _ = precision_recall_curve(yt, sc)
    fpr, tpr, _ = roc_curve(yt, sc)

    ap    = average_precision_score(yt, sc)
    roc   = roc_auc_score(yt, sc)
    f1    = f1_score(yt, yp, zero_division=0)
    ppv   = precision_score(yt, yp, zero_division=0)
    sens  = recall_score(yt, yp, zero_division=0)
    prev  = yt.mean()
    brier = brier_score_loss(yt, sc)

    cm = confusion_matrix(yt, yp, labels=[0, 1])
    cm_norm = cm / cm.sum(axis=1, keepdims=True)

    fig, axes = plt.subplots(2, 2, figsize=(4.9, 4.25))

    # -- Precision-recall --
    ax = axes[0, 0]
    ax.step(rec, prec, where="post", color=COL_BLUE, lw=1.6)
    ax.axhline(prev, color="#999999", ls="--", lw=0.8)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.02)
    ax.set_xlabel("Recall"); ax.set_ylabel("Precision")
    ax.text(0.05, 0.08, f"PR-AUC = {ap:.3f}", transform=ax.transAxes, fontsize=7)
    ax.set_title("Precision-recall", fontweight="bold")

    # -- ROC --
    ax = axes[0, 1]
    ax.plot(fpr, tpr, color=COL_ORANGE, lw=1.6)
    ax.plot([0, 1], [0, 1], color="#999999", ls="--", lw=0.8)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.02)
    ax.set_xlabel("False positive rate"); ax.set_ylabel("True positive rate")
    ax.text(0.05, 0.08, f"ROC-AUC = {roc:.3f}", transform=ax.transAxes, fontsize=7)
    ax.set_title("ROC", fontweight="bold")

    # -- Calibration + histogram inset --
    ax = axes[1, 0]
    prob_true, prob_pred = calibration_curve(yt, sc, n_bins=8, strategy="quantile")
    ax.plot([0, 1], [0, 1], color="#999999", ls="--", lw=0.8)
    ax.plot(prob_pred, prob_true, marker="o", ms=3.2, color=COL_GREEN, lw=1.2)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.02)
    ax.set_xlabel("Mean predicted score"); ax.set_ylabel("Fraction positive")
    ax.text(0.05, 0.08, f"Brier = {brier:.3f}", transform=ax.transAxes, fontsize=7)
    ax.set_title("Calibration", fontweight="bold")

    # score histogram inset
    ins = ax.inset_axes([0.58, 0.16, 0.35, 0.22])
    bins_h = np.linspace(0, 1, 18)
    ins.hist(sc[yt == 0], bins=bins_h, color=COL_BLUE, alpha=0.45, density=True,
             label="neg")
    ins.hist(sc[yt == 1], bins=bins_h, color=COL_ORANGE, alpha=0.45, density=True,
             label="pos")
    ins.axvline(0.5, color="black", lw=0.7, ls="--")
    ins.set_xticks([0, 0.5, 1]); ins.set_yticks([])
    ins.set_title("score", fontsize=5.5, pad=1)
    for sp in ins.spines.values():
        sp.set_linewidth(0.5)
    # tiny legend for neg/pos colors
    from matplotlib.patches import Patch
    ins.legend(handles=[Patch(facecolor=COL_BLUE, alpha=0.45, label="neg"),
                        Patch(facecolor=COL_ORANGE, alpha=0.45, label="pos")],
               fontsize=4.5, loc="upper left", handlelength=1.0,
               borderpad=0.3, labelspacing=0.3, frameon=False)

    # -- Confusion matrix --
    ax = axes[1, 1]
    im = ax.imshow(cm_norm, cmap="Blues", vmin=0, vmax=1)
    ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
    ax.set_xticklabels(["neg", "pos"]); ax.set_yticklabels(["neg", "pos"])
    ax.set_xlabel("Predicted"); ax.set_ylabel("True")
    ax.set_title("Confusion matrix", fontweight="bold")
    for i in range(2):
        for j in range(2):
            val = cm_norm[i, j]; cnt = cm[i, j]
            color = "white" if val > 0.55 else "#222222"
            ax.text(j, i, f"{val*100:.0f}%\n(n={cnt})",
                    ha="center", va="center", fontsize=6.2, color=color)

    # metrics line inside confusion matrix panel at bottom
    ax.text(0.5, -0.30,
            f"threshold = 0.5    F1 = {f1:.3f}    P = {ppv:.3f}    R = {sens:.3f}",
            transform=ax.transAxes, ha="center", va="top", fontsize=6.2)

    for ax_row in axes.flat:
        ax_row.grid(True, color=COL_GRID, lw=0.45, alpha=0.75)
        ax_row.spines["top"].set_visible(False)
        ax_row.spines["right"].set_visible(False)

    fig.suptitle(task, y=0.985, fontsize=9, fontweight="bold")
    fig.subplots_adjust(left=0.11, right=0.98, bottom=0.12, top=0.90,
                        wspace=0.38, hspace=0.46)
    save_fig(fig, BIN_FNAMES[task])

# ================================================================
# FIG 4F: phase-risk labelwise diagnostics FINAL
#   Panels: Label-wise PR-AUC | Label prevalence | Prevalence effect |
#           Micro-average performance
#   NO panel letters.  NO sealed macro PR-AUC in titles.
# ================================================================
print(f"\n--- fig4f: phase-risk final ---", flush=True)

m = pr_lab.copy()
m["short_label"] = m["phase_label"].str.replace("_present", "").str.replace("_", " ")
m["low_prev"]    = m["prevalence"] < 0.10

# Sort by PR-AUC descending for bar display
m_pr = m.sort_values("pr_auc_mean", ascending=True)

# Global micro/macro from OOF
y_all = pr_agg["y_true"].astype(int).to_numpy().ravel()
s_all = pr_agg["y_score"].astype(float).to_numpy().ravel()
micro_pr  = average_precision_score(y_all, s_all)
micro_roc = roc_auc_score(y_all, s_all)
prev_all  = y_all.mean()

label_prs = []
for lab in m["phase_label"]:
    sub = pr_agg[pr_agg["phase_label"] == lab]
    yl = sub["y_true"].astype(int).to_numpy()
    sl = sub["y_score"].astype(float).to_numpy()
    if len(np.unique(yl)) >= 2:
        label_prs.append(average_precision_score(yl, sl))
macro_pr_oof = np.nanmean(label_prs)

fig = plt.figure(figsize=(5.6, 4.55))
gs = GridSpec(2, 2, figure=fig, wspace=0.42, hspace=0.48,
              left=0.14, right=0.96, bottom=0.11, top=0.90)

# (a) Label-wise PR-AUC
ax = fig.add_subplot(gs[0, 0])
colors = [COL_GRAY if lp else COL_PURPLE for lp in m_pr["low_prev"]]
ax.barh(m_pr["short_label"], m_pr["pr_auc_mean"], color=colors, edgecolor="none")
for yi, (_, row) in enumerate(m_pr.iterrows()):
    ax.text(row["pr_auc_mean"] + 0.015, yi, f"{row['pr_auc_mean']:.3f}",
            va="center", fontsize=6)
ax.set_xlim(0, 1.05)
ax.set_xlabel("PR-AUC")
ax.set_title("Label-wise PR-AUC", fontweight="bold")

# (b) Label prevalence
ax = fig.add_subplot(gs[0, 1])
# same row order as PR-AUC panel
ax.barh(m_pr["short_label"], m_pr["prevalence"], color=COL_HIST, edgecolor="white",
        linewidth=0.3)
for yi, (_, row) in enumerate(m_pr.iterrows()):
    ax.text(row["prevalence"] + 0.008, yi, f"{row['prevalence']:.3f}",
            va="center", fontsize=6)
ax.set_xlim(0, max(m["prevalence"].max() * 1.18, 0.12))
ax.set_xlabel("Prevalence")
ax.set_title("Label prevalence", fontweight="bold")

# (c) Prevalence effect
ax = fig.add_subplot(gs[1, 0])
sz = np.where(m["low_prev"], 24, 36)
cl = np.where(m["low_prev"], COL_GRAY, COL_PURPLE)
ax.scatter(m["prevalence"], m["pr_auc_mean"], s=sz, c=cl,
           alpha=0.80, edgecolor="white", linewidth=0.4)
key_labs = ["L12", "B2", "Laves", "Unknown", "Sigma"]
for _, row in m.iterrows():
    lab = row["short_label"]
    if lab in key_labs:
        ax.text(row["prevalence"] + 0.008, row["pr_auc_mean"],
                lab, fontsize=6, va="center")
ax.set_xlabel("Prevalence"); ax.set_ylabel("PR-AUC")
ax.set_xlim(0, max(0.12, m["prevalence"].max() * 1.15))
ax.set_ylim(0, 1.03)
ax.set_title("Prevalence effect", fontweight="bold")

# (d) Micro-average performance — PR curve main, ROC as twin axis
ax = fig.add_subplot(gs[1, 1])
prec_m, rec_m, _ = precision_recall_curve(y_all, s_all)
fpr_m, tpr_m, _ = roc_curve(y_all, s_all)

ax.step(rec_m, prec_m, where="post", color=COL_BLUE, lw=1.4,
        label=f"micro PR = {micro_pr:.3f}")
ax.axhline(prev_all, color="#999999", lw=0.75, ls="--")
ax.set_xlim(0, 1); ax.set_ylim(0, 1.03)
ax.set_xlabel("Recall / FPR"); ax.set_ylabel("Precision / TPR")
ax.set_title("Micro-average performance", fontweight="bold")

ax2 = ax.twinx()
ax2.plot(fpr_m, tpr_m, color=COL_ORANGE, lw=1.2,
         label=f"micro ROC = {micro_roc:.3f}")
ax2.set_ylim(0, 1.03); ax2.set_yticks([])

lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2,
          frameon=False, loc="lower right", fontsize=5.8)

# Small OOF macro note (NOT the sealed value)
ax.text(0.05, 0.18, f"OOF macro PR-AUC = {macro_pr_oof:.3f}",
        transform=ax.transAxes, fontsize=6, color="#777777")

for a in fig.axes:
    if hasattr(a, 'grid') and a.axison:
        a.grid(True, color=COL_GRID, lw=0.45, alpha=0.75)
        a.spines["top"].set_visible(False)
        a.spines["right"].set_visible(False)

fig.suptitle("phase-risk", y=0.985, fontsize=9, fontweight="bold")
save_fig(fig, "fig4f_phase_risk_labelwise_diagnostics_final")

print("\n=== All 6 final figures complete ===", flush=True)
