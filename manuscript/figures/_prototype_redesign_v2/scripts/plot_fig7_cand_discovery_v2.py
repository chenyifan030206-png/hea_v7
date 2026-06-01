"""Create CAND discovery prototype using real final innovation seal artifacts."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap, Normalize


ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "manuscript" / "figures" / "_prototype_redesign_v2"
FINAL_DIR = ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal"
SHORTLIST_PATH = FINAL_DIR / "05_candidate_shortlist.csv"
SCORES_PATH = FINAL_DIR / "05_candidate_scores.csv"

ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]
CAND_CENTER = {
    "candidate_id": "CAND-center",
    "Fe": 19.0,
    "Co": 16.0,
    "Ni": 29.0,
    "Cr": 23.0,
    "Al": 6.0,
    "Ti": 8.0,
    "experimental_role": "center reference composition",
}


def set_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "font.size": 7,
            "axes.titlesize": 8,
            "axes.labelsize": 7,
            "xtick.labelsize": 6.5,
            "ytick.labelsize": 6.5,
            "legend.fontsize": 6.5,
            "figure.dpi": 150,
            "savefig.dpi": 600,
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


def add_panel_label(ax: plt.Axes, label: str) -> None:
    ax.text(-0.10, 1.04, label, transform=ax.transAxes, fontweight="bold", fontsize=9, va="top")


def despine(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def composition_string(row: pd.Series) -> str:
    return "".join(f"{el}{int(round(float(row[el])))}" for el in ELEMENTS)


def role_label(role: str) -> str:
    mapping = {
        "high_priority": "high-priority validation",
        "reserve_or_boundary": "reserve / boundary",
        "center reference composition": "center reference",
    }
    return mapping.get(str(role), str(role).replace("_", " "))


def main() -> None:
    set_style()
    shortlist = pd.read_csv(SHORTLIST_PATH)
    pool = pd.read_csv(SCORES_PATH) if SCORES_PATH.exists() else pd.DataFrame()
    has_pool = len(pool) > 100 and {"benefit_score_v2", "phase_risk_penalty_v2", "final_innovation_score"}.issubset(pool.columns)

    fig = plt.figure(figsize=(7.2, 5.15), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.08, 1.0], height_ratios=[1.0, 0.72], wspace=0.12, hspace=0.18)
    ax_space = fig.add_subplot(gs[0, 0])
    ax_role = fig.add_subplot(gs[0, 1])
    ax_comp = fig.add_subplot(gs[1, :])

    marker_color = "#1B7F5A"
    edge = "#111827"

    if has_pool:
        x = pool["phase_risk_penalty_v2"].astype(float)
        y = pool["benefit_score_v2"].astype(float)
        ax_space.hexbin(
            x,
            y,
            gridsize=42,
            cmap="Greys",
            mincnt=1,
            linewidths=0,
            alpha=0.50,
        )
        ax_space.scatter(
            shortlist["phase_risk_penalty_v2"],
            shortlist["benefit_score_v2"],
            s=76,
            marker="*",
            color=marker_color,
            edgecolor=edge,
            linewidth=0.7,
            zorder=5,
        )
        offsets = {
            "CAND_00006": (-8, 24),
            "CAND_06220": (22, -18),
            "CAND_00595": (18, 22),
            "CAND_12941": (22, 18),
            "CAND_00002": (-45, -16),
        }
        for _, row in shortlist.iterrows():
            dx, dy = offsets.get(row["candidate_id"], (8, 8))
            ax_space.annotate(
                row["candidate_id"],
                xy=(row["phase_risk_penalty_v2"], row["benefit_score_v2"]),
                xytext=(dx, dy),
                textcoords="offset points",
                fontsize=7,
                arrowprops={"arrowstyle": "-", "lw": 0.55, "color": "#4b5563"},
            )
        ax_space.text(0.03, 0.96, "gray: full candidate pool", transform=ax_space.transAxes, ha="left", va="top", fontsize=6.5, color="#4b5563")
        ax_space.text(0.97, 0.08, "higher benefit", transform=ax_space.transAxes, ha="right", va="center", fontsize=6.5, color="#374151")
        ax_space.text(0.03, 0.08, "lower penalty", transform=ax_space.transAxes, ha="left", va="center", fontsize=6.5, color="#374151")
        ax_space.set_xlim(0.0, max(0.04, float(shortlist["phase_risk_penalty_v2"].max()) + 0.006))
        ax_space.set_ylim(float(shortlist["benefit_score_v2"].min()) - 0.025, float(shortlist["benefit_score_v2"].max()) + 0.025)
        ax_space.set_xlabel("Phase-compatibility penalty")
        ax_space.set_ylabel("Predicted benefit score")
    else:
        ax_space.scatter(
            shortlist["phase_risk_penalty_v2"],
            shortlist["benefit_score_v2"],
            s=76,
            marker="*",
            color=marker_color,
            edgecolor=edge,
            linewidth=0.7,
        )
        ax_space.set_xlabel("Phase-compatibility penalty")
        ax_space.set_ylabel("Predicted benefit score")

    ax_space.set_title("Validation-priority CAND positioning", loc="left", fontweight="bold")
    ax_space.grid(color="#d8dee9", alpha=0.55, linewidth=0.6)
    add_panel_label(ax_space, "a")
    despine(ax_space)

    # Role map: compact score lollipop; composition is handled in panel c.
    rank_df = shortlist.sort_values("final_rank")
    y_pos = np.arange(len(rank_df))
    score_min = float(rank_df["final_innovation_score"].min()) - 0.0025
    score_max = float(rank_df["final_innovation_score"].max()) + 0.0025
    ax_role.hlines(y_pos, score_min, rank_df["final_innovation_score"], color="#cbd5e1", lw=2.1)
    role_colors = ["#1B7F5A" if r == "high_priority" else "#C47A2C" for r in rank_df["experimental_role"]]
    ax_role.scatter(rank_df["final_innovation_score"], y_pos, s=54, color=role_colors, edgecolor=edge, linewidth=0.65, zorder=3)
    for i, (_, row) in enumerate(rank_df.iterrows()):
        ax_role.text(
            row["final_innovation_score"] + 0.00035,
            i,
            role_label(row["experimental_role"]),
            va="center",
            fontsize=6.5,
        )
    ax_role.set_yticks(y_pos, rank_df["candidate_id"])
    ax_role.invert_yaxis()
    ax_role.set_xlim(score_min, score_max + 0.011)
    ax_role.set_xlabel("Collaborative prioritization score")
    ax_role.set_title("CAND role map", loc="left", fontweight="bold")
    ax_role.grid(axis="x", color="#d8dee9", alpha=0.55, linewidth=0.6)
    add_panel_label(ax_role, "b")
    despine(ax_role)

    # Composition heat strip including CAND-center as reference only.
    comp_rows = rank_df.copy()
    if "CAND-center" not in set(comp_rows["candidate_id"]):
        comp_rows = pd.concat([comp_rows, pd.DataFrame([CAND_CENTER])], ignore_index=True)
    comp_data = comp_rows[ELEMENTS].astype(float).to_numpy()
    cmap = LinearSegmentedColormap.from_list("composition", ["#f7fbfb", "#b8d9d4", "#5a9f98", "#135f5b"])
    norm = Normalize(vmin=0, vmax=max(30.0, float(np.nanmax(comp_data))))
    im = ax_comp.imshow(comp_data, aspect="auto", cmap=cmap, norm=norm)
    ax_comp.set_xticks(np.arange(len(ELEMENTS)), ELEMENTS)
    ax_comp.set_yticks(np.arange(len(comp_rows)), comp_rows["candidate_id"])
    for i in range(comp_data.shape[0]):
        for j in range(comp_data.shape[1]):
            ax_comp.text(j, i, f"{comp_data[i, j]:.0f}", ha="center", va="center", fontsize=7, color="#111827")
    ax_comp.set_title("Nominal composition heat strip (at.%)", loc="left", fontweight="bold")
    add_panel_label(ax_comp, "c")
    cbar = fig.colorbar(im, ax=ax_comp, fraction=0.025, pad=0.018)
    cbar.set_label("at.%")
    cbar.outline.set_linewidth(0.6)
    ax_comp.tick_params(axis="both", length=0)
    for spine in ax_comp.spines.values():
        spine.set_visible(False)

    save_figure(fig, OUT_DIR / "fig7_cand_discovery_v2")
    plt.close(fig)


if __name__ == "__main__":
    main()
