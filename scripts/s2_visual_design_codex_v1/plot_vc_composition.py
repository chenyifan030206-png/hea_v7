"""Nominal validation-composition graphics.

The composition panels encode exact at.% values and each VC row is checked to
sum to 100. They are not phase diagrams and should not be read as ternary maps.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Wedge

from .data_constants import ELEMENTS, VC_COMPOSITIONS
from .style import COLORS, COMPOSITION_CMAP, ELEMENT_COLORS, save_figure


def _composition_matrix():
    labels = list(VC_COMPOSITIONS.keys())
    matrix = np.array([[VC_COMPOSITIONS[vc][el] for el in ELEMENTS] for vc in labels], dtype=float)
    return labels, matrix


def plot_stacked_bars(generated_files, diagnostics):
    labels, matrix = _composition_matrix()
    diagnostics["composition_row_sums"] = {vc: float(sum(VC_COMPOSITIONS[vc].values())) for vc in labels}
    fig, ax = plt.subplots(figsize=(4.45, 2.55))
    left = np.zeros(len(labels))
    y = np.arange(len(labels))
    for j, el in enumerate(ELEMENTS):
        ax.barh(y, matrix[:, j], left=left, color=ELEMENT_COLORS[el], height=0.58,
                edgecolor="white", linewidth=0.45, label=el)
        left += matrix[:, j]
    ax.set_xlim(0, 100)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.1, fontweight="bold", color=COLORS["navy"])
    ax.invert_yaxis()
    ax.set_xlabel("nominal composition (at.%)", fontsize=7.2)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.grid(axis="x", alpha=0.65)
    ax.legend(ncol=6, loc="lower center", bbox_to_anchor=(0.5, 1.01), frameon=False, fontsize=6.4,
              handlelength=0.9, columnspacing=0.75)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    return save_figure(fig, "E_vc_composition_stacked_styleA", generated_files)


def plot_composition_heatmap(generated_files):
    labels, matrix = _composition_matrix()
    fig, ax = plt.subplots(figsize=(3.55, 2.35))
    im = ax.imshow(matrix, cmap=COMPOSITION_CMAP, vmin=0, vmax=40, aspect="auto")
    ax.set_xticks(range(len(ELEMENTS)))
    ax.set_xticklabels(ELEMENTS, fontsize=7.0, fontweight="bold")
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels, fontsize=7.0, fontweight="bold", color=COLORS["navy"])
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            v = matrix[i, j]
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=6.0,
                    color="white" if v > 22 else COLORS["navy"], fontweight="bold")
    ax.set_xticks(np.arange(-0.5, len(ELEMENTS), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(labels), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=0.55)
    ax.tick_params(which="minor", bottom=False, left=False)
    cbar = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cbar.set_label("at.%", fontsize=6.2)
    cbar.ax.tick_params(labelsize=5.5)
    cbar.outline.set_linewidth(0.3)
    return save_figure(fig, "E_vc_composition_heatmap_styleB", generated_files)


def plot_donut_glyphs(generated_files):
    labels, matrix = _composition_matrix()
    fig, axes = plt.subplots(1, len(labels), figsize=(5.0, 1.25), subplot_kw={"aspect": "equal"})
    for ax, name, values in zip(axes, labels, matrix):
        ax.axis("off")
        start = 90
        for el, value in zip(ELEMENTS, values):
            theta = value / 100 * 360
            ax.add_patch(Wedge((0, 0), 1, start, start - theta, width=0.32,
                               facecolor=ELEMENT_COLORS[el], edgecolor="white", linewidth=0.45))
            start -= theta
        ax.text(0, 0, name.replace("VC-", "V"), ha="center", va="center", fontsize=6.4, fontweight="bold", color=COLORS["navy"])
        ax.set_xlim(-1.05, 1.05)
        ax.set_ylim(-1.05, 1.05)
    handles = [plt.Line2D([0], [0], marker="s", color="none", markerfacecolor=ELEMENT_COLORS[e], markeredgecolor="none", markersize=5, label=e) for e in ELEMENTS]
    fig.legend(handles=handles, ncol=6, loc="lower center", bbox_to_anchor=(0.5, -0.07), frameon=False, fontsize=6.1)
    return save_figure(fig, "E_vc_composition_donut_glyphs_styleC", generated_files)


def generate(generated_files, diagnostics):
    return [plot_stacked_bars(generated_files, diagnostics), plot_composition_heatmap(generated_files), plot_donut_glyphs(generated_files)]

