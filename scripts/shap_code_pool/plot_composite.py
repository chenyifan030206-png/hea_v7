"""
Composite SHAP figure assembly: GridSpec layout with left fusion panel,
center colorbar, and right dependence grid.

Supports:
- Main-text 2x2 dependence version.
- Full 3x2 dependence version.
- Standalone dependence grid.
"""
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from mpl_toolkits.axes_grid1 import make_axes_locatable
from .plot_beeswarm_importance import plot_importance_beeswarm_panel
from .plot_dependence import plot_dependence_panel
from .io_utils import save_figure_all_formats
from .plotting_style import NAVY, GRAY
import numpy as np

def plot_advanced_shap_composite(data, dep_indices, labels, output_stem, cfg,
                                  n_dep_cols=2, fig_width=10.8, fig_height=6.6,
                                  main_title_right="SHAP dependence"):
    """Full advanced SHAP composite figure.

    Parameters:
        data (dict): {'sv': SHAP, 'X': features, 'fn': raw names, 'proba': P(positive) or None}
        dep_indices (list): Indices of features to show in dependence grid.
        labels (list): Display labels for all features.
        output_stem (str): Output path stem.
        cfg (dict): Full config (for style, colormap, output settings).
        n_dep_cols (int): 2 or 3 columns in dependence grid.
        fig_width, fig_height (float): Figure dimensions in inches.
        main_title_right (str): Title above dependence grid.
    """
    from .plotting_style import get_shap_colormap
    cmap = get_shap_colormap()
    style = cfg.get("style", {})
    top_n = cfg.get("top_n_features", 10)
    proba = data.get("proba")
    cbar_label = "P(HV-high)" if proba is not None else "Feature value"
    n_rows = (len(dep_indices) + n_dep_cols - 1) // n_dep_cols

    order = np.argsort(np.abs(data["sv"]).mean(axis=0))[::-1]
    tidx = order[:top_n]
    n = len(tidx)
    y = np.arange(n)

    fig = plt.figure(figsize=(fig_width, fig_height))
    outer = GridSpec(1, 2, figure=fig, width_ratios=[1.30, 1.85],
                     wspace=0.28, left=0.04, right=0.98, top=0.94, bottom=0.08)

    # LEFT PANEL
    ax_left = fig.add_subplot(outer[0, 0])
    ax_bar = ax_left.twiny()
    plot_importance_beeswarm_panel(ax_left, ax_bar, data["sv"][:, tidx],
                                    data["X"].iloc[:, tidx], [data["fn"][i] for i in tidx],
                                    [labels[i] for i in tidx], cmap)
    ax_left.set_title(f"{cfg['task_name']} intrinsic SHAP", fontsize=9,
                      fontweight="bold", color=NAVY, loc="left", pad=6)

    # CENTER COLORBAR — positioned at left panel right edge
    left_pos = ax_left.get_position()
    right_pos = outer[0, 1].get_position(fig)
    cbar_x0 = left_pos.x1 + 0.008
    cbar_width = 0.016
    if cbar_x0 + cbar_width > right_pos.x0 - 0.01:
        cbar_width = max(0.008, right_pos.x0 - cbar_x0 - 0.01)
    cax = fig.add_axes([cbar_x0, left_pos.y0, cbar_width, left_pos.y1-left_pos.y0])
    from matplotlib.cm import ScalarMappable
    from matplotlib.colors import Normalize
    sm = ScalarMappable(cmap=cmap, norm=Normalize(0,1)); sm.set_array([])
    cb = fig.colorbar(sm, cax=cax, orientation="vertical")
    from .plotting_style import style_colorbar
    style_colorbar(cb)

    # RIGHT: DEPENDENCE GRID
    right_gs = outer[0, 1].subgridspec(n_rows, n_dep_cols, wspace=0.40, hspace=0.48)
    for di, feat_i in enumerate(dep_indices):
        row, col = di // n_dep_cols, di % n_dep_cols
        ax = fig.add_subplot(right_gs[row, col])
        xv = data["X"].iloc[:, feat_i].values
        svd = data["sv"][:, feat_i]
        lbl = labels[feat_i]
        if proba is not None:
            color_vals = np.clip(proba, 0, 1)
        else:
            vlo, vhi = np.percentile(xv, [1, 99])
            if vhi <= vlo: vhi = vlo + 1e-6
            color_vals = np.clip((xv-vlo)/(vhi-vlo), 0, 1)
        plot_dependence_panel(ax, xv, svd, color_vals, lbl, cmap, cbar_label,
                              show_cbar_label=(col == n_dep_cols-1),
                              show_y_label=(col == 0))
        # Per-panel colorbar
        divider = make_axes_locatable(ax)
        pcax = divider.append_axes("right", size="5%", pad=0.06)
        sm2 = ScalarMappable(cmap=cmap, norm=Normalize(0,1)); sm2.set_array([])
        pcb = fig.colorbar(sm2, cax=pcax)
        pcb.outline.set_linewidth(0.3); pcb.set_ticks([0,1]); pcb.ax.tick_params(labelsize=4)
        if col == n_dep_cols-1:
            pcb.set_label(cbar_label, fontsize=4.8, color=GRAY, labelpad=2, rotation=90)

    fig.text(0.74, 0.975, main_title_right, fontsize=9.5, fontweight="bold", color=NAVY, ha="center")
    formats = cfg.get("formats",["svg","pdf","png"])
    dpi = cfg.get("dpi",1200)
    save_figure_all_formats(fig, output_stem, formats=formats, dpi=dpi)
    plt.close(fig)
    return output_stem

def plot_maintext_2x2_version(data, labels, output_stem, cfg):
    """2×2 dependence version for main text."""
    order = np.argsort(np.abs(data["sv"]).mean(axis=0))[::-1]
    dep_idx = order[:4]  # top 4 intrinsic features
    return plot_advanced_shap_composite(data, dep_idx, labels, output_stem, cfg,
                                         n_dep_cols=2, fig_width=10.8)

def plot_full_3x2_version(data, labels, output_stem, cfg):
    """3×2 dependence version (SI)."""
    order = np.argsort(np.abs(data["sv"]).mean(axis=0))[::-1]
    dep_idx = order[:6]
    return plot_advanced_shap_composite(data, dep_idx, labels, output_stem, cfg,
                                         n_dep_cols=3, fig_width=12.5)
