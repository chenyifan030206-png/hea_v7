"""Redesign Fig. 5 parity plot with explicit color groups."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.gridspec import GridSpec


ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "manuscript" / "figures" / "_prototype_redesign_v4"
OOF_PATH = ROOT / "outputs" / "final_benchmark" / "oof_predictions" / (
    "performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv"
)


def set_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "font.size": 7,
            "axes.titlesize": 8,
            "axes.labelsize": 7.5,
            "xtick.labelsize": 6.5,
            "ytick.labelsize": 6.5,
            "legend.fontsize": 6.5,
            "figure.dpi": 150,
            "savefig.dpi": 600,
            "axes.linewidth": 0.8,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def save(fig: plt.Figure, base: Path) -> None:
    base.parent.mkdir(parents=True, exist_ok=True)
    for ext in [".svg", ".pdf", ".png"]:
        kwargs = {"bbox_inches": "tight"}
        if ext == ".png":
            kwargs["dpi"] = 600
        fig.savefig(base.with_suffix(ext), **kwargs)


def despine(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def r2(y: np.ndarray, pred: np.ndarray) -> float:
    return float(1 - np.sum((y - pred) ** 2) / np.sum((y - np.mean(y)) ** 2))


def smooth_hist(values: np.ndarray, bins: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    counts, edges = np.histogram(values, bins=bins, density=False)
    kernel = np.array([1, 2, 3, 2, 1], dtype=float)
    kernel /= kernel.sum()
    return 0.5 * (edges[:-1] + edges[1:]), np.convolve(counts, kernel, mode="same")


def load_data() -> pd.DataFrame:
    df = pd.read_csv(OOF_PATH)
    out = (
        df.groupby("release_row_id", as_index=False)
        .agg(y_true=("y_true", "first"), y_pred=("y_pred", "mean"))
        .dropna()
    )
    out["residual"] = out["y_pred"] - out["y_true"]
    abs_res = out["residual"].abs()
    q90 = float(abs_res.quantile(0.90))
    q98 = float(out["y_true"].quantile(0.98))
    out["point_group"] = "inlier points"
    out.loc[abs_res >= q90, "point_group"] = "highlighted high-error points"
    out.loc[out["y_true"] >= q98, "point_group"] = "outlier tail points"
    return out


def main() -> None:
    set_style()
    df = load_data()
    x = df["y_true"].to_numpy(float)
    y = df["y_pred"].to_numpy(float)
    residual = df["residual"].to_numpy(float)
    lo, hi = min(x.min(), y.min()), max(x.max(), y.max())
    pad = 0.04 * (hi - lo)
    lims = (lo - pad, hi + pad)
    bins = np.linspace(*lims, 38)

    keep = (x >= np.quantile(x, 0.02)) & (x <= np.quantile(x, 0.98)) & (y >= np.quantile(y, 0.02)) & (y <= np.quantile(y, 0.98))
    slope, intercept = np.polyfit(x[keep], y[keep], deg=1)
    xx = np.linspace(*lims, 200)

    fig = plt.figure(figsize=(6.8, 5.7))
    gs = GridSpec(3, 3, figure=fig, width_ratios=[1, 1, 0.32], height_ratios=[0.32, 1, 0.38], hspace=0.12, wspace=0.10)
    ax_top = fig.add_subplot(gs[0, 0:2])
    ax_main = fig.add_subplot(gs[1, 0:2])
    ax_right = fig.add_subplot(gs[1, 2], sharey=ax_main)
    ax_res = fig.add_subplot(gs[2, 0:2], sharex=ax_main)
    ax_res_hist = fig.add_subplot(gs[2, 2], sharey=ax_res)

    blue = "#5DA5DA"
    warm = "#E17C05"
    tail = "#8E6C8A"
    gray = "#D9DEE7"
    ink = "#2F3742"

    for vals, color, label in [(x, blue, "observed HV"), (y, warm, "OOF predicted HV")]:
        ax_top.hist(vals, bins=bins, color=color, alpha=0.22, edgecolor="white", linewidth=0.25)
        centers, smoothed = smooth_hist(vals, bins)
        ax_top.plot(centers, smoothed, color=color, lw=1.25, label=label)
    ax_top.legend(frameon=False, ncol=2, loc="upper right")
    ax_top.set_ylabel("count")
    ax_top.tick_params(labelbottom=False)
    ax_top.grid(axis="y", color=gray, alpha=0.55, linewidth=0.55)
    despine(ax_top)

    group_style = {
        "inlier points": {"color": "#9EC9E2", "s": 18, "alpha": 0.55, "zorder": 2},
        "highlighted high-error points": {"color": warm, "s": 30, "alpha": 0.78, "zorder": 3},
        "outlier tail points": {"color": tail, "s": 34, "alpha": 0.84, "zorder": 4},
    }
    for group, style in group_style.items():
        sub = df[df["point_group"] == group]
        ax_main.scatter(sub["y_true"], sub["y_pred"], edgecolor="white", linewidth=0.28, label=group, **style)
    ax_main.plot(lims, lims, color=ink, lw=1.0, ls=(0, (4, 3)), label="y = x")
    ax_main.plot(xx, slope * xx + intercept, color="#0F172A", lw=1.45, label="fitted bias line")
    ax_main.set_xlim(lims)
    ax_main.set_ylim(lims)
    ax_main.set_ylabel("OOF predicted HV")
    ax_main.grid(color=gray, alpha=0.58, linewidth=0.55)
    metrics = f"OOF artifact metrics\nR$^2$ = {r2(x, y):.3f}\nRMSE = {np.sqrt(np.mean(residual**2)):.1f} HV\nMAE = {np.mean(np.abs(residual)):.1f} HV\nn = {len(df)}"
    ax_main.text(0.035, 0.965, metrics, transform=ax_main.transAxes, ha="left", va="top", fontsize=7, bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": gray, "alpha": 0.92})
    ax_main.legend(frameon=False, loc="lower right", ncol=1)
    despine(ax_main)

    ax_right.hist(y, bins=bins, orientation="horizontal", color=warm, alpha=0.22, edgecolor="white", linewidth=0.25)
    centers, smoothed = smooth_hist(y, bins)
    ax_right.plot(smoothed, centers, color=warm, lw=1.15)
    ax_right.set_xlabel("count")
    ax_right.tick_params(labelleft=False)
    ax_right.grid(axis="x", color=gray, alpha=0.55, linewidth=0.55)
    despine(ax_right)

    for group, style in group_style.items():
        sub = df[df["point_group"] == group]
        ax_res.scatter(sub["y_true"], sub["residual"], edgecolor="white", linewidth=0.2, **style)
    ax_res.axhline(0, color=ink, lw=0.95)
    order = np.argsort(x)
    chunks = np.array_split(order, 18)
    bx = [np.median(x[c]) for c in chunks if len(c) > 3]
    by = [np.median(residual[c]) for c in chunks if len(c) > 3]
    ax_res.plot(bx, by, color="#1F6F8B", lw=1.3, label="binned median")
    ax_res.legend(frameon=False, loc="upper right")
    ax_res.set_xlabel("Observed HV")
    ax_res.set_ylabel("residual\n(pred. - obs.)")
    ax_res.grid(color=gray, alpha=0.58, linewidth=0.55)
    despine(ax_res)

    rbins = np.linspace(residual.min(), residual.max(), 34)
    ax_res_hist.hist(residual, bins=rbins, orientation="horizontal", color="#BFC7D5", edgecolor="white", linewidth=0.25)
    ax_res_hist.axhline(0, color=ink, lw=0.95)
    ax_res_hist.set_xlabel("count")
    ax_res_hist.tick_params(labelleft=False)
    ax_res_hist.grid(axis="x", color=gray, alpha=0.55, linewidth=0.55)
    despine(ax_res_hist)

    ax_main.text(-0.10, 1.03, "a", transform=ax_main.transAxes, fontsize=10, fontweight="bold")
    ax_res.text(-0.10, 1.04, "b", transform=ax_res.transAxes, fontsize=10, fontweight="bold")
    save(fig, OUT_DIR / "fig5_parity_v4")
    plt.close(fig)

    note = """# FIG5 V4 DESIGN NOTE

## Point-color meaning

- Light blue-gray: inlier points, defined as samples below the 90th percentile of absolute residual.
- Warm orange: highlighted high-error points, defined as samples at or above the 90th percentile of absolute residual.
- Muted purple: outlier tail points, defined as samples in the upper 2% of observed HV.

## Palette change

The v2 residual colormap made three visual groups ambiguous. V4 uses explicit categorical colors and a legend so the reader can distinguish normal OOF structure, high-error cases, and high-HV tail cases without guessing.

## Preferred placement

This is a double-column candidate because it combines parity, marginal distributions, residual structure, and explicit point groups. A single-column version should remove marginal distributions or move residuals to Supplementary.
"""
    (OUT_DIR / "FIG5_V4_DESIGN_NOTE.md").write_text(note, encoding="utf-8")


if __name__ == "__main__":
    main()
