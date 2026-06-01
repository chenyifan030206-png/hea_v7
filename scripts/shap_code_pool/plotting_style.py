"""
Unified plotting style configuration for publication-quality SHAP figures.

Provides:
- Matplotlib rcParams setup for SCI journal style.
- Colormap factory.
- Axis cleanup helper.
- Colorbar styling helper.
"""
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# Muted scientific palette
BAR_COLOR   = "#D97A7A"
BAR_EDGE    = "#B95D61"
BAR_ALPHA   = 0.72
TREND_COLOR = "#555555"
MEDIAN_COLOR= "#8A939B"
ZERO_COLOR  = "#D5D8DC"
TRANS_COLOR = "#C44E52"
NAVY        = "#1A2E3F"
GRAY        = "#6C757D"

def get_shap_colormap():
    """Return the project-standard high-contrast SHAP colormap.

    Low feature value: deep blue (#2166AC).
    Middle: off-white (#F7F7F7).
    High feature value: warm orange (#B35806).

    Returns:
        LinearSegmentedColormap.
    """
    return LinearSegmentedColormap.from_list("shap_cool_warm",
        ["#2166AC","#92C5DE","#F7F7F7","#F4A582","#B35806"], N=256)

def apply_matplotlib_style():
    """Set global matplotlib rcParams for SCI journal figure style."""
    plt.rcParams.update({
        "font.family":"sans-serif","font.sans-serif":["DejaVu Sans","Arial"],
        "font.size":7.5,"axes.titlesize":8.5,"axes.labelsize":7.2,
        "xtick.labelsize":6.2,"ytick.labelsize":6.2,"legend.fontsize":5.2,
        "axes.linewidth":0.55,"xtick.major.width":0.45,"ytick.major.width":0.45,
        "figure.facecolor":"white","axes.facecolor":"white",
        "savefig.dpi":300,"savefig.bbox":"tight",
    })

def set_axis_clean(ax):
    """Remove top/right spines, thin remaining spines.

    Parameters:
        ax: matplotlib Axes.
    """
    ax.spines[["top","right"]].set_visible(False)
    ax.spines[["left","bottom"]].set_linewidth(0.55)

def style_colorbar(cb, label="Feature value", high_low=True):
    """Style a colorbar for SHAP figures.

    Parameters:
        cb: matplotlib Colorbar instance.
        label (str): Colorbar label.
        high_low (bool): If True, set ticks to [0,1] with "Low"/"High".
    """
    cb.outline.set_linewidth(0.4)
    cb.set_label(label, fontsize=6.8, color=GRAY, labelpad=5)
    if high_low:
        cb.set_ticks([0.0, 1.0])
        cb.set_ticklabels(["Low","High"])
        cb.ax.tick_params(labelsize=5.8)
