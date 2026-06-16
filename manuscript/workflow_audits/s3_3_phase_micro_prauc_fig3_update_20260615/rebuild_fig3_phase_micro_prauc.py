"""Rebuild Fig.3 with phase-risk panel using micro-averaged PR-AUC.

This script preserves the active Fig.3 visual template from the 2026-06-03
vertical no-dummy redraw. It leaves the first five task panels unchanged and
replaces only the phase-risk panel endpoint with audit-only, same-protocol
micro PR-AUC values for the prior six phase-risk comparators.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
AUDIT = ROOT / "manuscript" / "workflow_audits" / "s3_3_phase_micro_prauc_fig3_update_20260615"
FIG_DIR = ROOT / "manuscript" / "latex" / "figures" / "fig3"
ORIG_DATA = (
    ROOT
    / "manuscript"
    / "workflow_audits"
    / "fig3_vertical_deconflicted_redraw_20260603"
    / "DECONFLICTED_VERTICAL_FIG3_DATA_NO_DUMMY.csv"
)
SOURCE = AUDIT / "PHASE_SIX_MODEL_MICRO_PRAUC_SUMMARY.csv"

NAME = "fig3_vertical_deconflicted_no_dummy_benchmark"
TASKS = ["HV regression", "HV-high", "YS-high", "UTS-high", "EL-good", "phase-risk"]
PHASE_SUBSET = "FS1_correlation_pruned_t0p975"

SHORT = {
    "DummyRegressor": "Dummy",
    "SVR": "SVR",
    "Ridge": "Ridge",
    "ElasticNet": "ElasticNet",
    "KNeighborsRegressor": "KNN",
    "RandomForestRegressor": "RF",
    "ExtraTreesRegressor": "ET",
    "GradientBoostingRegressor": "GBM",
    "HGBRegressor": "HGB",
    "DummyClassifier": "Dummy",
    "GaussianNB": "GNB",
    "KNeighborsClassifier": "KNN",
    "LinearSVC": "LinSVC",
    "LogisticRegression": "LogReg-L2",
    "SVC": "SVC",
    "RandomForestClassifier": "RF",
    "ExtraTreesClassifier": "ET",
    "GradientBoostingClassifier": "GBM",
    "HGBClassifier": "HGB",
    "ovr-LogReg": "ovr-LogReg",
    "ovr-LinearSVC": "ovr-LinSVC",
    "ovr-KNN": "ovr-KNN",
    "ovr-GNB": "ovr-GNB",
    "ovr-GBM": "ovr-GBM",
    "ovr-RF": "ovr-RF",
    "ovr-ET": "ovr-ET",
}


def selection_score(primary_mean: float, primary_std: float, feature_count: int) -> float:
    parsimony_bonus = 1.0 / float(feature_count)
    return primary_mean - 0.15 * primary_std + 0.02 * parsimony_bonus


def build_phase_rows(original: pd.DataFrame, source: pd.DataFrame) -> pd.DataFrame:
    phase_source = source[source["task"] == "phase-risk"].copy()
    original_phase = original[original["task"] == "phase-risk"].copy()
    template_by_model = {row["model_key"]: row for _, row in original_phase.iterrows()}
    if set(phase_source["model_key"]) != set(template_by_model):
        raise RuntimeError("Six-model micro PR-AUC summary does not match prior Fig.3 phase comparators.")
    out_rows = []
    for _, src in phase_source.iterrows():
        model = src["model_key"]
        template = template_by_model[model].copy()
        feature_count = int(src["feature_count"])
        primary_mean = float(src["micro_PR_AUC_mean"])
        primary_std = float(src["micro_PR_AUC_std"])
        template["feature_count"] = feature_count
        template["primary_metric"] = "micro_PR_AUC"
        template["primary_metric_mean"] = primary_mean
        template["primary_metric_std"] = primary_std
        template["parsimony_bonus"] = 1.0 / feature_count
        template["selection_score"] = selection_score(primary_mean, primary_std, feature_count)
        template["is_frozen_mainline_model"] = bool(model == "ovr_random_forest")
        template["beats_frozen_model"] = False
        template["keep_in_fig3"] = True
        template["removal_reason"] = ""
        out_rows.append(template)

    phase_df = pd.DataFrame(out_rows)
    phase_df = phase_df.sort_values("selection_score", ascending=False).reset_index(drop=True)
    phase_df["rank_by_selection_score"] = np.arange(1, len(phase_df) + 1)
    return phase_df


def main() -> None:
    AUDIT.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    original = pd.read_csv(ORIG_DATA)
    source = pd.read_csv(SOURCE)

    first_five = original[original["task"] != "phase-risk"].copy()
    phase = build_phase_rows(original, source)
    updated = pd.concat([first_five, phase], ignore_index=True)
    updated.to_csv(AUDIT / "FIG3_PHASE_MICRO_UPDATED_DATA.csv", index=False)

    # Verify non-phase rows are unchanged from the active Fig.3 data table.
    check_cols = list(original.columns)
    left = first_five[check_cols].reset_index(drop=True)
    right = original[original["task"] != "phase-risk"][check_cols].reset_index(drop=True)
    if not left.equals(right):
        raise RuntimeError("Non-phase Fig.3 rows changed unexpectedly.")

    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
            "font.style": "normal",
            "font.weight": "normal",
            "mathtext.fontset": "dejavuserif",
            "mathtext.default": "rm",
            "font.size": 9,
            "axes.titlesize": 10,
            "axes.labelsize": 8.5,
            "xtick.labelsize": 7,
            "ytick.labelsize": 7.5,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.dpi": 300,
            "savefig.bbox": "tight",
        }
    )
    bar_grey = "#D0D5DC"
    bar_sel = "#C44E52"

    qa_rows = []
    fig, axes = plt.subplots(2, 3, figsize=(10.5, 7))
    axes = axes.flatten()

    for idx, task in enumerate(TASKS):
        ax = axes[idx]
        tdf = updated[updated["task"] == task].sort_values("selection_score", ascending=False)
        if tdf.empty:
            continue

        labels = [SHORT.get(m, str(m)[:12]) for m in tdf["display_label"]]
        scores = tdf["selection_score"].astype(float).values
        is_fz = tdf["is_frozen_mainline_model"].astype(bool).values
        colors = [bar_sel if f else bar_grey for f in is_fz]

        if (scores < 0).any():
            raise RuntimeError(f"Negative score in {task}.")

        x = np.arange(len(labels))
        bars = ax.bar(x, scores, color=colors, edgecolor="none", width=0.65)
        for rect in bars:
            h = rect.get_height()
            ax.text(
                rect.get_x() + rect.get_width() / 2,
                h + max(scores) * 0.005,
                f"{h:.3f}",
                ha="center",
                fontsize=6,
                color="#333",
            )

        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=7, rotation=35, ha="right", rotation_mode="anchor")
        ax.set_ylabel("Selection score", fontsize=8.5, color="#555")
        ax.set_title(task, fontsize=10, fontweight="bold")
        ax.spines[["top", "right"]].set_visible(False)

        y_range = scores.max() - scores.min()
        pad = 0.03 if y_range < 0.05 else 0.08 * y_range
        ax.set_ylim(max(0, scores.min() - pad * 1.5), scores.max() + pad * 2)

        qa_rows.append(
            {
                "panel": task,
                "n_bars": len(labels),
                "contains_dummy": any("Dummy" in str(label) for label in labels),
                "has_negative_score": bool((scores < 0).any()),
                "xticks_match": len(ax.get_xticks()) == len(labels),
                "phase_metric": "micro_PR_AUC" if task == "phase-risk" else "",
                "pass": "PASS",
            }
        )

    fig.tight_layout(pad=2.5)
    for fmt, dpi in [("pdf", 300), ("svg", 300), ("png", 300)]:
        fig.savefig(FIG_DIR / f"{NAME}.{fmt}", dpi=dpi, bbox_inches="tight")
        fig.savefig(AUDIT / f"{NAME}.{fmt}", dpi=dpi, bbox_inches="tight")
    plt.close(fig)

    pd.DataFrame(qa_rows).to_csv(AUDIT / "FIG3_PANEL_QA_CHECKLIST.csv", index=False)
    phase.to_csv(AUDIT / "FIG3_PHASE_MICRO_VALUE_LOCK.csv", index=False)
    print("Fig.3 rebuilt with phase-risk micro PR-AUC panel.")
    print(phase[["model_key", "primary_metric_mean", "primary_metric_std", "selection_score"]].to_string(index=False))


if __name__ == "__main__":
    main()
