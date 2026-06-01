"""Shared visual language for S2 visual-design prototypes."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

from .data_constants import PDF_DIR, PNG_DIR, SVG_DIR

COLORS = {
    "navy": "#0B2B52",
    "text": "#102A43",
    "muted": "#5D728C",
    "panel": "#DDEAF6",
    "bg": "#F7FAFD",
    "border": "#C7D4E2",
    "grid": "#E8EEF5",
    "candidate": "#B8C7D9",
    "strengthening": "#426FA6",
    "threshold": "#2A9D8F",
    "ductility": "#7E5AA7",
    "phase": "#D58A2A",
    "domain": "#65788F",
    "pareto": "#E16A5A",
    "vc_marker": "#F2B84B",
}

ELEMENT_COLORS = {
    "Fe": "#3E6FA3",
    "Co": "#7C6AAE",
    "Ni": "#D65F4A",
    "Cr": "#4C9A68",
    "Al": "#E8C65A",
    "Ti": "#32445C",
}

FAMILY_COLORS = {
    "strengthening": COLORS["strengthening"],
    "threshold": COLORS["threshold"],
    "ductility": COLORS["ductility"],
    "phase": COLORS["phase"],
    "domain": COLORS["domain"],
}

HEATMAP_CMAP = LinearSegmentedColormap.from_list(
    "codex_profile_violet", ["#F9F6FB", "#D7C7E8", "#9B77C5", "#553A84"], N=256
)

COMPOSITION_CMAP = LinearSegmentedColormap.from_list(
    "codex_composition", ["#F7FAFD", "#C9D7E8", "#6B87B2", "#22395B"], N=256
)


def apply_style():
    """Set rcParams for compact publication-style vector graphics."""
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial"],
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": COLORS["border"],
            "axes.labelcolor": COLORS["muted"],
            "axes.titlecolor": COLORS["navy"],
            "xtick.color": COLORS["muted"],
            "ytick.color": COLORS["muted"],
            "text.color": COLORS["text"],
            "axes.linewidth": 0.55,
            "xtick.major.width": 0.45,
            "ytick.major.width": 0.45,
            "grid.color": COLORS["grid"],
            "grid.linewidth": 0.45,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.03,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def clean_axes(ax, left=True, bottom=True):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(left)
    ax.spines["bottom"].set_visible(bottom)


def save_figure(fig, stem, generated_files):
    """Save one figure as SVG, PDF, and 1200 dpi PNG."""
    paths = [
        SVG_DIR / f"{stem}.svg",
        PDF_DIR / f"{stem}.pdf",
        PNG_DIR / f"{stem}.png",
    ]
    fig.savefig(paths[0], format="svg")
    fig.savefig(paths[1], format="pdf")
    fig.savefig(paths[2], format="png", dpi=1200)
    plt.close(fig)
    generated_files.extend(paths)
    return paths

