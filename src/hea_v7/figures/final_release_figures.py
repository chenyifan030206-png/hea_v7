from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from hea_v7.contracts import REPORTS, ROOT


FIG_DIR = ROOT / "figures" / "final_release_figures"
PANEL_DIR = FIG_DIR / "panels"
REPORT_FIG = REPORTS / "figures"
RELEASE_DIR = ROOT / "data" / "releases"

BLUE = "#2F6DB3"
TEAL = "#1B8A89"
RED = "#C53A32"
TEXT = "#2E3440"
GRID = "#D9DEE7"

PROPERTY_SPECS = [
    {
        "panel_id": "hv_distribution",
        "panel_stem": "panel_hv_distribution_final",
        "task": "performance_hv_regression",
        "threshold_task": "performance_hv_high_cls",
        "title": "HV distribution",
        "xlabel": "HV",
    },
    {
        "panel_id": "ys_distribution",
        "panel_stem": "panel_ys_distribution_final",
        "task": "performance_ys_high_cls",
        "threshold_task": "performance_ys_high_cls",
        "title": "YS distribution",
        "xlabel": "YS (MPa)",
    },
    {
        "panel_id": "uts_distribution",
        "panel_stem": "panel_uts_distribution_final",
        "task": "performance_uts_high_cls",
        "threshold_task": "performance_uts_high_cls",
        "title": "UTS distribution",
        "xlabel": "UTS (MPa)",
    },
    {
        "panel_id": "elongation_distribution",
        "panel_stem": "panel_elongation_distribution_final",
        "task": "performance_elong_good_cls",
        "threshold_task": "performance_elong_good_cls",
        "title": "Elongation distribution",
        "xlabel": "Elongation (%)",
    },
]


class SourceValues:
    def __init__(self) -> None:
        self.rows: list[dict[str, Any]] = []

    def add(
        self,
        figure_id: str,
        panel_id: str,
        variable: str,
        value: Any,
        unit: str,
        source_file: Path,
        extraction_method: str,
        rounding_for_plot: str = "",
        notes: str = "",
    ) -> None:
        self.rows.append(
            {
                "figure_id": figure_id,
                "panel_id": panel_id,
                "variable": variable,
                "value": value,
                "unit": unit,
                "source_file": rel(source_file),
                "extraction_method": extraction_method,
                "rounding_for_plot": rounding_for_plot,
                "notes": notes,
            }
        )

    def frame(self) -> pd.DataFrame:
        return pd.DataFrame(self.rows)


def build_final_release_figures() -> dict[str, Any]:
    ensure_dirs()
    setup_style()
    source_values = SourceValues()
    files: list[Path] = []

    files.extend(build_page2(source_values))
    files.extend(build_page3(source_values))
    files.extend(build_single_distribution_panels(source_values))
    files.extend(build_quality_panels(source_values))

    values = source_values.frame()
    values.to_csv(REPORT_FIG / "final_release_figures_source_values.csv", index=False)
    manifest = write_manifest(files)
    write_caption_draft()
    write_revision_notes()
    return {"files": files, "source_values": values, "manifest": manifest}


def ensure_dirs() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    PANEL_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_FIG.mkdir(parents=True, exist_ok=True)


def setup_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 8,
            "axes.titlesize": 9,
            "axes.labelsize": 8,
            "xtick.labelsize": 7,
            "ytick.labelsize": 7,
            "legend.fontsize": 7,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#4C566A",
            "axes.linewidth": 0.7,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def build_page2(source_values: SourceValues) -> list[Path]:
    fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2), constrained_layout=True)
    for label, ax, spec in zip("abcd", axes.ravel(), PROPERTY_SPECS):
        plot_distribution(ax, source_values, "final_page2_performance_distributions", spec)
        ax.text(-0.12, 1.06, label, transform=ax.transAxes, fontweight="bold", fontsize=9, va="bottom", color=TEXT)
    return save_figure(fig, FIG_DIR / "final_page2_performance_distributions")


def build_page3(source_values: SourceValues) -> list[Path]:
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0), constrained_layout=True)
    plot_threshold_balance(axes[0], source_values, "final_page3_release_quality_audit")
    plot_near_duplicate_audit(axes[1], source_values, "final_page3_release_quality_audit")
    for label, ax in zip("ab", axes):
        ax.text(-0.12, 1.06, label, transform=ax.transAxes, fontweight="bold", fontsize=9, va="bottom", color=TEXT)
    return save_figure(fig, FIG_DIR / "final_page3_release_quality_audit")


