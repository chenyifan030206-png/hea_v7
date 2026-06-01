"""Real-data smoke-test table figure for CAND nominal compositions."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "manuscript" / "figures" / "_realdata_plotting_test"
STYLE_DIR = ROOT / "manuscript" / "skills" / "plotting_templates"
sys.path.insert(0, str(STYLE_DIR))

from matplotlib_style_hea_v7 import PALETTE, save_figure, set_hea_v7_style


SHORTLIST = ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "05_candidate_shortlist.csv"


ROLE_MAP = {
    "CAND_00006": "primary",
    "CAND_06220": "near-neighbor",
    "CAND_00595": "perturbation",
    "CAND_12941": "perturbation",
    "CAND_00002": "boundary",
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if not SHORTLIST.exists():
        (OUT_DIR / "table2_missing_data.txt").write_text("No CAND shortlist composition artifact found.", encoding="utf-8")
        return
    df = pd.read_csv(SHORTLIST).sort_values("final_rank")
    elements = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]
    required = {"candidate_id", *elements}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing required composition columns in {SHORTLIST}")
    table = pd.DataFrame(
        {
            "Candidate": df["candidate_id"],
            "Nominal at.%": [
                " ".join(f"{el}{float(row[el]):.0f}" for el in elements)
                for _, row in df.iterrows()
            ],
            "Manuscript role": [ROLE_MAP.get(x, "validation-priority") for x in df["candidate_id"]],
            "Validation status": "planned validation-priority",
        }
    )
    set_hea_v7_style()
    fig, ax = plt.subplots(figsize=(6.8, 1.9), constrained_layout=True)
    ax.axis("off")
    tbl = ax.table(cellText=table.values, colLabels=table.columns, cellLoc="left", loc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(7)
    tbl.scale(1, 1.25)
    for (row, col), cell in tbl.get_celld().items():
        cell.set_edgecolor(PALETTE["light_gray"])
        cell.set_linewidth(0.5)
        if row == 0:
            cell.set_facecolor("#EEF2F7")
            cell.set_text_props(weight="bold", color=PALETTE["text"])
    out_base = OUT_DIR / "table2_real_cand_composition_test"
    save_figure(fig, out_base)
    plt.close(fig)
    (OUT_DIR / "table2_data_used.txt").write_text(str(SHORTLIST), encoding="utf-8")


if __name__ == "__main__":
    main()
