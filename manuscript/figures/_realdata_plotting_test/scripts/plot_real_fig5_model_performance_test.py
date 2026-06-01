"""Real-data smoke-test plot for Fig. 5 model performance.

This script reads existing verified project artifacts only. It writes visual QA
figures under manuscript/figures/_realdata_plotting_test/.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "manuscript" / "figures" / "_realdata_plotting_test"
STYLE_DIR = ROOT / "manuscript" / "skills" / "plotting_templates"
sys.path.insert(0, str(STYLE_DIR))

from matplotlib_style_hea_v7 import PALETTE, add_panel_label, annotate_metrics, despine, save_figure, set_hea_v7_style


PREDICTION_CANDIDATES = [
    ROOT / "outputs" / "final_benchmark" / "oof_predictions" / "performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv",
    ROOT / "outputs" / "final_dev_stabilization" / "oof_predictions" / "performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv",
]
SUMMARY_CANDIDATE = ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "03_performance_synthesis.csv"


def _metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, str]:
    residual = y_pred - y_true
    ss_res = float(np.sum(residual**2))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    rmse = math.sqrt(float(np.mean(residual**2)))
    mae = float(np.mean(np.abs(residual)))
    return {
        "R2": f"{r2:.3f}",
        "RMSE": f"{rmse:.1f}",
        "MAE": f"{mae:.1f}",
        "n": str(len(y_true)),
    }


def _plot_parity(pred_path: Path) -> list[Path]:
    df = pd.read_csv(pred_path)
    required = {"release_row_id", "y_true", "y_pred"}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing required columns in {pred_path}")
    agg = (
        df.groupby("release_row_id", as_index=False)
        .agg(y_true=("y_true", "first"), y_pred=("y_pred", "mean"))
        .dropna(subset=["y_true", "y_pred"])
    )
    y_true = agg["y_true"].to_numpy(float)
    y_pred = agg["y_pred"].to_numpy(float)
    residual = y_pred - y_true
    limits = [float(min(y_true.min(), y_pred.min())), float(max(y_true.max(), y_pred.max()))]
    pad = 0.04 * (limits[1] - limits[0])
    limits = [limits[0] - pad, limits[1] + pad]

    set_hea_v7_style()
    fig = plt.figure(figsize=(3.45, 3.75), constrained_layout=True)
    axes = fig.subplot_mosaic([["parity"], ["residual"]], height_ratios=[3.0, 1.15])
    ax = axes["parity"]
    ax_res = axes["residual"]
    ax.scatter(y_true, y_pred, s=13, alpha=0.42, color=PALETTE["blue"], edgecolors="none")
    ax.plot(limits, limits, linestyle="--", linewidth=1.0, color="#111827")
    ax.set_xlim(limits)
    ax.set_ylim(limits)
    ax.set_xlabel("Observed HV")
    ax.set_ylabel("OOF predicted HV")
    ax.set_title("HV regression parity smoke-test", pad=4)
    annotate_metrics(ax, _metrics(y_true, y_pred))
    add_panel_label(ax, "(a)")
    despine(ax)
    ax.grid(True, color=PALETTE["light_gray"], alpha=0.35, linewidth=0.6)

    ax_res.scatter(y_true, residual, s=13, alpha=0.42, color=PALETTE["teal"], edgecolors="none")
    ax_res.axhline(0, linestyle="--", linewidth=0.9, color="#111827")
    ax_res.set_xlim(limits)
    ax_res.set_xlabel("Observed HV")
    ax_res.set_ylabel("Residual")
    add_panel_label(ax_res, "(b)")
    despine(ax_res)
    ax_res.grid(True, color=PALETTE["light_gray"], alpha=0.35, linewidth=0.6)

    out_base = OUT_DIR / "fig5_real_model_performance_test"
    save_figure(fig, out_base)
    plt.close(fig)
    return [out_base.with_suffix(ext) for ext in [".svg", ".pdf", ".png"]]


def _plot_summary(summary_path: Path) -> list[Path]:
    df = pd.read_csv(summary_path)
    if not {"task", "sealed_metric", "v2_metric"}.issubset(df.columns):
        raise ValueError(f"Missing summary columns in {summary_path}")
    set_hea_v7_style()
    fig, ax = plt.subplots(figsize=(6.7, 3.0), constrained_layout=True)
    y = np.arange(len(df))
    ax.hlines(y, df["sealed_metric"], df["v2_metric"], color=PALETTE["light_gray"], linewidth=2.0)
    ax.scatter(df["sealed_metric"], y, color=PALETTE["gray"], s=28, label="sealed")
    ax.scatter(df["v2_metric"], y, color=PALETTE["blue"], s=32, label="optimized branch")
    ax.set_yticks(y)
    ax.set_yticklabels(df["task"].str.replace("performance_", "", regex=False).str.replace("_", " "))
    ax.set_xlabel("Primary metric from artifact")
    ax.set_title("Task-level performance synthesis smoke-test", pad=4)
    ax.legend(frameon=False, loc="lower left")
    despine(ax)
    ax.grid(True, axis="x", color=PALETTE["light_gray"], alpha=0.35, linewidth=0.6)
    out_base = OUT_DIR / "fig5_real_model_performance_test"
    save_figure(fig, out_base)
    plt.close(fig)
    return [out_base.with_suffix(ext) for ext in [".svg", ".pdf", ".png"]]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for path in PREDICTION_CANDIDATES:
        if path.exists():
            _plot_parity(path)
            (OUT_DIR / "fig5_data_used.txt").write_text(str(path), encoding="utf-8")
            return
    if SUMMARY_CANDIDATE.exists():
        _plot_summary(SUMMARY_CANDIDATE)
        (OUT_DIR / "fig5_data_used.txt").write_text(str(SUMMARY_CANDIDATE), encoding="utf-8")
        return
    (OUT_DIR / "fig5_missing_data.txt").write_text("No y_true/y_pred or performance synthesis artifact found.", encoding="utf-8")


if __name__ == "__main__":
    main()
