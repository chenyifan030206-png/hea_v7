"""Data-release count visualizations.

Counts are encoded as compact proportional marks. They should be interpreted
only as record availability by task stream, not as model performance.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

from .data_constants import TASK_RECORDS
from .style import COLORS, FAMILY_COLORS, clean_axes, save_figure


def plot_records_lollipop(generated_files):
    """Records card plus proportional lollipop summary for S2 data foundation."""
    rows = TASK_RECORDS
    values = np.array([r["records"] for r in rows])
    y = np.arange(len(rows))
    fig, ax = plt.subplots(figsize=(4.15, 2.25))
    ax.set_xlim(0, values.max() * 1.14)
    ax.set_ylim(-0.45, len(rows) - 0.35)
    ax.invert_yaxis()
    for i, row in enumerate(rows):
        c = FAMILY_COLORS[row["family"]]
        ax.hlines(i, 0, row["records"], color=COLORS["grid"], linewidth=5.5, zorder=1)
        ax.hlines(i, 0, row["records"], color=c, linewidth=2.0, zorder=2)
        ax.scatter(row["records"], i, s=135, color="white", edgecolor=c, linewidth=1.6, zorder=4)
        ax.scatter(row["records"], i, s=36, color=c, edgecolor="none", zorder=5)
        ax.text(row["records"] + values.max() * 0.025, i, f"{row['records']:,}", va="center", fontsize=7.3, color=COLORS["navy"])
    ax.text(0.00, 1.08, "Task-release records", transform=ax.transAxes, fontsize=8.2,
            fontweight="bold", color=COLORS["navy"], ha="left")
    ax.text(0.00, 1.005, "5 evidence streams", transform=ax.transAxes, fontsize=6.4,
            color=COLORS["muted"], ha="left")
    ax.set_xticks([0, 2500, 5000])
    ax.set_xlabel("records", fontsize=7)
    ax.set_yticks(y)
    ax.set_yticklabels([r["short"] for r in rows], fontsize=7.3, fontweight="bold", color=COLORS["navy"])
    ax.tick_params(axis="y", length=0, pad=5)
    clean_axes(ax, left=False)
    fig.subplots_adjust(top=0.82, left=0.20)
    return save_figure(fig, "A_records_lollipop_styleA", generated_files)


def plot_records_capsules(generated_files):
    """Ranked capsule bars emphasize relative data scale without a table."""
    rows = sorted(TASK_RECORDS, key=lambda r: r["records"], reverse=True)
    max_value = max(r["records"] for r in rows)
    fig, ax = plt.subplots(figsize=(3.7, 2.0))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, len(rows))
    ax.axis("off")
    for i, row in enumerate(rows):
        y = len(rows) - i - 0.72
        c = FAMILY_COLORS[row["family"]]
        ax.text(0.02, y + 0.14, row["short"], ha="left", va="center", fontsize=7.5, fontweight="bold", color=COLORS["navy"])
        ax.text(0.98, y + 0.14, f"{row['records']:,}", ha="right", va="center", fontsize=7.4, color=COLORS["navy"])
        base = FancyBboxPatch((0.25, y), 0.58, 0.19, boxstyle="round,pad=0.003,rounding_size=0.095",
                              linewidth=0, facecolor=COLORS["grid"])
        fill = FancyBboxPatch((0.25, y), 0.58 * row["records"] / max_value, 0.19,
                              boxstyle="round,pad=0.003,rounding_size=0.095", linewidth=0, facecolor=c)
        ax.add_patch(base)
        ax.add_patch(fill)
    ax.text(0.02, 4.72, "Ranked task records", fontsize=8.2, fontweight="bold", color=COLORS["navy"])
    return save_figure(fig, "A_records_capsules_styleB", generated_files)


def generate(generated_files):
    return [plot_records_lollipop(generated_files), plot_records_capsules(generated_files)]
