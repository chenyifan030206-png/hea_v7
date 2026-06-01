"""Pareto-guided candidate projection.

The plot reads existing project Pareto assignment data. It does not recompute
objective scores, rerank candidates, or infer a new Pareto front.
"""

import matplotlib.pyplot as plt
import numpy as np

from .data_constants import CANDIDATE_POOL_SIZE, VC_COMPOSITIONS
from .io_utils import load_pareto_data
from .style import COLORS, clean_axes, save_figure


LABEL_OFFSETS = {
    "VC-1": (10, 18),
    "VC-2": (10, -12),
    "VC-3": (-42, 12),
    "VC-4": (-48, 22),
    "VC-5": (12, -2),
    "VC-6": (-58, -4),
    "VC-S1": (12, -18),
}


def _vc_rows(df):
    found = {}
    for name, comp in VC_COMPOSITIONS.items():
        mask = np.ones(len(df), dtype=bool)
        for element, value in comp.items():
            mask &= np.isclose(df[element].to_numpy(float), value, atol=0.55)
        matches = df.loc[mask]
        if not matches.empty:
            found[name] = matches.iloc[0]
    return found


def _sample_background(df):
    # Sampling is visual thinning only; the candidate pool size is reported from
    # the source table and no candidate-screening result is changed.
    n = min(18000, len(df))
    return df.sample(n=n, random_state=20260525) if len(df) > n else df.copy()


def _annotate_vcs(ax, vc_rows):
    for name, row in vc_rows.items():
        ax.scatter(row["O4"], row["O1"], s=42, facecolor=COLORS["vc_marker"], edgecolor=COLORS["navy"], linewidth=0.7, zorder=8)
        dx, dy = LABEL_OFFSETS.get(name, (5, 5))
        ax.annotate(name, (row["O4"], row["O1"]), xytext=(dx, dy), textcoords="offset points",
                    fontsize=5.7, fontweight="bold", color=COLORS["navy"], zorder=9)


def plot_clean_scatter(generated_files, diagnostics):
    df = load_pareto_data()
    sample = _sample_background(df)
    vc_rows = _vc_rows(df)
    front = sample["pareto_front_rank"] <= 2
    fig, ax = plt.subplots(figsize=(3.9, 2.85))
    ax.scatter(sample.loc[~front, "O4"], sample.loc[~front, "O1"], s=2.0, color=COLORS["candidate"], alpha=0.15, linewidth=0, rasterized=True)
    ax.scatter(sample.loc[front, "O4"], sample.loc[front, "O1"], s=5.5, color=COLORS["pareto"], alpha=0.78, linewidth=0, rasterized=True)
    _annotate_vcs(ax, vc_rows)
    ax.set_xlabel("Phase compatibility (O4)", fontsize=7.5)
    ax.set_ylabel("Strengthening benefit (O1)", fontsize=7.5)
    ax.text(0.02, 0.98, f"{len(df):,} candidates", transform=ax.transAxes, va="top", ha="left",
            fontsize=6.4, color=COLORS["muted"])
    clean_axes(ax)
    diagnostics["pareto_rows"] = len(df)
    diagnostics["pareto_candidate_pool_matches_verified"] = len(df) == CANDIDATE_POOL_SIZE
    diagnostics["vc_matches"] = sorted(vc_rows)
    diagnostics["pareto_highlight_rule"] = "pareto_front_rank <= 2 from source CSV"
    return save_figure(fig, "C_pareto_clean_scatter_styleA", generated_files)


def plot_hexbin_background(generated_files, diagnostics):
    df = load_pareto_data()
    vc_rows = _vc_rows(df)
    front_df = df[df["pareto_front_rank"] <= 2]
    fig, ax = plt.subplots(figsize=(3.9, 2.85))
    ax.hexbin(df["O4"], df["O1"], gridsize=42, mincnt=1, cmap="Blues", alpha=0.28, linewidths=0)
    ax.scatter(front_df["O4"], front_df["O1"], s=6.0, color=COLORS["threshold"], alpha=0.78, linewidth=0, rasterized=True)
    _annotate_vcs(ax, vc_rows)
    ax.set_xlabel("Phase compatibility (O4)", fontsize=7.5)
    ax.set_ylabel("Strengthening benefit (O1)", fontsize=7.5)
    ax.text(0.02, 0.98, "density background; source objectives unchanged", transform=ax.transAxes,
            va="top", ha="left", fontsize=6.1, color=COLORS["muted"])
    clean_axes(ax)
    return save_figure(fig, "C_pareto_hexbin_styleB", generated_files)


def generate(generated_files, diagnostics):
    return [plot_clean_scatter(generated_files, diagnostics), plot_hexbin_background(generated_files, diagnostics)]
