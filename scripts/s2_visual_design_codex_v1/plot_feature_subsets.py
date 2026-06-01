"""Feature-subset visualizations.

Each selected feature count is shown against the shared active descriptor pool
(approximately 180). These plots do not imply feature importance rank or model
retraining; they only summarize selected subset sizes.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Wedge

from .data_constants import ACTIVE_DESCRIPTOR_POOL, FEATURE_SUBSETS
from .style import COLORS, FAMILY_COLORS, clean_axes, save_figure


def plot_pool_gauge_bars(generated_files):
    fig, ax = plt.subplots(figsize=(4.05, 2.15))
    y = np.arange(len(FEATURE_SUBSETS))
    ax.barh(y, [ACTIVE_DESCRIPTOR_POOL] * len(y), color=COLORS["grid"], height=0.48, edgecolor="none")
    for i, row in enumerate(FEATURE_SUBSETS):
        c = FAMILY_COLORS[row["family"]]
        ax.barh(i, row["count"], color=c, height=0.34, edgecolor="white", linewidth=0.5)
        ax.text(row["count"] + 4, i, f"{row['count']}", va="center", fontsize=7.2, color=COLORS["navy"])
    ax.axvline(ACTIVE_DESCRIPTOR_POOL, color=COLORS["border"], linewidth=0.8)
    ax.text(ACTIVE_DESCRIPTOR_POOL, -0.65, "active pool ~180", ha="right", va="center", fontsize=6.7, color=COLORS["muted"])
    ax.set_yticks(y)
    ax.set_yticklabels([r["task"] for r in FEATURE_SUBSETS], fontsize=7.2, fontweight="bold", color=COLORS["navy"])
    ax.set_xlim(0, 205)
    ax.set_xticks([0, 90, 180])
    ax.set_xlabel("selected features from shared descriptor pool", fontsize=7)
    ax.invert_yaxis()
    clean_axes(ax, left=False)
    ax.tick_params(axis="y", length=0)
    return save_figure(fig, "B_feature_pool_gauge_styleA", generated_files)


def plot_radial_gauges(generated_files):
    fig, axes = plt.subplots(2, 3, figsize=(4.4, 2.55), subplot_kw={"aspect": "equal"})
    for ax, row in zip(axes.flat, FEATURE_SUBSETS):
        frac = row["count"] / ACTIVE_DESCRIPTOR_POOL
        c = FAMILY_COLORS[row["family"]]
        ax.axis("off")
        ax.add_patch(Wedge((0, 0), 1.0, 180, 360, width=0.22, facecolor=COLORS["grid"], edgecolor="none"))
        ax.add_patch(Wedge((0, 0), 1.0, 180, 180 + 180 * frac, width=0.22, facecolor=c, edgecolor="none"))
        ax.text(0, -0.02, f"{row['count']}", ha="center", va="center", fontsize=10, fontweight="bold", color=COLORS["navy"])
        ax.text(0, -0.34, row["task"], ha="center", va="center", fontsize=7.2, fontweight="bold", color=COLORS["navy"])
        ax.text(0, -0.56, f"{frac:.0%} of pool", ha="center", va="center", fontsize=5.8, color=COLORS["muted"])
        ax.set_xlim(-1.15, 1.15)
        ax.set_ylim(-0.72, 1.04)
    fig.text(0.5, 0.985, "Task-specific selected subsets from ~180 active descriptors",
             ha="center", va="top", fontsize=8.4, fontweight="bold", color=COLORS["navy"])
    return save_figure(fig, "B_feature_radial_gauges_styleB", generated_files)


def generate(generated_files):
    return [plot_pool_gauge_bars(generated_files), plot_radial_gauges(generated_files)]

