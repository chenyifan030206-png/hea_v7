from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "workflow_audits" / "s4_3_fig7_source_package_20260610" / "S4_3_PHASE_RISK_LABELWISE_SHAP_TOP10.csv"
OUTDIR = ROOT / "figures_demo" / "s4_3_phase_labelwise_shap" / "20260616"


def shorten_feature(name: str) -> str:
    replacements = {
        "_weighted_mean": " mean",
        "_weighted_std": " std",
        "thermo_": "",
        "mechanism_": "",
        "composition_": "",
        "physical_": "",
    }
    out = str(name)
    for old, new in replacements.items():
        out = out.replace(old, new)
    out = out.replace("_", " ")
    return out


def display_label(label: str) -> str:
    labels = {
        "unknown_phase": "Unknown phase",
    }
    return labels.get(str(label), str(label))


def main() -> None:
    df = pd.read_csv(SOURCE)
    required = {"phase_label", "rank", "feature", "mean_abs_shap"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    labels = list(df.sort_values(["phase_label", "rank"])["phase_label"].drop_duplicates())
    if len(labels) != 9:
        raise ValueError(f"Expected 9 phase labels, found {len(labels)}: {labels}")

    max_x = df["mean_abs_shap"].max() * 1.12
    fig, axes = plt.subplots(3, 3, figsize=(12.4, 9.4), sharex=True)
    axes = axes.ravel()
    color = "#4C78A8"

    for ax, label in zip(axes, labels):
        sub = df[df["phase_label"] == label].sort_values("rank", ascending=False)
        if len(sub) != 10:
            raise ValueError(f"Expected 10 features for {label}, found {len(sub)}")
        ax.barh(range(len(sub)), sub["mean_abs_shap"], color=color, alpha=0.86)
        ax.set_yticks(range(len(sub)))
        ax.set_yticklabels([shorten_feature(v) for v in sub["feature"]], fontsize=7)
        ax.set_title(display_label(label), fontsize=10, pad=4)
        ax.set_xlim(0, max_x)
        ax.grid(axis="x", color="#D9D9D9", linewidth=0.5, alpha=0.8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_linewidth(0.6)
        ax.spines["bottom"].set_linewidth(0.6)
        ax.tick_params(axis="x", labelsize=8, width=0.6)
        ax.tick_params(axis="y", length=0)

    for ax in axes:
        ax.set_xlabel("Mean |SHAP|", fontsize=8)

    fig.text(
        0.5,
        0.018,
        "Bars show label-wise mean absolute SHAP values for the frozen phase-risk multilabel surrogate.",
        ha="center",
        va="bottom",
        fontsize=9,
    )
    fig.tight_layout(rect=(0.03, 0.055, 0.995, 0.99), w_pad=1.7, h_pad=1.4)

    OUTDIR.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf", "svg"):
        fig.savefig(OUTDIR / f"phase_risk_labelwise_shap_top10.{ext}", dpi=300)
    plt.close(fig)

    print(f"source={SOURCE}")
    print(f"outdir={OUTDIR}")
    print(f"labels={labels}")
    print(f"rows={len(df)}")


if __name__ == "__main__":
    main()
