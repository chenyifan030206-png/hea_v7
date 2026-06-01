"""Real-data smoke-test plot for Fig. 7 CAND discovery."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "manuscript" / "figures" / "_realdata_plotting_test"
STYLE_DIR = ROOT / "manuscript" / "skills" / "plotting_templates"
sys.path.insert(0, str(STYLE_DIR))

from matplotlib_style_hea_v7 import PALETTE, add_panel_label, despine, save_figure, set_hea_v7_style


SHORTLIST = ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "05_candidate_shortlist.csv"


ROLE_MAP = {
    "CAND_00006": "primary",
    "CAND_06220": "near-neighbor",
    "CAND_00595": "perturbation",
    "CAND_12941": "perturbation",
    "CAND_00002": "boundary",
    "CAND-center": "center",
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if not SHORTLIST.exists():
        (OUT_DIR / "fig7_missing_data.txt").write_text("No CAND shortlist/scores artifact found.", encoding="utf-8")
        return
    df = pd.read_csv(SHORTLIST)
    required = {"candidate_id", "total_risk_gated_score_v2", "benefit_score_v2", "phase_risk_penalty_v2", "final_rank"}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing required columns in {SHORTLIST}")
    df = df.sort_values("final_rank").copy()
    df["role_for_plot"] = df["candidate_id"].map(ROLE_MAP).fillna(df.get("experimental_role", "validation-priority"))
    set_hea_v7_style()
    fig = plt.figure(figsize=(6.7, 3.25), constrained_layout=True)
    axes = fig.subplot_mosaic([["score", "space"]], width_ratios=[1.05, 1.0])
    ax = axes["score"]
    ax2 = axes["space"]

    y = np.arange(len(df))
    ax.hlines(y, 0, df["total_risk_gated_score_v2"], color=PALETTE["light_gray"], linewidth=2.0)
    ax.scatter(df["total_risk_gated_score_v2"], y, color=PALETTE["green"], edgecolor="#111827", linewidth=0.6, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(df["candidate_id"])
    ax.invert_yaxis()
    ax.set_xlabel("Risk-gated score")
    ax.set_title("Validation-priority CAND ranking", pad=4)
    add_panel_label(ax, "(a)")
    despine(ax)
    ax.grid(True, axis="x", color=PALETTE["light_gray"], alpha=0.35, linewidth=0.6)

    colors = [PALETTE["green"], PALETTE["teal"], PALETTE["blue"], PALETTE["orange"], PALETTE["purple"]]
    for idx, row in df.iterrows():
        ax2.scatter(
            row["phase_risk_penalty_v2"],
            row["benefit_score_v2"],
            s=60,
            color=colors[int(row["final_rank"] - 1) % len(colors)],
            edgecolor="#111827",
            linewidth=0.7,
        )
        ax2.annotate(row["candidate_id"], (row["phase_risk_penalty_v2"], row["benefit_score_v2"]), xytext=(4, 3), textcoords="offset points", fontsize=7)
    ax2.set_xlabel("Phase-compatibility penalty")
    ax2.set_ylabel("Benefit score")
    ax2.set_title("CAND score-space positioning", pad=4)
    add_panel_label(ax2, "(b)")
    despine(ax2)
    ax2.grid(True, color=PALETTE["light_gray"], alpha=0.35, linewidth=0.6)

    out_base = OUT_DIR / "fig7_real_cand_discovery_test"
    save_figure(fig, out_base)
    plt.close(fig)
    (OUT_DIR / "fig7_data_used.txt").write_text(str(SHORTLIST), encoding="utf-8")


if __name__ == "__main__":
    main()
