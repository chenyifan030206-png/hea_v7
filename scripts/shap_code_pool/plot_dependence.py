"""
Dependence mini-panel: SHAP value vs. descriptor value.

Each panel includes:
- Scatter (colored by P(positive class) or feature value).
- y=0 reference line.
- Median vertical line.
- Smoothed trend line (quantile-binned median + PCHIP).
- Optional descriptive transition marker (NOT a physical threshold).
- Full-height per-panel colorbar.
- Numeric legend (Median, Trend, optional Transition).
"""
import numpy as np
from matplotlib.lines import Line2D
from .plotting_style import ZERO_COLOR, TREND_COLOR, MEDIAN_COLOR, TRANS_COLOR, NAVY, GRAY

def compute_binned_median_trend(x, y, n_bins=20):
    """Quantile-binned median trend with PCHIP spline interpolation.

    Parameters:
        x (np.ndarray): Feature values.
        y (np.ndarray): SHAP values.
        n_bins (int): Number of quantile bins.

    Returns:
        tuple: (xs, ys) smoothed trend arrays, or (None, None) on failure.
    """
    if len(x) < n_bins * 3: return None, None
    try:
        from scipy.interpolate import PchipInterpolator
    except ImportError:
        return None, None
    xlo, xhi = np.percentile(x, [1, 99])
    mask = (x >= xlo) & (x <= xhi)
    xc, yc = x[mask], y[mask]
    if len(xc) < n_bins * 2: return None, None
    q_edges = np.linspace(0, 100, n_bins+1)
    bx, by = [], []
    for i in range(n_bins):
        lo, hi = np.percentile(xc, [q_edges[i], q_edges[i+1]])
        bm = (xc >= lo) & (xc < hi) if i < n_bins-1 else (xc >= lo) & (xc <= hi)
        if bm.sum() >= 3:
            bx.append(np.median(xc[bm])); by.append(np.median(yc[bm]))
    if len(bx) < 5: return None, None
    bx, by = np.array(bx), np.array(by)
    order = np.argsort(bx)
    try:
        pchip = PchipInterpolator(bx[order], by[order])
        xs = np.linspace(bx[order][0], bx[order][-1], 200)
        return xs, pchip(xs)
    except:
        return None, None

def compute_transition_point(x, y, trend_n_bins=20):
    """Detect descriptive transition: maximum |slope| near SHAP-zero crossing.

    This is a DESCRIPTIVE model-sensitivity marker, NOT a physical threshold.

    Parameters:
        x (np.ndarray): Feature values.
        y (np.ndarray): SHAP values.
        trend_n_bins (int): Bins for trend computation.

    Returns:
        tuple: (tx, ty, has_transition).
    """
    xs, ys = compute_binned_median_trend(x, y, trend_n_bins)
    if xs is None: return None, None, False
    dy = np.gradient(ys)
    zero_cross = np.argmin(np.abs(ys))
    sw = max(10, len(xs)//6)
    lo, hi = max(0, zero_cross-sw), min(len(xs)-1, zero_cross+sw)
    if hi > lo:
        idx = lo + np.argmax(np.abs(dy[lo:hi]))
        return xs[idx], ys[idx], abs(dy[idx]) > 0.0005
    return None, None, False

def choose_legend_location(x, y):
    """Pick the corner with lowest data density for legend placement.

    Parameters:
        x, y (np.ndarray): Data coordinates.

    Returns:
        str: Matplotlib legend location string.
    """
    xr, yr = x.max()-x.min() or 1, y.max()-y.min() or 1
    corners = {"upper right":(0.75,0.75,1.0,1.0), "upper left":(0.0,0.75,0.25,1.0),
               "lower right":(0.75,0.0,1.0,0.25), "lower left":(0.0,0.0,0.25,0.25)}
    best, best_d = "upper left", 1e9
    for loc, (x0,y0,x1,y1) in corners.items():
        d = ((x>=x.min()+x0*xr)&(x<=x.min()+x1*xr)&(y>=y.min()+y0*yr)&(y<=y.min()+y1*yr)).sum()
        if d < best_d: best_d = d; best = loc
    return best

def plot_dependence_panel(ax, x, shap_y, color_values, label, cmap, cbar_label,
                          show_cbar_label=False, show_y_label=False):
    """Draw one dependence mini-panel.

    Parameters:
        ax: matplotlib Axes.
        x (np.ndarray): Feature values.
        shap_y (np.ndarray): SHAP values.
        color_values (np.ndarray): Values for point coloring (P(positive) or feature value).
        label (str): Display label for x-axis.
        cmap: matplotlib Colormap.
        cbar_label (str): Colorbar label.
        show_cbar_label (bool): Whether this panel's colorbar gets a label.
        show_y_label (bool): Whether this panel gets a y-axis label.
    """
    ax.scatter(x, shap_y, c=color_values, cmap=cmap, vmin=0, vmax=1,
               s=5, alpha=0.62, linewidth=0, rasterized=True, zorder=2)
    ax.axhline(0, color=ZERO_COLOR, linewidth=0.7, zorder=1)
    med = np.median(x)
    ax.axvline(med, color=MEDIAN_COLOR, linewidth=0.7, linestyle="--", alpha=0.75, zorder=1)
    # Trend
    xs, ys = compute_binned_median_trend(x, shap_y, n_bins=20)
    if xs is not None:
        ax.plot(xs, ys, color=TREND_COLOR, linewidth=1.2, alpha=0.90, zorder=3)
    # Transition
    tx, ty, has_trans = compute_transition_point(x, shap_y)
    if has_trans and tx is not None:
        ax.axvline(tx, color=TRANS_COLOR, linewidth=0.8, linestyle="dotted", alpha=0.75, zorder=1)
    ax.set_xlabel(label, fontsize=6.0, color=NAVY, labelpad=1)
    ax.spines[["top","right"]].set_visible(False)
    ax.tick_params(labelsize=5.0)
    if show_y_label: ax.set_ylabel("SHAP", fontsize=6.0, color=GRAY)
    # Legend
    loc = choose_legend_location(x, shap_y)
    hh = [Line2D([0],[0],color=TREND_COLOR,lw=1.2,label="Trend fit")]
    if has_trans and tx is not None:
        hh.append(Line2D([0],[0],color=TRANS_COLOR,lw=0.8,ls="dotted",label=f"Turning point: {tx:.2f}"))
    hh.append(Line2D([0],[0],color=MEDIAN_COLOR,lw=0.7,ls="--",label=f"Median: {med:.2f}"))
    ax.legend(handles=hh, fontsize=4.5, loc=loc, framealpha=0.60, edgecolor="none")
