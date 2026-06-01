"""Create Fig. 6 descriptor interpretation prototype from available artifacts.

If raw per-sample SHAP arrays are absent, this script intentionally generates
only a descriptor-group contribution audit from summary artifacts.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap


ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "manuscript" / "figures" / "_prototype_redesign_v2"
GROUP_PATH = ROOT / "reports" / "shap_group_importance.csv"


GROUP_LABELS = {
    "X_comp": "composition",
    "X_feconicralti_mechanism": "FeCoNiCrAlTi\ndescriptors",
    "X_phys_basic": "physical\ndescriptors",
    "X_processing_context": "processing /\ncontext",
    "X_thermo_active": "thermodynamic\ndescriptors",
}

TASK_LABELS = {
    "performance_hv_regression": "HV regression",
    "performance_hv_high_cls": "HV-high",
    "performance_yield_high_cls": "YS-high",
    "performance_uts_high_cls": "UTS-high",
    "performance_elong_good_cls": "EL-good",
    "phase_risk_multilabel": "phase support",
}

COLORS = {
    "composition": "#4C78A8",
    "FeCoNiCrAlTi\ndescriptors": "#7A5195",
    "physical\ndescriptors": "#2A9D8F",
    "processing /\ncontext": "#E09F3E",
    "thermodynamic\ndescriptors": "#8AB17D",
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
    ax.text(-0.08, 1.05, label, transform=ax.transAxes, fontweight="bold", fontsize=10, va="top")


def despine(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def detect_raw_shap_artifacts() -> bool:
    raw_patterns = ["*shap*.npz", "*shap*.parquet", "*explanation*.pkl", "*shap*.pkl", "*shap*.joblib"]
    for pattern in raw_patterns:
        matches = [p for p in ROOT.rglob(pattern) if ".git" not in p.parts]
        if matches:
            return True
    return False


def plot_group_audit() -> None:
    df = pd.read_csv(GROUP_PATH)
    df["task_label"] = df["task"].map(TASK_LABELS).fillna(df["task"])
    df["group_label"] = df["feature_group"].map(GROUP_LABELS).fillna(df["feature_group"])
    df["norm"] = df["normalized_group_importance"].fillna(0.0)

    order_tasks = [label for key, label in TASK_LABELS.items() if label in set(df["task_label"])]
    order_groups = [GROUP_LABELS[key] for key in GROUP_LABELS if GROUP_LABELS[key] in set(df["group_label"])]
    pivot = (
        df.pivot_table(index="task_label", columns="group_label", values="norm", aggfunc="sum")
        .reindex(index=order_tasks, columns=order_groups)
        .fillna(0.0)
    )

    set_style()
    fig = plt.figure(figsize=(7.4, 4.6), constrained_layout=True)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.35, 1.0], wspace=0.12)
    ax_stack = fig.add_subplot(gs[0, 0])
    ax_heat = fig.add_subplot(gs[0, 1])

    y = np.arange(len(pivot.index))
    left = np.zeros(len(pivot.index))
    for group in pivot.columns:
        values = pivot[group].to_numpy()
        ax_stack.barh(
            y,
            values,
            left=left,
            height=0.62,
            color=COLORS.get(group, "#9CA3AF"),
            edgecolor="white",
            linewidth=0.6,
            label=group.replace("\n", " "),
        )
        for i, value in enumerate(values):
            if value >= 0.09:
                ax_stack.text(left[i] + value / 2, i, f"{value:.0%}", ha="center", va="center", color="white", fontsize=7)
        left += values

    ax_stack.set_yticks(y, pivot.index)
    ax_stack.invert_yaxis()
    ax_stack.set_xlim(0, 1)
    ax_stack.set_xlabel("Normalized descriptor-group contribution")
    ax_stack.set_title("Descriptor-group contribution audit", loc="left", fontweight="bold")
    ax_stack.grid(axis="x", color="#d8dee9", alpha=0.55, linewidth=0.6)
    ax_stack.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.36), ncol=2)
    add_panel_label(ax_stack, "a")
    despine(ax_stack)

    cmap = LinearSegmentedColormap.from_list("hea_teal", ["#f7fbfb", "#c9e4df", "#5aa59d", "#1f6f6a"])
    im = ax_heat.imshow(pivot.to_numpy(), aspect="auto", cmap=cmap, vmin=0, vmax=max(0.55, float(pivot.max().max())))
    ax_heat.set_xticks(np.arange(len(pivot.columns)), [g.replace("\n", " ") for g in pivot.columns], rotation=45, ha="right")
    ax_heat.set_yticks(np.arange(len(pivot.index)), pivot.index)
    ax_heat.set_title("Task-by-group contribution matrix", loc="left", fontweight="bold")
    for i in range(pivot.shape[0]):
        for j in range(pivot.shape[1]):
            val = pivot.iat[i, j]
            ax_heat.text(j, i, f"{val:.2f}", ha="center", va="center", fontsize=6, color="#1f2937")
    add_panel_label(ax_heat, "b")
    cbar = fig.colorbar(im, ax=ax_heat, fraction=0.046, pad=0.03)
    cbar.set_label("Normalized contribution")
    cbar.outline.set_linewidth(0.6)

    fig.text(
        0.01,
        0.01,
        "Summary artifact only; feature-level SHAP beeswarm/dependence panels require frozen per-sample SHAP values.",
        fontsize=7,
        color="#4b5563",
    )
    save_figure(fig, OUT_DIR / "figS_descriptor_group_contribution_audit_v2")
    plt.close(fig)


def main() -> None:
    if detect_raw_shap_artifacts():
        # The project currently has summary tables but no verified companion
        # feature-value matrix for true beeswarm/dependence rendering.
        plot_group_audit()
    else:
        plot_group_audit()


if __name__ == "__main__":
    main()
