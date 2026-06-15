"""
Fig.4: Task-wise surrogate performance and response-layer construction.
Panel (a): six frozen-model metric cards.
Panel (b): compact diagnostic metric heatmap.
Panel (c): task-to-evidence mapping strip.

No per-sample OOF predictions available — heatmap used for compact diagnostics.
All metrics from 03_full_benchmark_results.csv (per-seed mean) and 02_final_model_composition.csv (sealed).
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.lines as mlines
from matplotlib.patches import FancyBboxPatch
import numpy as np, pandas as pd, os

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT_DIR = os.path.join(ROOT, "manuscript", "workflow_audits", "fig4_surrogate_diagnostics_20260603")
FIG_DIR = os.path.join(ROOT, "manuscript", "latex", "figures", "fig4")
DRAFT_DIR = os.path.join(ROOT, "manuscript", "latex", "drafts", "s4_1_surrogate_performance_diagnostics_20260603")
os.makedirs(AUDIT_DIR, exist_ok=True); os.makedirs(FIG_DIR, exist_ok=True)

# ============================================================
# Data: sealed primary values + diagnostic secondary values
# ============================================================
# Sealed from 02_final_model_composition.csv
# Diagnostic from 03_full_benchmark_results.csv per-seed mean

TASK_DATA = [
    {"task": "HV\nregression", "model": "ExtraTrees\nRegressor",
     "prim_name": "R"+chr(0x00B2), "prim_val": "0.818",
     "sec_name": "MAE", "sec_val": "61.6",
     "ter_name": "Spearman " + chr(0x03C1), "ter_val": "0.899",
     "evidence": "T"+chr(0x2081), "feat": 50, "color": "#5B8DB8"},
    {"task": "HV-high", "model": "RandomForest\nClassifier",
     "prim_name": "PR-AUC", "prim_val": "0.950",
     "sec_name": "ROC-AUC", "sec_val": "0.963",
     "ter_name": "F"+chr(0x2081), "ter_val": "0.862",
     "evidence": "T"+chr(0x2081), "feat": 120, "color": "#5B8DB8"},
    {"task": "YS-high", "model": "RandomForest\nClassifier",
     "prim_name": "PR-AUC", "prim_val": "0.895",
     "sec_name": "ROC-AUC", "sec_val": "0.925",
     "ter_name": "F"+chr(0x2081), "ter_val": "0.798",
     "evidence": "T"+chr(0x2082), "feat": 135, "color": "#D79A52"},
    {"task": "UTS-high", "model": "RandomForest\nClassifier",
     "prim_name": "PR-AUC", "prim_val": "0.870",
     "sec_name": "ROC-AUC", "sec_val": "0.911",
     "ter_name": "F"+chr(0x2081), "ter_val": "0.773",
     "evidence": "T"+chr(0x2082), "feat": 137, "color": "#D79A52"},
    {"task": "EL-good", "model": "RandomForest\nClassifier",
     "prim_name": "PR-AUC", "prim_val": "0.871",
     "sec_name": "ROC-AUC", "sec_val": "0.857",
     "ter_name": "F"+chr(0x2081), "ter_val": "0.777",
     "evidence": "T"+chr(0x2083), "feat": 62, "color": "#6FA87A"},
    {"task": "phase-risk", "model": "ovr-RandomForest\nClassifier",
     "prim_name": "macro PR-AUC", "prim_val": "0.859",
     "sec_name": "micro PR-AUC", "sec_val": "0.925",
     "ter_name": "macro ROC", "ter_val": "0.930",
     "evidence": "T"+chr(0x2084), "feat": 148, "color": "#8172B3"},
]

HEATMAP_DATA = {
    "tasks": ["HV regression", "HV-high", "YS-high", "UTS-high", "EL-good", "phase-risk"],
    "metrics": [
        ("R² / PR-AUC", [0.818, 0.950, 0.895, 0.870, 0.871, 0.859]),
        ("ROC-AUC /\nSpearman ρ", [0.899, 0.963, 0.925, 0.911, 0.857, 0.930]),
        ("MAE / F₁", [61.6, 0.862, 0.798, 0.773, 0.777, 0.925]),
    ],
    "metric_types": ["Primary", "Discrimination", "Error / F₁"],
}

# ============================================================
# Typography
# ============================================================
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.style": "normal", "font.weight": "normal",
    "mathtext.fontset": "dejavuserif", "mathtext.default": "rm",
    "font.size": 8.5,
    "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7.5,
    "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 300, "savefig.bbox": "tight",
})

CARD_BG = "#F5F6F8"
CARD_EDGE = "#CCCCCC"

# ============================================================
# Main figure
# ============================================================
fig = plt.figure(figsize=(10.5, 8.5))

# --- Panel (a): metric cards (top row, 2x3 grid via subgrid) ---
gs_a = fig.add_gridspec(2, 3, left=0.04, right=0.96, top=0.97, bottom=0.62,
                         hspace=0.28, wspace=0.18)

for idx, d in enumerate(TASK_DATA):
    row, col = divmod(idx, 3)
    ax = fig.add_subplot(gs_a[row, col])
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis("off")

    # Card background
    rect = FancyBboxPatch((0.02, 0.02), 0.96, 0.96,
                          boxstyle="round,pad=0.04", facecolor=CARD_BG,
                          edgecolor=d["color"], linewidth=1.5, zorder=0)
    ax.add_patch(rect)

    # Evidence tag (top-right)
    ax.text(0.93, 0.88, d["evidence"], transform=ax.transAxes,
            fontsize=10, fontweight="bold", color=d["color"],
            ha="right", va="top")

    # Task name (top-left)
    ax.text(0.12, 0.88, d["task"], transform=ax.transAxes,
            fontsize=9.5, fontweight="bold", color="#222", va="top", ha="left")

    # Model name (below task)
    ax.text(0.12, 0.70, d["model"], transform=ax.transAxes,
            fontsize=7.2, color="#666", va="top", ha="left",
            linespacing=1.15)

    # Primary metric (large)
    ax.text(0.12, 0.48, f'{d["prim_name"]} = {d["prim_val"]}', transform=ax.transAxes,
            fontsize=11, fontweight="bold", color="#222", va="center", ha="left")

    # Secondary + tertiary metrics (smaller, below primary)
    ax.text(0.12, 0.28,
            f'{d["sec_name"]} = {d["sec_val"]}     {d["ter_name"]} = {d["ter_val"]}',
            transform=ax.transAxes,
            fontsize=6.8, color="#555", va="center", ha="left")

    # Feature count (bottom-right)
    ax.text(0.93, 0.08, f'{d["feat"]} features', transform=ax.transAxes,
            fontsize=6.2, color="#999", ha="right", va="bottom")

# Panel (a) label
fig.text(0.02, 0.975, "a", fontsize=12, fontweight="bold", ha="left", va="top")

# --- Panel (b): compact diagnostic heatmap (middle) ---
gs_b = fig.add_gridspec(1, 1, left=0.08, right=0.92, top=0.56, bottom=0.42)
ax_b = fig.add_subplot(gs_b[0, 0])

n_rows = len(HEATMAP_DATA["metrics"])
n_cols = len(HEATMAP_DATA["tasks"])

cell_values = np.array([row for row in HEATMAP_DATA["metrics"][1]])
_text_values = [
    [f'{v:.3f}' for v in HEATMAP_DATA["metrics"][0]],
    [f'{v:.3f}' for v in HEATMAP_DATA["metrics"][1]],
    [f'{v:.2f}' if v > 1 else f'{v:.3f}' for v in HEATMAP_DATA["metrics"][2]],
]

# Normalize each row independently for color
from matplotlib.colors import Normalize
cell_colors = np.zeros((n_rows, n_cols, 3))
for i in range(n_rows):
    row_vals = np.array(HEATMAP_DATA["metrics"][i])
    if i == 2:  # MAE row (lower is better) or mixed row
        # For row 2: HV regression MAE=61.6, others are F1 < 1
        # Normalize MAE separately from F1 values
        norm_vals = np.array([61.6, 0.862, 0.798, 0.773, 0.777, 0.925])
        # For heatmap display, color by how "good" the value is
        # MAE: lower better; F1: higher better
        norm_colors = np.zeros(n_cols)
        norm_colors[0] = 0.4  # MAE=61.6 — neutral
        norm_colors[1] = 0.85  # F1=0.862 — good
        norm_colors[2] = 0.78  # F1=0.798 — decent
        norm_colors[3] = 0.74  # F1=0.773 — moderate
        norm_colors[4] = 0.74  # F1=0.777 — moderate
        norm_colors[5] = 0.90  # micro PR-AUC=0.925 — good
        cmap = plt.cm.YlOrRd
    else:
        vmin, vmax = row_vals.min(), row_vals.max()
        norm_colors = (row_vals - vmin) / (vmax - vmin + 0.001)
        cmap = plt.cm.YlOrRd

    for j in range(n_cols):
        cell_colors[i, j] = cmap(norm_colors[j])

im = ax_b.imshow(cell_colors, aspect="auto", cmap="YlOrRd", vmin=0, vmax=1)

ax_b.set_xticks(range(n_cols))
ax_b.set_xticklabels(HEATMAP_DATA["tasks"], fontsize=7.5, rotation=0,
                      fontweight="bold")
ax_b.set_yticks(range(n_rows))
ax_b.set_yticklabels(HEATMAP_DATA["metric_types"], fontsize=7.5)

for i in range(n_rows):
    for j in range(n_cols):
        val = _text_values[i][j]
        ax_b.text(j, i, val, ha="center", va="center", fontsize=7.2,
                  fontweight="bold", color="#222")

# Subtle grid
for i in range(n_rows + 1):
    ax_b.axhline(i - 0.5, color="white", linewidth=1.5)
for j in range(n_cols + 1):
    ax_b.axvline(j - 0.5, color="white", linewidth=1.5)

ax_b.spines[:].set_visible(False)
ax_b.tick_params(left=False, bottom=False)
ax_b.xaxis.set_ticks_position("top")
ax_b.xaxis.set_label_position("top")

fig.text(0.02, 0.585, "b", fontsize=12, fontweight="bold", ha="left", va="top")

# --- Panel (c): task-to-evidence mapping strip (bottom) ---
gs_c = fig.add_gridspec(1, 1, left=0.04, right=0.96, top=0.36, bottom=0.06)
ax_c = fig.add_subplot(gs_c[0, 0])
ax_c.set_xlim(0, 10); ax_c.set_ylim(0, 5.5)
ax_c.axis("off")

# Evidence line colors and names
EVIDENCE = {
    "T1": {"label": "T₁  hardness-benefit\n     response", "color": "#5B8DB8", "x": 1.7, "tasks": ["HV\nregression", "HV-high"]},
    "T2": {"label": "T₂  strength-threshold\n     response", "color": "#D79A52", "x": 4.0, "tasks": ["YS-high", "UTS-high"]},
    "T3": {"label": "T₃  ductility-safety\n     response", "color": "#6FA87A", "x": 6.3, "tasks": ["EL-good"]},
    "T4": {"label": "T₄  phase-compatibility\n     response", "color": "#8172B3", "x": 8.0, "tasks": ["phase-risk"]},
}

# Task boxes at top
TASK_POSITIONS = {
    "HV\nregression": 0.6,
    "HV-high": 2.2,
    "YS-high": 3.5,
    "UTS-high": 4.8,
    "EL-good": 6.3,
    "phase-risk": 8.0,
}

# Draw task boxes
for task, x_pos in TASK_POSITIONS.items():
    # Determine which T this task maps to
    for t_key, t_info in EVIDENCE.items():
        if task in t_info["tasks"]:
            tc = t_info["color"]
            break
    else:
        tc = "#8C8C8C"

    rect = FancyBboxPatch((x_pos - 0.65, 4.3), 1.3, 1.0,
                          boxstyle="round,pad=0.06", facecolor="white",
                          edgecolor=tc, linewidth=1.5, zorder=2)
    ax_c.add_patch(rect)
    ax_c.text(x_pos, 4.8, task, fontsize=7, fontweight="bold", color="#222",
              ha="center", va="center", zorder=3)

# Draw evidence-line boxes at bottom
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
              color=info["color"], ha="center", va="center", zorder=3,
              linespacing=1.3)

# T5 boundary evidence (standalone, right side)
t5_x = 9.3
rect = FancyBboxPatch((t5_x - 0.55, 0.8), 1.1, 2.0,
                      boxstyle="round,pad=0.08", facecolor="#8C8C8C",
                      edgecolor="#8C8C8C", linewidth=0, alpha=0.12, zorder=1)
ax_c.add_patch(rect)
rect2 = FancyBboxPatch((t5_x - 0.55, 0.8), 1.1, 2.0,
                       boxstyle="round,pad=0.08", facecolor="none",
                       edgecolor="#8C8C8C", linewidth=1.8, zorder=2)
ax_c.add_patch(rect2)
ax_c.text(t5_x, 1.8, "T₅  boundary-evidence\n     signal", fontsize=7.8,
          fontweight="bold", color="#8C8C8C", ha="center", va="center",
          zorder=3, linespacing=1.3)

# Draw connectors: task boxes → evidence boxes
CONNECTIONS = [
    ("HV\nregression", "T1"), ("HV-high", "T1"),
    ("YS-high", "T2"), ("UTS-high", "T2"),
    ("EL-good", "T3"),
    ("phase-risk", "T4"),
]

for task, ev_key in CONNECTIONS:
    tx = TASK_POSITIONS[task]
    ex = EVIDENCE[ev_key]["x"]
    ec = EVIDENCE[ev_key]["color"]
    # Arrow from bottom of task box to top of evidence box
    ax_c.annotate("", xy=(ex, 3.0), xytext=(tx, 4.2),
                  arrowprops=dict(arrowstyle="->", color=ec,
                                  lw=1.2, connectionstyle="arc3,rad=0.15",
                                  alpha=0.7), zorder=1)

# T5 connector (from "applicability-domain boundary" note)
ax_c.annotate("", xy=(t5_x, 3.0), xytext=(7.1, 4.8),
              arrowprops=dict(arrowstyle="->", color="#8C8C8C",
                              lw=1.2, connectionstyle="arc3,rad=-0.2",
                              alpha=0.5, linestyle="dashed"), zorder=0)

# Title strip between rows
ax_c.text(5.0, 5.3, "task-wise surrogate outputs", fontsize=8.5,
          fontweight="bold", color="#444", ha="center", va="bottom")
ax_c.text(5.0, 3.2, "evidence-line response layer", fontsize=8.5,
          fontweight="bold", color="#444", ha="center", va="top")

# T5 note
ax_c.text(9.3, 0.4, "(applicability-domain)", fontsize=6.2,
          color="#999", ha="center", va="top", style="italic")

fig.text(0.02, 0.385, "c", fontsize=12, fontweight="bold", ha="left", va="top")

# --- Save ---
NAME = "fig4_surrogate_performance_readiness"
for fmt, dpi in [("pdf", 300), ("svg", 300), ("png", 300)]:
    out = os.path.join(FIG_DIR, f"{NAME}.{fmt}")
    fig.savefig(out, dpi=dpi, bbox_inches="tight")
    fig.savefig(os.path.join(AUDIT_DIR, f"{NAME}.{fmt}"), dpi=dpi, bbox_inches="tight")
plt.close(fig)

print(f"Fig.4 saved to {FIG_DIR}/{NAME}.*")
print("Panels: (a) metric cards, (b) diagnostic heatmap, (c) task-to-evidence mapping")