def build_single_distribution_panels(source_values: SourceValues) -> list[Path]:
    files: list[Path] = []
    for spec in PROPERTY_SPECS:
        fig, ax = plt.subplots(figsize=(4.2, 3.0), constrained_layout=True)
        plot_distribution(ax, source_values, spec["panel_stem"], spec)
        files.extend(save_figure(fig, PANEL_DIR / spec["panel_stem"]))
    return files


def build_quality_panels(source_values: SourceValues) -> list[Path]:
    files: list[Path] = []
    fig, ax = plt.subplots(figsize=(4.4, 3.0), constrained_layout=True)
    plot_threshold_balance(ax, source_values, "panel_threshold_balance_final")
    files.extend(save_figure(fig, PANEL_DIR / "panel_threshold_balance_final"))
    fig, ax = plt.subplots(figsize=(4.8, 3.0), constrained_layout=True)
    plot_near_duplicate_audit(ax, source_values, "panel_near_duplicate_audit_final")
    files.extend(save_figure(fig, PANEL_DIR / "panel_near_duplicate_audit_final"))
    return files


def plot_distribution(ax: plt.Axes, source_values: SourceValues, figure_id: str, spec: dict[str, Any]) -> None:
    release_path = RELEASE_DIR / f"{spec['task']}.csv"
    values = read_release_values(release_path)
    thresholds = threshold_map()
    threshold = thresholds.get(spec["threshold_task"])
    bins = histogram_bins(values)
    counts, edges, _ = ax.hist(values, bins=bins, color=BLUE, alpha=0.88, edgecolor="white", linewidth=0.35)
    if threshold is not None:
        ax.axvline(threshold, color=RED, linestyle="--", linewidth=1.0)
        source_values.add(
            figure_id,
            spec["panel_id"],
            f"threshold:{spec['threshold_task']}",
            f"{threshold:.12g}",
            spec["xlabel"],
            REPORTS / "classification_threshold_qa.csv",
            "read predeclared threshold",
            rounding_for_plot=format_threshold(threshold),
        )
    ax.text(0.98, 0.88, f"n = {len(values)}", transform=ax.transAxes, ha="right", va="top", fontsize=8, color=TEXT)
    ax.set_title(spec["title"], fontweight="bold", loc="left")
    ax.set_xlabel(spec["xlabel"])
    ax.set_ylabel("Count")
    clean_axis(ax)

    source_values.add(figure_id, spec["panel_id"], f"n:{spec['task']}", len(values), "rows", release_path, "read final frozen release target_value")
    for i, count in enumerate(counts):
        source_values.add(
            figure_id,
            spec["panel_id"],
            f"hist_bin_count:{spec['task']}:{i}",
            int(count),
            "rows",
            release_path,
            f"histogram bin {i}: {edges[i]:.12g} to {edges[i + 1]:.12g}",
        )


def plot_threshold_balance(ax: plt.Axes, source_values: SourceValues, figure_id: str) -> None:
    path = REPORTS / "classification_threshold_qa.csv"
    qa = pd.read_csv(path)
    labels = [short_task(task) for task in qa["task"]]
    x = np.arange(len(qa))
    ax.bar(x, qa["positive_ratio"], color=BLUE, width=0.58)
    ax.set_ylim(0, 0.65)
    ax.set_ylabel("Positive class share")
    ax.set_xticks(x, labels, rotation=18, ha="right")
    ax.set_title("Predeclared threshold balance", fontweight="bold", loc="left")
    for i, row in qa.iterrows():
        threshold_text = format_threshold(float(row["threshold_used"]))
        share = float(row["positive_ratio"])
        ax.text(i, share + 0.025, f"{share:.2f}\nthr={threshold_text}", ha="center", va="bottom", fontsize=7, color=TEXT)
        source_values.add(figure_id, "threshold_balance", f"positive_share:{row['task']}", f"{share:.12g}", "fraction", path, "read formal classification threshold QA", rounding_for_plot=f"{share:.2f}")
        source_values.add(figure_id, "threshold_balance", f"threshold:{row['task']}", f"{float(row['threshold_used']):.12g}", row["target_name"], path, "read formal classification threshold QA", rounding_for_plot=threshold_text)
    clean_axis(ax)


