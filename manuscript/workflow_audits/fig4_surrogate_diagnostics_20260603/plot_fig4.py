"""
Fig.4: Task-wise surrogate performance and response-layer construction.
Panel (a): six frozen-model metric cards.
Panel (b): compact diagnostic metric heatmap.
Panel (c): task-to-evidence mapping strip.

All metrics from 03_full_benchmark_results.csv and 02_final_model_composition.csv.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
import os
import sys

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT_DIR = os.path.join(ROOT, "manuscript", "workflow_audits", "fig4_surrogate_diagnostics_20260603")
FIG_DIR = os.path.join(ROOT, "manuscript", "latex", "figures", "fig4")
os.makedirs(AUDIT_DIR, exist_ok=True)
os.makedirs(FIG_DIR, exist_ok=True)
print("Directories OK", flush=True)

# Task data
TASK_DATA = [
    {"task": "HV\nregression",    "model": "ExtraTrees\nRegressor",
     "pn": "R^2",   "pv": "0.818",
     "sn": "MAE",    "sv": "61.6",
     "tn": "Spearman rho", "tv": "0.899",
     "ev": "T1", "feat": 50,  "color": "#5B8DB8"},
    {"task": "HV-high",          "model": "RandomForest\nClassifier",
     "pn": "PR-AUC", "pv": "0.950",
     "sn": "ROC-AUC","sv": "0.963",
     "tn": "F1",     "tv": "0.862",
     "ev": "T1", "feat": 120, "color": "#5B8DB8"},
    {"task": "YS-high",          "model": "RandomForest\nClassifier",
     "pn": "PR-AUC", "pv": "0.895",
     "sn": "ROC-AUC","sv": "0.925",
     "tn": "F1",     "tv": "0.798",
     "ev": "T2", "feat": 135, "color": "#D79A52"},
    {"task": "UTS-high",         "model": "RandomForest\nClassifier",
     "pn": "PR-AUC", "pv": "0.870",
     "sn": "ROC-AUC","sv": "0.911",
     "tn": "F1",     "tv": "0.773",
     "ev": "T2", "feat": 137, "color": "#D79A52"},
    {"task": "EL-good",          "model": "RandomForest\nClassifier",
     "pn": "PR-AUC", "pv": "0.871",
     "sn": "ROC-AUC","sv": "0.857",
     "tn": "F1",     "tv": "0.777",
     "ev": "T3", "feat": 62,  "color": "#6FA87A"},
    {"task": "phase-risk",       "model": "ovr-RandomForest\nClassifier",
     "pn": "macro PR-AUC","pv": "0.859",
     "sn": "micro PR-AUC","sv": "0.925",
     "tn": "macro ROC","tv": "0.930",
     "ev": "T4", "feat": 148, "color": "#8172B3"},
]

HEAT_TASKS = ["HV regression", "HV-high", "YS-high", "UTS-high", "EL-good", "phase-risk"]
HEAT_ROWS = ["Primary\n(R^2 / PR-AUC)", "Discrimination\n(ROC-AUC / Spearman)", "Error / F1\n(MAE / F1 / micro PR)"]
HEAT_VALS = [
    [0.818, 0.950, 0.895, 0.870, 0.871, 0.859],
    [0.899, 0.963, 0.925, 0.911, 0.857, 0.930],
    [61.6,  0.862, 0.798, 0.773, 0.777, 0.925],
]
HEAT_TXT = [
    ["0.818", "0.950", "0.895", "0.870", "0.871", "0.859"],
    ["0.899", "0.963", "0.925", "0.911", "0.857", "0.930"],
    ["61.60", "0.862", "0.798", "0.773", "0.777", "0.925"],
]
print("Data OK", flush=True)

# Typography
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif"],
    "mathtext.fontset": "dejavuserif",
    "font.size": 8.5,
    "axes.titlesize": 9,
    "axes.labelsize": 8,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7.5,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})
CARD_BG = "#F5F6F8"
print("RC OK", flush=True)

# ============================================================
# Build figure using subplot2grid
# ============================================================
fig = plt.figure(figsize=(10.5, 8.5))
print("Fig created", flush=True)

# --- Panel (a): 2x3 metric cards using subplot2grid ---
card_positions = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
for idx, d in enumerate(TASK_DATA):
    row, col = card_positions[idx]
    # subplot2grid: rows=6, cols=24 grid for top 60% of figure
    ax = plt.subplot2grid((28, 24), (row * 8, col * 8), rowspan=7, colspan=7, fig=fig)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Card background
    rect = FancyBboxPatch((0.02, 0.02), 0.96, 0.96,
                          boxstyle="round,pad=0.04", facecolor=CARD_BG,
                          edgecolor=d["color"], linewidth=1.5, zorder=0,
                          transform=ax.transAxes)
    ax.add_patch(rect)

    # Evidence tag
    ax.text(0.93, 0.88, d["ev"], fontsize=10, fontweight="bold", color=d["color"],
            ha="right", va="top")

    # Task name
    ax.text(0.12, 0.88, d["task"], fontsize=9.5, fontweight="bold", color="#222",
            va="top", ha="left")

    # Model name
    ax.text(0.12, 0.70, d["model"], fontsize=7.2, color="#666", va="top", ha="left",
            linespacing=1.15)

    # Primary metric
    ax.text(0.12, 0.48, "%s = %s" % (d["pn"], d["pv"]),
            fontsize=11, fontweight="bold", color="#222", va="center", ha="left")

    # Secondary + tertiary
    ax.text(0.12, 0.28, "%s = %s     %s = %s" %
            (d["sn"], d["sv"], d["tn"], d["tv"]),
            fontsize=6.8, color="#555", va="center", ha="left")

    # Feature count
    ax.text(0.93, 0.08, "%d features" % d["feat"],
            fontsize=6.2, color="#999", ha="right", va="bottom")

fig.text(0.02, 0.975, "a", fontsize=12, fontweight="bold", ha="left", va="top")
print("Panel (a) done", flush=True)

# --- Panel (b): diagnostic heatmap ---
ax_b = plt.subplot2grid((28, 24), (17, 2), rowspan=4, colspan=20, fig=fig)
n_rows, n_cols = 3, 6

cell_colors = np.zeros((n_rows, n_cols, 3))
cmap = plt.cm.YlOrRd
for i in range(n_rows):
    row_vals = np.array(HEAT_VALS[i], dtype=float)
    if i == 2:
        norm_vals = np.array([0.35, 0.85, 0.78, 0.74, 0.74, 0.90])
    else:
        vmin, vmax = row_vals.min(), row_vals.max()
        rng = max(vmax - vmin, 0.001)
        norm_vals = (row_vals - vmin) / rng
    for j in range(n_cols):
        cell_colors[i, j] = cmap(norm_vals[j])[:3]

ax_b.imshow(cell_colors, aspect="auto", vmin=0, vmax=1)
ax_b.set_xticks(range(n_cols))
ax_b.set_xticklabels(HEAT_TASKS, fontsize=7.5, fontweight="bold")
ax_b.set_yticks(range(n_rows))
ax_b.set_yticklabels(HEAT_ROWS, fontsize=7.5)

for i in range(n_rows):
    for j in range(n_cols):
        ax_b.text(j, i, HEAT_TXT[i][j], ha="center", va="center",
                  fontsize=7.2, fontweight="bold", color="#222")

for i in range(n_rows + 1):
    ax_b.axhline(i - 0.5, color="white", linewidth=1.5)
for j in range(n_cols + 1):
    ax_b.axvline(j - 0.5, color="white", linewidth=1.5)

ax_b.spines[:].set_visible(False)
ax_b.tick_params(left=False, bottom=False)
ax_b.xaxis.set_ticks_position("top")
ax_b.xaxis.set_label_position("top")

fig.text(0.02, 0.585, "b", fontsize=12, fontweight="bold", ha="left", va="top")
print("Panel (b) done", flush=True)

# --- Panel (c): task-to-evidence mapping ---
ax_c = plt.subplot2grid((28, 24), (22, 0), rowspan=6, colspan=24, fig=fig)
ax_c.set_xlim(0, 10)
ax_c.set_ylim(0, 5.5)
ax_c.axis("off")

EVIDENCE = {
    "T1": {"label": "T1  hardness-benefit\n     response", "color": "#5B8DB8", "x": 1.7,
           "tasks": ["HV\nregression", "HV-high"]},
    "T2": {"label": "T2  strength-threshold\n     response", "color": "#D79A52", "x": 4.0,
           "tasks": ["YS-high", "UTS-high"]},
    "T3": {"label": "T3  ductility-safety\n     response", "color": "#6FA87A", "x": 6.3,
           "tasks": ["EL-good"]},
    "T4": {"label": "T4  phase-compatibility\n     response", "color": "#8172B3", "x": 8.0,
           "tasks": ["phase-risk"]},
}

TASK_POS = {
    "HV\nregression": 0.6, "HV-high": 2.2, "YS-high": 3.5,
    "UTS-high": 4.8, "EL-good": 6.3, "phase-risk": 8.0,
}

# Task boxes (top row)
for task, x_pos in TASK_POS.items():
    tc = "#8C8C8C"
    for key, info in EVIDENCE.items():
        if task in info["tasks"]:
            tc = info["color"]
            break
    rect = FancyBboxPatch((x_pos - 0.65, 4.3), 1.3, 1.0,
                          boxstyle="round,pad=0.06", facecolor="white",
                          edgecolor=tc, linewidth=1.5, zorder=2)
    ax_c.add_patch(rect)
    ax_c.text(x_pos, 4.8, task, fontsize=7, fontweight="bold", color="#222",
              ha="center", va="center", zorder=3)

# Evidence boxes (bottom row)
for key, info in EVIDENCE.items():
    x_pos = info["x"]
    rect = FancyBboxPatch((x_pos - 0.82, 0.8), 1.64, 2.0,
                          boxstyle="round,pad=0.08", facecolor=info["color"],
                          edgecolor=info["color"], linewidth=0, alpha=0.15, zorder=1)
    ax_c.add_patch(rect)
    rect2 = FancyBboxPatch((x_pos - 0.82, 0.8), 1.64, 2.0,
                           boxstyle="round,pad=0.08", facecolor="none",
                           edgecolor=info["color"], linewidth=1.8, zorder=2)
    ax_c.add_patch(rect2)
    ax_c.text(x_pos, 1.8, info["label"], fontsize=7.8, fontweight="bold",
              color=info["color"], ha="center", va="center", zorder=3, linespacing=1.3)

# T5 box
t5_x = 9.3
rect = FancyBboxPatch((t5_x - 0.55, 0.8), 1.1, 2.0,
                      boxstyle="round,pad=0.08", facecolor="#8C8C8C",
                      edgecolor="#8C8C8C", linewidth=0, alpha=0.12, zorder=1)
ax_c.add_patch(rect)
rect2 = FancyBboxPatch((t5_x - 0.55, 0.8), 1.1, 2.0,
                       boxstyle="round,pad=0.08", facecolor="none",
                       edgecolor="#8C8C8C", linewidth=1.8, zorder=2)
ax_c.add_patch(rect2)
ax_c.text(t5_x, 1.8, "T5  boundary-evidence\n     signal", fontsize=7.8,
          fontweight="bold", color="#8C8C8C", ha="center", va="center",
          zorder=3, linespacing=1.3)

# Connectors
CONNS = [
    ("HV\nregression", "T1"), ("HV-high", "T1"),
    ("YS-high", "T2"), ("UTS-high", "T2"),
    ("EL-good", "T3"),
    ("phase-risk", "T4"),
]
for task, ev_key in CONNS:
    tx = TASK_POS[task]
    ex = EVIDENCE[ev_key]["x"]
    ec = EVIDENCE[ev_key]["color"]
    ax_c.annotate("", xy=(ex, 3.0), xytext=(tx, 4.2),
                  arrowprops=dict(arrowstyle="->", color=ec, lw=1.2,
                                  connectionstyle="arc3,rad=0.15", alpha=0.7),
                  zorder=1)

# T5 dashed connector
ax_c.annotate("", xy=(t5_x, 3.0), xytext=(7.1, 4.8),
              arrowprops=dict(arrowstyle="->", color="#8C8C8C", lw=1.2,
                              connectionstyle="arc3,rad=-0.2", alpha=0.5,
                              linestyle="dashed"), zorder=0)

# Labels
ax_c.text(5.0, 5.3, "task-wise surrogate outputs", fontsize=8.5,
          fontweight="bold", color="#444", ha="center", va="bottom")
ax_c.text(5.0, 3.2, "evidence-line response layer", fontsize=8.5,
          fontweight="bold", color="#444", ha="center", va="top")
ax_c.text(9.3, 0.4, "(applicability-domain)", fontsize=6.2,
          color="#999", ha="center", va="top", style="italic")

fig.text(0.02, 0.385, "c", fontsize=12, fontweight="bold", ha="left", va="top")
print("Panel (c) done", flush=True)

# --- Save ---
NAME = "fig4_surrogate_performance_readiness"
for fmt, dpi in [("pdf", 300), ("svg", 300), ("png", 300)]:
    out_path = os.path.join(FIG_DIR, "%s.%s" % (NAME, fmt))
    fig.savefig(out_path, dpi=dpi, bbox_inches="tight")
    fig.savefig(os.path.join(AUDIT_DIR, "%s.%s" % (NAME, fmt)), dpi=dpi, bbox_inches="tight")
    print("Saved %s" % out_path, flush=True)

plt.close(fig)
print("Fig.4 complete.", flush=True)
