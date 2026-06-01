"""Reusable Matplotlib style helpers for hea_v7 manuscript figures.

These helpers do not load project data and do not create scientific results.
"""

from __future__ import annotations

from pathlib import Path
from typing import Mapping

import matplotlib.pyplot as plt


PALETTE = {
    "blue": "#2F6DB3",
    "teal": "#1B8A89",
    "orange": "#D97904",
    "purple": "#6B4C9A",
    "green": "#2E8B57",
    "gray": "#6B7280",
    "light_gray": "#D9DEE7",
    "text": "#2E3440",
}


def set_hea_v7_style() -> None:
    """Apply a conservative, publication-oriented Matplotlib style."""
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "font.size": 8,
            "axes.titlesize": 9,
            "axes.labelsize": 8,
            "xtick.labelsize": 7,
            "ytick.labelsize": 7,
            "legend.fontsize": 7,
            "figure.dpi": 150,
            "savefig.dpi": 600,
            "axes.linewidth": 0.9,
            "lines.linewidth": 1.2,
            "axes.edgecolor": PALETTE["text"],
            "axes.labelcolor": PALETTE["text"],
            "xtick.color": PALETTE["text"],
            "ytick.color": PALETTE["text"],
            "text.color": PALETTE["text"],
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def save_figure(fig: plt.Figure, out_base: str | Path) -> None:
    """Save a figure as SVG, PDF, and 600 dpi PNG."""
    base = Path(out_base)
    base.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(base.with_suffix(".svg"), bbox_inches="tight")
    fig.savefig(base.with_suffix(".pdf"), bbox_inches="tight")
    fig.savefig(base.with_suffix(".png"), bbox_inches="tight", dpi=600)


def add_panel_label(ax: plt.Axes, label: str) -> None:
    """Add a bold panel label at the upper-left of an axis."""
    ax.text(
        -0.12,
        1.08,
        label,
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontweight="bold",
        fontsize=10,
    )


def despine(ax: plt.Axes) -> None:
    """Remove top/right spines and soften the remaining axes."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_linewidth(0.9)
    ax.spines["bottom"].set_linewidth(0.9)


def annotate_metrics(ax: plt.Axes, metrics_dict: Mapping[str, float | str]) -> None:
    """Annotate verified metrics in an axis.

    Pass only metrics read from real project artifacts. This helper does not
    compute or validate metrics.
    """
    lines = [f"{key} = {value}" for key, value in metrics_dict.items()]
    ax.text(
        0.04,
        0.96,
        "\n".join(lines),
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=7,
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": PALETTE["light_gray"]},
    )
