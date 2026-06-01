"""
Left-panel fusion plot: mean |SHAP| background bars + density-aware beeswarm scatter.

Dual-axis design:
- Bottom x-axis (ax): SHAP value (beeswarm dots).
- Top x-axis (ax_bar = ax.twiny()): Mean |SHAP| (background bars).
- Shared y-axis: ranked intrinsic feature labels.

Safety: Uses density-aware bin-stacked beeswarm, not constant jitter.
Feature value colormap: per-feature 2%–98% quantile normalization.
"""
import numpy as np
from .plotting_style import BAR_COLOR, BAR_EDGE, BAR_ALPHA, ZERO_COLOR, GRAY, NAVY

def rank_features_by_mean_abs_shap(shap_values, feature_names, top_n=10):
    """Rank features by descending mean |SHAP|.

    Parameters:
        shap_values (np.ndarray): (n_samples, n_features).
        feature_names (list): Feature names.
        top_n (int): Number of top features.

    Returns:
        tuple: (order_indices, mean_abs_values).
    """
    mean_abs = np.abs(shap_values).mean(axis=0)
    order = np.argsort(mean_abs)[::-1]
    return order[:top_n], mean_abs[order[:top_n]]

def compute_density_aware_offsets(values, bins=80, amplitude=0.34):
    """Bin-stacked density-aware beeswarm y-offsets.

    Bins values along x-axis, stacks points alternatingly per bin.
    High-density bins produce wider spreads; sparse bins stay narrow.
    Deterministic — no random jitter.

    Parameters:
        values (np.ndarray): 1D array of SHAP values.
        bins (int): Number of x-axis bins.
        amplitude (float): Maximum y-offset magnitude.

    Returns:
        np.ndarray: y-offsets in [-amplitude, +amplitude].
    """
    n = len(values)
    xmin, xmax = values.min(), values.max()
    if xmax <= xmin: return np.zeros(n)
    bin_idx = np.clip(np.floor((values-xmin)/(xmax-xmin)*bins).astype(int), 0, bins-1)
    offsets = np.zeros(n); bin_counts = {}
    for i in range(n):
        b = bin_idx[i]; cnt = bin_counts.get(b, 0); bin_counts[b] = cnt + 1
        sign = 1 if cnt % 2 == 0 else -1; layer = (cnt // 2) + 1
        offsets[i] = sign * layer * amplitude / max(1, max(bin_counts.values())//2 + 1)
    m = max(abs(offsets).max(), 1e-6)
    return offsets / m * amplitude

def plot_importance_beeswarm_panel(ax_left, ax_bar, shap_values, X, feature_names,
                                    labels, cmap, bar_xmax_factor=1.32):
    """Draw the dual-axis fusion panel.

    Parameters:
        ax_left: Primary axes (bottom: SHAP value).
        ax_bar: Twin axes (top: mean |SHAP|).
        shap_values (np.ndarray): (n_samples, n_top) SHAP for top features.
        X (pd.DataFrame): Feature values, same columns as shap_values.
        feature_names (list): Raw feature names (already top-ranked).
        labels (list): Display labels matching feature_names.
        cmap: matplotlib Colormap for feature value coloring.
        bar_xmax_factor (float): Extend bar axis to this × max(bar_val) for whitespace.

    Returns:
        tuple: (ax_left, ax_bar, bar_vals).
    """
    n = len(feature_names)
    y = np.arange(n)
    mean_abs = np.abs(shap_values).mean(axis=0)

    # Background bars on top axis
    ax_bar.barh(y, mean_abs, height=0.44, color=BAR_COLOR, alpha=BAR_ALPHA,
                edgecolor=BAR_EDGE, linewidth=0.3, zorder=0)
    bar_xmax = max(mean_abs) * bar_xmax_factor
    ax_bar.set_xlim(0, bar_xmax)
    ax_bar.set_xlabel("Mean |SHAP|", fontsize=7.5, color=GRAY, labelpad=6)
    ax_bar.tick_params(labelsize=6, colors=GRAY)

    # Annotate bar values
    for fi in range(n):
        ax_bar.text(mean_abs[fi]+0.0004, y[fi], f"{mean_abs[fi]:.4f}",
                    va="center", fontsize=4.8, color="#7A3A3E", clip_on=True)

    # Density-aware beeswarm on bottom axis
    shap_max = max(abs(shap_values.min()), abs(shap_values.max())) * 1.22
    for fi in range(n):
        svals = shap_values[:, fi]
        fvals = X.iloc[:, fi].values
        vlo, vhi = np.percentile(fvals, [2, 98])
        if vhi <= vlo: vhi = vlo + 1e-6
        colors = cmap(np.clip((fvals-vlo)/(vhi-vlo), 0, 1))
        yoffs = compute_density_aware_offsets(svals, bins=80, amplitude=0.34)
        ax_left.scatter(svals, y[fi]+yoffs, c=colors, s=10, alpha=0.84, linewidth=0, zorder=5)

    ax_left.axvline(0, color=ZERO_COLOR, linewidth=0.7, zorder=1)
    ax_left.set_xlim(-shap_max, shap_max)
    ax_left.set_ylim(-0.6, n-0.4)
    ax_left.set_yticks(y)
    ax_left.set_yticklabels(labels, fontsize=6.3)
    ax_left.set_xlabel("SHAP value", fontsize=7.5, color=GRAY, labelpad=2)
    ax_left.spines[["top","right","left"]].set_visible(False)
    ax_left.tick_params(left=False)
    return ax_left, ax_bar, mean_abs
