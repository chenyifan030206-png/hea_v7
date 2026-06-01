"""Publication-oriented CAND discovery prototype."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap, Normalize


ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "manuscript" / "figures" / "_prototype_redesign_v4"
FINAL_DIR = ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal"
SCORES = FINAL_DIR / "05_candidate_scores.csv"
SHORTLIST = FINAL_DIR / "05_candidate_shortlist.csv"
ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]

CENTER = {"candidate_id": "CAND-center", "Fe": 19.0, "Co": 16.0, "Ni": 29.0, "Cr": 23.0, "Al": 6.0, "Ti": 8.0}
ROLE_COLUMNS = ["primary", "near-neighbor", "perturbation", "boundary", "center reference"]
ROLE_MAP = {
    "CAND_00006": "primary",
    "CAND_06220": "near-neighbor",
    "CAND_00595": "perturbation",
    "CAND_12941": "perturbation",
    "CAND_00002": "boundary",
    "CAND-center": "center reference",
}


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


def add_label(ax: plt.Axes, label: str) -> None:
    ax.text(-0.06, 1.04, label, transform=ax.transAxes, fontsize=10, fontweight="bold", va="top")


def despine(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def main() -> None:
    set_style()
    pool = pd.read_csv(SCORES)
    short = pd.read_csv(SHORTLIST).sort_values("final_rank")
    short["callout"] = [f"C{i}" for i in range(1, len(short) + 1)]
    callout_map = dict(zip(short["candidate_id"], short["callout"]))

    fig = plt.figure(figsize=(7.4, 5.4), constrained_layout=True)
    gs = fig.add_gridspec(2, 3, height_ratios=[1.35, 1.0], width_ratios=[1.35, 0.70, 1.05], hspace=0.16, wspace=0.12)
    ax_space = fig.add_subplot(gs[0, :2])
    ax_legend = fig.add_subplot(gs[0, 2])
    ax_role = fig.add_subplot(gs[1, 0])
    ax_comp = fig.add_subplot(gs[1, 1:])

    x = pool["phase_risk_penalty_v2"].astype(float)
    y = pool["benefit_score_v2"].astype(float)
    ax_space.hexbin(x, y, gridsize=45, cmap="Greys", mincnt=1, linewidths=0, alpha=0.48)
    marker_by_role = {"primary": "*", "near-neighbor": "D", "perturbation": "o", "boundary": "^"}
    color_by_role = {"primary": "#0B7A53", "near-neighbor": "#3B82A0", "perturbation": "#7A5195", "boundary": "#D08C2F"}
    for _, row in short.iterrows():
        role = ROLE_MAP.get(row["candidate_id"], "perturbation")
        ax_space.scatter(
            row["phase_risk_penalty_v2"],
            row["benefit_score_v2"],
            marker=marker_by_role[role],
            s=86,
            color=color_by_role[role],
            edgecolor="#111827",
            linewidth=0.75,
            zorder=4,
        )
        ax_space.text(row["phase_risk_penalty_v2"], row["benefit_score_v2"], row["callout"], ha="center", va="center", fontsize=6.5, color="white", fontweight="bold", zorder=5)
    ax_space.set_xlim(0.0, max(0.040, float(short["phase_risk_penalty_v2"].max()) + 0.006))
    ax_space.set_ylim(float(short["benefit_score_v2"].min()) - 0.020, float(short["benefit_score_v2"].max()) + 0.020)
    ax_space.set_xlabel("Phase-compatibility penalty")
    ax_space.set_ylabel("Predicted benefit score")
    ax_space.grid(color="#d8dee9", alpha=0.55, linewidth=0.55)
    ax_space.annotate("higher benefit", xy=(0.95, 0.92), xytext=(0.70, 0.92), xycoords="axes fraction", arrowprops={"arrowstyle": "->", "lw": 0.75}, ha="center", va="center")
    ax_space.annotate("lower penalty", xy=(0.06, 0.09), xytext=(0.28, 0.09), xycoords="axes fraction", arrowprops={"arrowstyle": "->", "lw": 0.75}, ha="center", va="center")
    add_label(ax_space, "a")
    despine(ax_space)

    ax_legend.axis("off")
    ax_legend.text(0.0, 0.98, "CAND mapping", fontsize=8, fontweight="bold", va="top")
    for i, row in enumerate(short.itertuples()):
        y0 = 0.84 - i * 0.145
        role = ROLE_MAP.get(row.candidate_id, "perturbation")
        ax_legend.scatter(0.04, y0, marker=marker_by_role[role], s=58, color=color_by_role[role], edgecolor="#111827", linewidth=0.6)
        comp = "".join(f"{el}{int(round(getattr(row, el)))}" for el in ELEMENTS)
        ax_legend.text(0.12, y0, f"{row.callout}: {row.candidate_id}\n{role}; {comp}", va="center", fontsize=6.3)
    ax_legend.set_xlim(0, 1)
    ax_legend.set_ylim(0, 1)

    comp_rows = pd.concat([short[ELEMENTS + ["candidate_id"]], pd.DataFrame([CENTER])], ignore_index=True)
    role_matrix = np.zeros((len(comp_rows), len(ROLE_COLUMNS)))
    for i, cid in enumerate(comp_rows["candidate_id"]):
        role = ROLE_MAP.get(cid)
        if role in ROLE_COLUMNS:
            role_matrix[i, ROLE_COLUMNS.index(role)] = 1
    ax_role.imshow(role_matrix, aspect="auto", cmap=LinearSegmentedColormap.from_list("role", ["#ffffff", "#2A9D8F"]), vmin=0, vmax=1)
    ax_role.set_yticks(np.arange(len(comp_rows)), comp_rows["candidate_id"])
    ax_role.set_xticks(np.arange(len(ROLE_COLUMNS)), ROLE_COLUMNS, rotation=45, ha="right")
    ax_role.set_title("Compact CAND role matrix", loc="left", fontweight="bold")
    ax_role.tick_params(length=0)
    for spine in ax_role.spines.values():
        spine.set_visible(False)
    add_label(ax_role, "b")

    comp_data = comp_rows[ELEMENTS].astype(float).to_numpy()
    cmap = LinearSegmentedColormap.from_list("comp", ["#f7fbfb", "#b8d9d4", "#5a9f98", "#135f5b"])
    im = ax_comp.imshow(comp_data, aspect="auto", cmap=cmap, norm=Normalize(vmin=0, vmax=30))
    ax_comp.set_yticks(np.arange(len(comp_rows)), comp_rows["candidate_id"])
    ax_comp.set_xticks(np.arange(len(ELEMENTS)), ELEMENTS)
    ax_comp.set_title("Nominal composition heat strip (at.%)", loc="left", fontweight="bold")
    for i in range(comp_data.shape[0]):
        for j in range(comp_data.shape[1]):
            ax_comp.text(j, i, f"{comp_data[i, j]:.0f}", ha="center", va="center", fontsize=6.4, color="#111827")
    ax_comp.tick_params(length=0)
    for spine in ax_comp.spines.values():
        spine.set_visible(False)
    cbar = fig.colorbar(im, ax=ax_comp, fraction=0.025, pad=0.012)
    cbar.set_label("at.%")
    cbar.outline.set_linewidth(0.5)
    add_label(ax_comp, "c")

    save(fig, OUT_DIR / "fig7_cand_discovery_v4")
    plt.close(fig)

    note = """# FIG7 V4 DESIGN NOTE

## Changes from v2

- Replaced long point labels with numbered callouts C1-C5.
- Moved candidate identity, role, and composition mapping into a clean legend block outside the score-space panel.
- Used distinct marker shapes for primary, near-neighbor, perturbation, and boundary roles.
- Converted repeated role text into a compact role matrix.
- Retained CAND-center only as a center reference composition in the role/composition panels.

## Overlap control

The CAND points are tightly clustered in the real score-space. V4 avoids label overlap by drawing only short callout labels on the points and placing the detailed mapping outside the axis.

## Manuscript suitability

This version is closer to a manuscript figure because it separates three messages: score-space positioning, candidate role assignment, and nominal composition comparison.
"""
    (OUT_DIR / "FIG7_V4_DESIGN_NOTE.md").write_text(note, encoding="utf-8")


if __name__ == "__main__":
    main()
