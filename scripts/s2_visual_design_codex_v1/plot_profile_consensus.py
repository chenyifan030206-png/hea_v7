"""Reference-profile consensus visualizations.

All scores come from the verified consensus matrix in data_constants.py.
These plots summarize agreement patterns; they do not assign new roles.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

from .data_constants import CONSENSUS_SCORES, PROFILES
from .style import COLORS, HEATMAP_CMAP, save_figure


def _matrix():
    labels = list(CONSENSUS_SCORES.keys())
    return labels, np.array([CONSENSUS_SCORES[k] for k in labels], dtype=float)


def plot_heatmap(generated_files):
    labels, scores = _matrix()
    fig, ax = plt.subplots(figsize=(4.2, 2.35))
    im = ax.imshow(scores, cmap=HEATMAP_CMAP, vmin=0.4, vmax=0.9, aspect="auto")
    ax.set_xticks(range(len(PROFILES)))
    ax.set_xticklabels(["Balanced", "High-str.", "Duct.-safe", "Phase-cons.", "Explor."],
                       rotation=18, ha="right", fontsize=6.7)
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels, fontsize=7.0, fontweight="bold", color=COLORS["navy"])
    for i in range(scores.shape[0]):
        for j in range(scores.shape[1]):
            v = scores[i, j]
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=5.5,
                    color="white" if v >= 0.70 else COLORS["navy"])
    ax.set_xticks(np.arange(-0.5, len(PROFILES), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(labels), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=0.55)
    ax.tick_params(which="minor", bottom=False, left=False)
    for spine in ax.spines.values():
        spine.set_linewidth(0.35)
        spine.set_color(COLORS["border"])
    cbar = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    cbar.set_label("score", fontsize=6.3, color=COLORS["muted"])
    cbar.ax.tick_params(labelsize=5.5)
    cbar.outline.set_linewidth(0.3)
    return save_figure(fig, "D_profile_heatmap_styleA", generated_files)


def plot_radar(generated_files):
    labels, scores = _matrix()
    angles = np.linspace(0, 2 * np.pi, len(PROFILES), endpoint=False)
    closed = np.r_[angles, angles[0]]
    fig, ax = plt.subplots(figsize=(3.65, 3.05), subplot_kw={"projection": "polar"})
    highlights = {"VC-1": COLORS["strengthening"], "VC-5": COLORS["threshold"], "VC-S1": COLORS["phase"]}
    for name, row in zip(labels, scores):
        vals = np.r_[row, row[0]]
        if name in highlights:
            ax.plot(closed, vals, color=highlights[name], linewidth=1.55, label=name)
            ax.fill(closed, vals, color=highlights[name], alpha=0.06)
        else:
            ax.plot(closed, vals, color=COLORS["candidate"], linewidth=0.75, alpha=0.55)
    ax.set_ylim(0.4, 0.9)
    ax.set_yticks([0.5, 0.7, 0.9])
    ax.set_yticklabels(["0.5", "0.7", "0.9"], fontsize=5.5, color=COLORS["muted"])
    ax.set_xticks(angles)
    ax.set_xticklabels(["Balanced", "High-str.", "Duct.-safe", "Phase-cons.", "Explor."], fontsize=6.2)
    ax.grid(color=COLORS["grid"], linewidth=0.55)
    ax.spines["polar"].set_color(COLORS["border"])
    ax.spines["polar"].set_linewidth(0.5)
    ax.legend(loc="upper right", bbox_to_anchor=(1.24, 1.12), frameon=False, fontsize=6.1)
    return save_figure(fig, "D_profile_radar_styleB", generated_files)


def plot_score_strips(generated_files):
    labels, scores = _matrix()
    fig, ax = plt.subplots(figsize=(4.1, 2.45))
    ax.set_xlim(0, len(PROFILES))
    ax.set_ylim(0, len(labels))
    ax.axis("off")
    for i, (name, row) in enumerate(zip(labels, scores)):
        y = len(labels) - i - 0.72
        ax.text(0.02, y + 0.12, name, ha="left", va="center", fontsize=7.0, fontweight="bold", color=COLORS["navy"])
        for j, value in enumerate(row):
            x = 0.72 + j * 0.82
            color = HEATMAP_CMAP((value - 0.4) / 0.5)
            box = FancyBboxPatch((x, y), 0.62, 0.24, boxstyle="round,pad=0.004,rounding_size=0.035",
                                 linewidth=0, facecolor=color)
            ax.add_patch(box)
            ax.text(x + 0.31, y + 0.12, f"{value:.2f}", ha="center", va="center", fontsize=5.2,
                    color="white" if value >= 0.70 else COLORS["navy"])
    for j, p in enumerate(["Bal.", "High", "Duct.", "Phase", "Expl."]):
        ax.text(1.03 + j * 0.82, len(labels) - 0.12, p, ha="center", va="center", fontsize=5.8, color=COLORS["muted"])
    return save_figure(fig, "D_profile_score_strips_styleC", generated_files)


def generate(generated_files):
    return [plot_heatmap(generated_files), plot_radar(generated_files), plot_score_strips(generated_files)]

