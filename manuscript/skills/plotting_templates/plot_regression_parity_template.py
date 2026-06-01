"""Template for regression parity and residual plots.

The demo block uses dummy data only. Replace dummy arrays with verified project
artifacts in branch-local plotting scripts.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

from matplotlib_style_hea_v7 import PALETTE, add_panel_label, annotate_metrics, despine, save_figure, set_hea_v7_style


def plot_parity_with_residuals(
    y_true_train,
    y_pred_train,
    y_true_test,
    y_pred_test,
    metrics,
    out_path,
):
    """Plot parity and residual panels for a regression task.

    Parameters are arrays and a metrics mapping read from verified artifacts.
    This function does not compute manuscript metrics.
    """
    set_hea_v7_style()
    y_true_train = np.asarray(y_true_train, dtype=float)
    y_pred_train = np.asarray(y_pred_train, dtype=float)
    y_true_test = np.asarray(y_true_test, dtype=float)
    y_pred_test = np.asarray(y_pred_test, dtype=float)

    all_values = np.concatenate([y_true_train, y_pred_train, y_true_test, y_pred_test])
    lim_min = float(np.nanmin(all_values))
    lim_max = float(np.nanmax(all_values))
    pad = 0.04 * (lim_max - lim_min if lim_max > lim_min else 1.0)
    limits = (lim_min - pad, lim_max + pad)

    fig = plt.figure(figsize=(3.4, 3.6), constrained_layout=True)
    mosaic = [["parity"], ["residual"]]
    axes = fig.subplot_mosaic(mosaic, height_ratios=[3.0, 1.2])
    ax = axes["parity"]
    ax_res = axes["residual"]

    ax.scatter(y_true_train, y_pred_train, s=16, alpha=0.35, color=PALETTE["gray"], label="Train/OOF")
    ax.scatter(y_true_test, y_pred_test, s=22, alpha=0.75, color=PALETTE["blue"], label="Test")
    ax.plot(limits, limits, color="#111827", linewidth=1.0, linestyle="--", label="y = x")

    ax.set_xlim(limits)
    ax.set_ylim(limits)
    ax.set_xlabel("Observed")
    ax.set_ylabel("Predicted")
    ax.legend(frameon=False, loc="lower right")
    annotate_metrics(ax, metrics)
    add_panel_label(ax, "(a)")
    despine(ax)
    ax.grid(True, color=PALETTE["light_gray"], alpha=0.35, linewidth=0.6)

    ax_res.axhline(0, color="#111827", linewidth=0.9, linestyle="--")
    ax_res.scatter(y_true_train, y_pred_train - y_true_train, s=14, alpha=0.3, color=PALETTE["gray"])
    ax_res.scatter(y_true_test, y_pred_test - y_true_test, s=20, alpha=0.7, color=PALETTE["blue"])
    ax_res.set_xlim(limits)
    ax_res.set_xlabel("Observed")
    ax_res.set_ylabel("Residual")
    add_panel_label(ax_res, "(b)")
    despine(ax_res)
    ax_res.grid(True, color=PALETTE["light_gray"], alpha=0.35, linewidth=0.6)

    save_figure(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    y_train = rng.normal(500, 80, 80)
    pred_train = y_train + rng.normal(0, 35, y_train.size)
    y_test = rng.normal(520, 75, 25)
    pred_test = y_test + rng.normal(5, 42, y_test.size)
    demo_metrics = {"R2": "demo", "RMSE": "demo", "MAE": "demo"}
    plot_parity_with_residuals(y_train, pred_train, y_test, pred_test, demo_metrics, Path("demo_parity_template"))
