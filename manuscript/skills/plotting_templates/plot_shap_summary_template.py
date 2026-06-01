"""Template wrappers for SHAP-style descriptor interpretation plots.

Use only with real SHAP Explanation objects or verified SHAP arrays. Do not
fabricate SHAP values for manuscript figures.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from matplotlib_style_hea_v7 import PALETTE, add_panel_label, despine, save_figure, set_hea_v7_style


def _require_shap():
    try:
        import shap  # type: ignore
    except ImportError as exc:
        raise ImportError(
            "SHAP is not available. Install/use SHAP only in an approved environment, "
            "or use verified permutation/group importance fallback plots."
        ) from exc
    return shap


def plot_shap_beeswarm_style(shap_values, out_path, max_display=15):
    """Create a SHAP beeswarm plot from a real SHAP Explanation object."""
    shap = _require_shap()
    set_hea_v7_style()
    shap.plots.beeswarm(shap_values, max_display=max_display, show=False)
    fig = plt.gcf()
    save_figure(fig, out_path)
    plt.close(fig)


def plot_shap_dependence_grid(feature_values, shap_values, feature_names, out_path, max_features=6):
    """Fallback dependence-grid template for verified SHAP arrays.

    Inputs must come from real artifacts. This helper does not calculate SHAP.
    """
    set_hea_v7_style()
    feature_values = np.asarray(feature_values)
    shap_values = np.asarray(shap_values)
    n = min(max_features, len(feature_names))
    fig, axes = plt.subplots(n, 1, figsize=(3.4, 1.2 * n), constrained_layout=True)
    if n == 1:
        axes = [axes]
    for idx, ax in enumerate(axes[:n]):
        ax.scatter(feature_values[:, idx], shap_values[:, idx], s=12, alpha=0.45, color=PALETTE["blue"])
        ax.set_xlabel(str(feature_names[idx]))
        ax.set_ylabel("SHAP")
        add_panel_label(ax, f"({chr(97 + idx)})")
        despine(ax)
        ax.grid(True, color=PALETTE["light_gray"], alpha=0.35, linewidth=0.6)
    save_figure(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    raise SystemExit(
        "This SHAP template intentionally has no dummy manuscript demo. "
        "Use it only with real SHAP artifacts or verified arrays."
    )
