"""Create a publication-oriented HV regression OOF parity prototype.

Reads an existing sealed OOF prediction artifact and writes only prototype
figure files under manuscript/figures/_prototype_redesign_v2.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.gridspec import GridSpec


ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "manuscript" / "figures" / "_prototype_redesign_v2"
OOF_PATH = ROOT / "outputs" / "final_benchmark" / "oof_predictions" / (
    "performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv"
)


PALETTE = {
    "ink": "#27313f",
    "muted_gray": "#8b949e",
    "grid": "#d8dee9",
    "blue": "#3c6e9f",
    "teal": "#2b8c86",
    "red": "#9d4f52",
    "orange": "#c47a2c",
}


def set_style() -> None:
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
            "axes.edgecolor": PALETTE["ink"],
            "text.color": PALETTE["ink"],
            "axes.labelcolor": PALETTE["ink"],
            "xtick.color": PALETTE["ink"],
            "ytick.color": PALETTE["ink"],
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def save_figure(fig: plt.Figure, out_base: Path) -> None:
    out_base.parent.mkdir(parents=True, exist_ok=True)
    for suffix in [".svg", ".pdf", ".png"]:
        kwargs = {"bbox_inches": "tight"}
        if suffix == ".png":
            kwargs["dpi"] = 600
        fig.savefig(out_base.with_suffix(suffix), **kwargs)


def despine(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def r2_score(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    return float(1 - ss_res / ss_tot)


def smooth_hist(values: np.ndarray, bins: int = 36) -> tuple[np.ndarray, np.ndarray]:
    counts, edges = np.histogram(values, bins=bins, density=True)
    kernel = np.array([1, 2, 3, 2, 1], dtype=float)
    kernel /= kernel.sum()
    smooth = np.convolve(counts, kernel, mode="same")
    centers = 0.5 * (edges[:-1] + edges[1:])
    return centers, smooth


def rolling_median(x: np.ndarray, y: np.ndarray, bins: int = 18) -> tuple[np.ndarray, np.ndarray]:
    order = np.argsort(x)
    xs = x[order]
    ys = y[order]
    chunks = np.array_split(np.arange(len(xs)), bins)
    centers = []
    meds = []
    for idx in chunks:
        if len(idx) < 3:
            continue
        centers.append(np.median(xs[idx]))
        meds.append(np.median(ys[idx]))
    return np.asarray(centers), np.asarray(meds)


def load_oof() -> pd.DataFrame:
    df = pd.read_csv(OOF_PATH)
    required = {"release_row_id", "y_true", "y_pred"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns in {OOF_PATH}: {sorted(missing)}")
    grouped = (
        df.groupby("release_row_id", as_index=False)
        .agg(y_true=("y_true", "first"), y_pred=("y_pred", "mean"))
        .dropna(subset=["y_true", "y_pred"])
    )
    return grouped


def main() -> None:
    set_style()
    data = load_oof()
    x = data["y_true"].to_numpy(dtype=float)
    y = data["y_pred"].to_numpy(dtype=float)
    residual = y - x

    r2 = r2_score(x, y)
    rmse = float(np.sqrt(np.mean(residual**2)))
    mae = float(np.mean(np.abs(residual)))
    n = len(data)

    lo = float(min(x.min(), y.min()))
    hi = float(max(x.max(), y.max()))
    pad = 0.04 * (hi - lo)
    lims = (lo - pad, hi + pad)

    qx0, qx1 = np.quantile(x, [0.02, 0.98])
    qy0, qy1 = np.quantile(y, [0.02, 0.98])
    keep = (x >= qx0) & (x <= qx1) & (y >= qy0) & (y <= qy1)
    slope, intercept = np.polyfit(x[keep], y[keep], deg=1)
    line_x = np.linspace(*lims, 200)

    fig = plt.figure(figsize=(7.2, 7.0))
    fig.suptitle(
        "HV regression: out-of-fold prediction structure",
        y=0.995,
        fontsize=10,
        fontweight="bold",
    )
    gs = GridSpec(
        3,
        3,
        figure=fig,
        width_ratios=[1.0, 1.0, 0.42],
        height_ratios=[0.42, 1.0, 0.46],
        hspace=0.15,
        wspace=0.08,
    )
    ax_top = fig.add_subplot(gs[0, 0:2])
    ax_main = fig.add_subplot(gs[1, 0:2])
    ax_right = fig.add_subplot(gs[1, 2], sharey=ax_main)
    ax_res = fig.add_subplot(gs[2, 0:2], sharex=ax_main)
    ax_res_hist = fig.add_subplot(gs[2, 2], sharey=ax_res)

    # Marginal distributions.
    bins = np.linspace(lims[0], lims[1], 38)
    ax_top.hist(x, bins=bins, color=PALETTE["blue"], alpha=0.22, edgecolor="white", linewidth=0.3)
    ax_top.hist(y, bins=bins, color=PALETTE["red"], alpha=0.22, edgecolor="white", linewidth=0.3)
    for vals, color, label in [(x, PALETTE["blue"], "Observed HV"), (y, PALETTE["red"], "OOF predicted HV")]:
        centers, smooth = smooth_hist(vals)
        ax_top.plot(centers, smooth * len(vals) * np.diff(bins).mean(), color=color, lw=1.4, label=label)
    ax_top.legend(frameon=False, loc="upper right", ncol=2)
    ax_top.set_ylabel("Count")
    ax_top.set_xticklabels([])
    despine(ax_top)
    ax_top.grid(axis="y", color=PALETTE["grid"], alpha=0.45, linewidth=0.6)

    # Main parity plot.
    ax_main.scatter(
        x,
        y,
        c=residual,
        cmap="RdBu_r",
        vmin=-np.quantile(np.abs(residual), 0.95),
        vmax=np.quantile(np.abs(residual), 0.95),
        s=18,
        alpha=0.68,
        linewidth=0.25,
        edgecolor="white",
    )
    ax_main.plot(lims, lims, color="#222222", lw=1.1, ls=(0, (4, 3)), label="y = x")
    ax_main.plot(line_x, slope * line_x + intercept, color="#111111", lw=1.5, label="Robust fitted bias")
    ax_main.set_xlim(lims)
    ax_main.set_ylim(lims)
    ax_main.set_ylabel("OOF predicted HV")
    ax_main.legend(frameon=False, loc="lower right")
    ax_main.grid(color=PALETTE["grid"], alpha=0.6, linewidth=0.65)
    ax_main.text(
        0.04,
        0.96,
        f"OOF artifact metrics\nR$^2$ = {r2:.3f}\nRMSE = {rmse:.1f} HV\nMAE = {mae:.1f} HV\nn = {n}",
        transform=ax_main.transAxes,
        ha="left",
        va="top",
        fontsize=8,
        bbox={"boxstyle": "round,pad=0.32", "facecolor": "white", "edgecolor": PALETTE["grid"], "alpha": 0.92},
    )
    despine(ax_main)

    # Right predicted distribution.
    ax_right.hist(y, bins=bins, orientation="horizontal", color=PALETTE["red"], alpha=0.25, edgecolor="white")
    centers, smooth = smooth_hist(y)
    ax_right.plot(smooth * len(y) * np.diff(bins).mean(), centers, color=PALETTE["red"], lw=1.3)
    ax_right.set_xlabel("Count")
    ax_right.tick_params(labelleft=False)
    despine(ax_right)
    ax_right.grid(axis="x", color=PALETTE["grid"], alpha=0.45, linewidth=0.6)

    # Residual panel.
    ax_res.axhline(0, color="#222222", lw=1.0)
    ax_res.scatter(x, residual, c=residual, cmap="RdBu_r", s=15, alpha=0.62, linewidth=0.2, edgecolor="white")
    rx, ry = rolling_median(x, residual)
    ax_res.plot(rx, ry, color=PALETTE["orange"], lw=1.5, label="Binned median")
    ax_res.set_xlabel("Observed HV")
    ax_res.set_ylabel("Residual\n(pred. - obs.)")
    ax_res.legend(frameon=False, loc="upper right")
    ax_res.grid(color=PALETTE["grid"], alpha=0.6, linewidth=0.65)
    despine(ax_res)

    ax_res_hist.hist(residual, bins=28, orientation="horizontal", color=PALETTE["muted_gray"], alpha=0.35, edgecolor="white")
    ax_res_hist.axhline(0, color="#222222", lw=1.0)
    ax_res_hist.set_xlabel("Count")
    ax_res_hist.tick_params(labelleft=False)
    despine(ax_res_hist)
    ax_res_hist.grid(axis="x", color=PALETTE["grid"], alpha=0.45, linewidth=0.6)

    save_figure(fig, OUT_DIR / "fig5_parity_distribution_residual_v2")
    plt.close(fig)


if __name__ == "__main__":
    main()
