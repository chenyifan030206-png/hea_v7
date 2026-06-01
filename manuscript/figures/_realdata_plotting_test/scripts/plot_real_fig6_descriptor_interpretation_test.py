"""Real-data smoke-test plot for Fig. 6 descriptor interpretation."""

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


GROUP_IMPORTANCE = ROOT / "reports" / "shap_group_importance.csv"
GLOBAL_IMPORTANCE = ROOT / "reports" / "shap_global_importance.csv"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if GROUP_IMPORTANCE.exists():
        group = pd.read_csv(GROUP_IMPORTANCE)
        required = {"task", "feature_group", "normalized_group_importance"}
        if not required.issubset(group.columns):
            raise ValueError(f"Missing required columns in {GROUP_IMPORTANCE}")
        task_order = [
            "performance_hv_regression",
            "performance_hv_high_cls",
            "performance_ys_high_cls",
            "performance_uts_high_cls",
            "performance_elong_good_cls",
            "phase_risk_internal",
        ]
        group = group[group["task"].isin(task_order)].copy()
        pivot = (
            group.pivot_table(index="task", columns="feature_group", values="normalized_group_importance", aggfunc="sum")
            .reindex(task_order)
            .fillna(0)
        )
        set_hea_v7_style()
        fig, ax = plt.subplots(figsize=(6.8, 3.2), constrained_layout=True)
        colors = [PALETTE["blue"], PALETTE["teal"], PALETTE["purple"], PALETTE["orange"], "#C99A00", PALETTE["green"]]
        left = np.zeros(len(pivot))
        for idx, col in enumerate(pivot.columns):
            values = pivot[col].to_numpy(float)
            ax.barh(np.arange(len(pivot)), values, left=left, color=colors[idx % len(colors)], label=col, height=0.68)
            left += values
        ax.set_yticks(np.arange(len(pivot)))
        ax.set_yticklabels([x.replace("performance_", "").replace("_", " ") for x in pivot.index])
        ax.set_xlabel("Normalized group contribution")
        ax.set_title("Descriptor-group interpretation smoke-test", pad=4)
        ax.legend(frameon=False, loc="center left", bbox_to_anchor=(1.01, 0.5))
        add_panel_label(ax, "(a)")
        despine(ax)
        ax.grid(True, axis="x", color=PALETTE["light_gray"], alpha=0.35, linewidth=0.6)
        out_base = OUT_DIR / "fig6_real_descriptor_interpretation_test"
        save_figure(fig, out_base)
        plt.close(fig)
        (OUT_DIR / "fig6_data_used.txt").write_text(str(GROUP_IMPORTANCE), encoding="utf-8")
        return

    if GLOBAL_IMPORTANCE.exists():
        imp = pd.read_csv(GLOBAL_IMPORTANCE).sort_values("mean_abs_shap", ascending=False).head(15)
        set_hea_v7_style()
        fig, ax = plt.subplots(figsize=(3.6, 4.6), constrained_layout=True)
        ax.barh(np.arange(len(imp)), imp["mean_abs_shap"].to_numpy(float), color=PALETTE["blue"])
        ax.set_yticks(np.arange(len(imp)))
        ax.set_yticklabels(imp["feature"])
        ax.invert_yaxis()
        ax.set_xlabel("mean(|SHAP|)")
        ax.set_title("Feature importance smoke-test", pad=4)
        add_panel_label(ax, "(a)")
        despine(ax)
        out_base = OUT_DIR / "fig6_real_descriptor_interpretation_test"
        save_figure(fig, out_base)
        plt.close(fig)
        (OUT_DIR / "fig6_data_used.txt").write_text(str(GLOBAL_IMPORTANCE), encoding="utf-8")
        return

    (OUT_DIR / "fig6_missing_data.txt").write_text("No SHAP/group-importance artifact found.", encoding="utf-8")


if __name__ == "__main__":
    main()