def plot_near_duplicate_audit(ax: plt.Axes, source_values: SourceValues, figure_id: str) -> None:
    path = REPORTS / "performance_release_qa.csv"
    qa = pd.read_csv(path)
    labels = [short_task(task) for task in qa["task"]]
    fp1 = pd.to_numeric(qa["duplicate_composition_fingerprint_1e-3_groups"], errors="coerce").fillna(0).astype(int)
    fp2 = pd.to_numeric(qa["duplicate_composition_fingerprint_1e-2_groups"], errors="coerce").fillna(0).astype(int)
    x = np.arange(len(labels))
    width = 0.34
    ax.bar(x - width / 2, fp1, width, color=BLUE, label="fp1e-3 groups")
    ax.bar(x + width / 2, fp2, width, color=TEAL, label="fp1e-2 groups")
    ax.set_xticks(x, labels, rotation=25, ha="right")
    ax.set_ylabel("Near-duplicate groups")
    ax.set_title("Near-duplicate audit", fontweight="bold", loc="left")
    ax.legend(frameon=False, loc="upper left")
    ymax = max(int(max(fp1.max(), fp2.max())) * 1.22, 1)
    ax.set_ylim(0, ymax)
    for i, (v1, v2) in enumerate(zip(fp1, fp2)):
        ax.text(i - width / 2, v1 + ymax * 0.015, str(v1), ha="center", va="bottom", fontsize=7, color=TEXT)
        ax.text(i + width / 2, v2 + ymax * 0.015, str(v2), ha="center", va="bottom", fontsize=7, color=TEXT)
    for _, row in qa.iterrows():
        task = row["task"]
        for col in [
            "exact_duplicate_rows",
            "duplicate_composition_fingerprint_1e-3_groups",
            "duplicate_composition_fingerprint_1e-2_groups",
        ]:
            source_values.add(figure_id, "near_duplicate_audit", f"{col}:{task}", int(row[col]), "count", path, "read formal release QA")
    clean_axis(ax)


def read_release_values(path: Path) -> pd.Series:
    frame = pd.read_csv(path, usecols=["target_value"])
    return pd.to_numeric(frame["target_value"], errors="coerce").dropna()


def threshold_map() -> dict[str, float]:
    path = REPORTS / "classification_threshold_qa.csv"
    frame = pd.read_csv(path)
    return {str(row["task"]): float(row["threshold_used"]) for _, row in frame.iterrows()}


def histogram_bins(values: pd.Series) -> int:
    return min(26, max(10, int(np.sqrt(len(values)))))


def format_threshold(value: float) -> str:
    return f"{value:g}"


def short_task(task: str) -> str:
    return {
        "performance_hv_regression": "HV regression",
        "performance_hv_high_cls": "HV-high",
        "performance_ys_high_cls": "YS-high",
        "performance_uts_high_cls": "UTS-high",
        "performance_elong_good_cls": "EL-good",
    }.get(task, task)


def clean_axis(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=0.45, alpha=0.55)
    ax.tick_params(width=0.6, length=3)


def save_figure(fig: plt.Figure, stem_path: Path) -> list[Path]:
    paths = [stem_path.with_suffix(".svg"), stem_path.with_suffix(".pdf"), stem_path.with_suffix(".png")]
    fig.savefig(paths[0], format="svg", bbox_inches="tight")
    fig.savefig(paths[1], format="pdf", bbox_inches="tight")
    fig.savefig(paths[2], format="png", dpi=600, bbox_inches="tight")
    plt.close(fig)
    return paths


def write_manifest(files: list[Path]) -> pd.DataFrame:
    timestamp = pd.Timestamp.now().isoformat()
    rows = []
    for path in files:
        rows.append(
            {
                "figure_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_files": "reports/figures/final_release_figures_source_values.csv",
                "generated_by": "scripts/57_build_final_release_figures.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "final_release_figures_manifest.csv", index=False)
    return manifest


def write_caption_draft() -> None:
    text = """# Final release figure caption drafts

## Page 2. Performance-label distributions.
Original-scale distributions of final frozen formal performance labels for HV, YS, UTS, and elongation. Dashed red lines mark the corresponding predeclared high/good thresholds, and each panel reports the release size used for the formal workflow.

## Page 3. Release-quality audit.
Formal release-quality summary for the final performance tasks. The threshold-balance panel reports the positive class share under predeclared thresholds with no post-hoc threshold tuning. The near-duplicate panel reports composition-fingerprint groups at fp1e-3 and fp1e-2 resolution; exact duplicates were removed and near-duplicates were reported transparently.
"""
    (REPORT_FIG / "final_release_figures_caption_draft.md").write_text(text, encoding="utf-8")


def write_revision_notes() -> None:
    text = """# Final release figure revision notes

- Generated the formal final version using only final frozen release files and formal release QA tables.
- Rebuilt page 3 as a two-panel formal quality audit: threshold balance and near-duplicate audit.
- Removed exploratory and auxiliary material from the final formal figure storyline.
- No model training, candidate scoring, release rebuild, or data mutation was performed.
"""
    (REPORT_FIG / "final_release_figures_revision_notes.md").write_text(text, encoding="utf-8")


def rel(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except Exception:
        return path.as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()
