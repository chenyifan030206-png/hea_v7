from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

from hea_v7.contracts import REPORTS, ROOT


FIG_DIR = ROOT / "figures" / "r3_r4_benchmark" / "formal"
SUPP_DIR = ROOT / "figures" / "r3_r4_benchmark" / "supplementary"
REPORT_FIG = REPORTS / "figures"
REPORT_TABLES = REPORTS / "tables"

BLUE = "#2F6DB3"
TEAL = "#1B8A89"
GREEN = "#2E8B57"
ORANGE = "#D97904"
RED = "#C53A32"
GRAY = "#98A2AD"
TEXT = "#2E3440"
GRID = "#D9DEE7"

TASK_ORDER = [
    "performance_hv_regression",
    "performance_hv_high_cls",
    "performance_ys_high_cls",
    "performance_uts_high_cls",
    "performance_elong_good_cls",
    "phase_risk_internal",
]

TASK_LABELS = {
    "performance_hv_regression": "HV regression",
    "performance_hv_high_cls": "HV-high",
    "performance_ys_high_cls": "YS-high",
    "performance_uts_high_cls": "UTS-high",
    "performance_elong_good_cls": "EL-good",
    "phase_risk_internal": "phase-risk",
}

DEPLOYMENT_ROLES = {
    "performance_hv_regression": "primary performance signal",
    "performance_hv_high_cls": "primary high-hardness gate",
    "performance_ys_high_cls": "secondary strength gate",
    "performance_uts_high_cls": "auxiliary strength signal",
    "performance_elong_good_cls": "ductility-safety gate only",
    "phase_risk_internal": "phase-risk penalty",
}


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
                "notes": notes,
            }
        )

    def frame(self) -> pd.DataFrame:
        return pd.DataFrame(self.rows)


def build_benchmark_formal_figures() -> dict[str, Any]:
    ensure_dirs()
    setup_style()
    source = SourceValues()

    track_a = load_track_a()
    drops = load_track_b_drops()
    role_map = build_role_map(track_a, drops)

    files: list[Path] = []
    files.extend(plot_track_a(track_a, source))
    files.extend(plot_role_map(role_map, source))
    files.extend(plot_track_b_degradation(drops, source))

    tables = write_tables(track_a, drops, role_map)
    values = source.frame()
    values.to_csv(REPORT_FIG / "benchmark_formal_source_values.csv", index=False)
    manifest = write_manifest(files)
    write_caption()
    write_methods_text()
    write_revision_notes()
    return {"files": files, "tables": tables, "source_values": values, "manifest": manifest, "role_map": role_map}


def ensure_dirs() -> None:
    for path in [FIG_DIR, SUPP_DIR, REPORT_FIG, REPORT_TABLES]:
        path.mkdir(parents=True, exist_ok=True)


def setup_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 7.5,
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


def load_track_a() -> pd.DataFrame:
    path = REPORTS / "final_benchmark_task_summary.csv"
    frame = pd.read_csv(path)
    frame["task_order"] = frame["task"].map({task: i for i, task in enumerate(TASK_ORDER)})
    return frame.sort_values("task_order")


def load_track_b_drops() -> pd.DataFrame:
    path = REPORTS / "track_b_vs_track_a_comparison.csv"
    frame = pd.read_csv(path)
    frame["task_order"] = frame["task"].map({task: i for i, task in enumerate(TASK_ORDER)})
    return frame.sort_values(["task_order", "track"])


def worst_robustness(group: pd.DataFrame) -> str:
    severity = {"stable": 0, "moderate_drop": 1, "severe_drop": 2}
    inverse = {v: k for k, v in severity.items()}
    return inverse[int(group["robustness_level"].map(severity).max())]


def pretty_robustness(value: str) -> str:
    return {"stable": "stable", "moderate_drop": "moderate drop", "severe_drop": "severe drop"}.get(value, value)


def build_role_map(track_a: pd.DataFrame, drops: pd.DataFrame) -> pd.DataFrame:
    worst = drops.groupby("task").apply(worst_robustness).to_dict()
    rows = []
    for _, row in track_a.iterrows():
        task = row["task"]
        rows.append(
            {
                "task": task,
                "task_label": TASK_LABELS[task],
                "track_a_primary_metric": f"{row['primary_metric_name']} = {row['primary_metric_mean']:.3f}",
                "track_a_metric_name": row["primary_metric_name"],
                "track_a_metric_mean": row["primary_metric_mean"],
                "track_a_metric_std": row["primary_metric_std"],
                "track_b_robustness_category": pretty_robustness(worst.get(task, "stable")),
                "track_b_robustness_raw": worst.get(task, "stable"),
                "final_deployment_role": DEPLOYMENT_ROLES[task],
            }
        )
    return pd.DataFrame(rows)


def plot_track_a(track_a: pd.DataFrame, source: SourceValues) -> list[Path]:
    fig, ax = plt.subplots(figsize=(5.4, 3.2), constrained_layout=True)
    labels = [TASK_LABELS[t] for t in track_a["task"]]
    values = track_a["primary_metric_mean"].astype(float).to_numpy()
    errors = track_a["primary_metric_std"].astype(float).to_numpy()
    y = np.arange(len(labels))
    colors = [TEAL if task == "phase_risk_internal" else BLUE for task in track_a["task"]]
    ax.barh(y, values, xerr=errors, color=colors, ecolor=TEXT, capsize=2, height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("Primary metric")
    ax.set_title("Track A locked benchmark performance", fontweight="bold", loc="left")
    for i, row in enumerate(track_a.itertuples()):
        ax.text(min(float(row.primary_metric_mean) + float(row.primary_metric_std) + 0.025, 1.02), i, f"{row.primary_metric_name} {row.primary_metric_mean:.3f}", va="center", fontsize=7, color=TEXT)
        source.add("fig3a_track_a_locked_benchmark_performance", "track_a", f"metric_mean:{row.task}", f"{row.primary_metric_mean:.12g}", row.primary_metric_name, REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A task summary")
        source.add("fig3a_track_a_locked_benchmark_performance", "track_a", f"metric_std:{row.task}", f"{row.primary_metric_std:.12g}", row.primary_metric_name, REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A task summary")
    clean_axis(ax)
    return save_figure(fig, FIG_DIR / "fig3a_track_a_locked_benchmark_performance")


def plot_role_map(role_map: pd.DataFrame, source: SourceValues) -> list[Path]:
    fig, ax = plt.subplots(figsize=(7.2, 3.2), constrained_layout=True)
    ax.axis("off")
    columns = ["task_label", "track_a_primary_metric", "track_b_robustness_category", "final_deployment_role"]
    col_labels = ["Task", "Track A primary metric", "Track B robustness", "Final deployment role"]
    table = ax.table(cellText=role_map[columns].values, colLabels=col_labels, loc="center", cellLoc="left", colLoc="left")
    table.auto_set_font_size(False)
    table.set_fontsize(7.2)
    table.scale(1.0, 1.45)
    robustness_colors = {"stable": "#E8F3EC", "moderate drop": "#FFF3D6", "severe drop": "#F9E4E1"}
    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor("#D9DEE7")
        cell.set_linewidth(0.45)
        if r == 0:
            cell.set_facecolor("#F7F9FB")
            cell.set_text_props(fontweight="bold", color=TEXT)
        elif c == 2:
            cell.set_facecolor(robustness_colors.get(cell.get_text().get_text(), "white"))
        elif c == 3:
            cell.set_facecolor("#EEF3FA")
    ax.set_title("Benchmark-informed task role map", fontweight="bold", loc="left")
    for _, row in role_map.iterrows():
        source.add("fig3b_benchmark_informed_task_role_map", "role_map", f"track_a_metric:{row['task']}", f"{row['track_a_metric_mean']:.12g}", row["track_a_metric_name"], REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A metric")
        source.add("fig3b_benchmark_informed_task_role_map", "role_map", f"robustness:{row['task']}", row["track_b_robustness_raw"], "category", REPORTS / "track_b_vs_track_a_comparison.csv", "derive worst Track B robustness category")
    return save_figure(fig, FIG_DIR / "fig3b_benchmark_informed_task_role_map")


def plot_track_b_degradation(drops: pd.DataFrame, source: SourceValues) -> list[Path]:
    fig, ax = plt.subplots(figsize=(6.4, 3.4), constrained_layout=True)
    pivot = drops.pivot(index="task", columns="track", values="absolute_drop").reindex(TASK_ORDER)
    labels = [TASK_LABELS[t] for t in pivot.index]
    x = np.arange(len(labels))
    width = 0.24
    colors = [BLUE, TEAL, ORANGE]
    for i, track in enumerate(pivot.columns):
        values = pivot[track].fillna(0).to_numpy()
        ax.bar(x + (i - (len(pivot.columns) - 1) / 2) * width, values, width, label=short_track(track), color=colors[i % len(colors)])
        for task, value in zip(pivot.index, values):
            source.add("supp_track_b_robustness_degradation", "track_b_drop", f"absolute_drop:{track}:{task}", f"{value:.12g}", "primary metric drop", REPORTS / "track_b_vs_track_a_comparison.csv", "read sealed Track B comparison")
    ax.set_xticks(x, labels, rotation=25, ha="right")
    ax.set_ylabel("Absolute drop")
    ax.set_title("Track B robustness stress-test degradation", fontweight="bold", loc="left")
    ax.legend(frameon=False, ncols=3, loc="upper left")
    clean_axis(ax)
    return save_figure(fig, SUPP_DIR / "supp_track_b_robustness_degradation")


def short_track(track: str) -> str:
    return {
        "B1_DOI_REFERENCE_HELDOUT": "B1 DOI/source",
        "B2_ALLOY_FAMILY_HELDOUT": "B2 family",
        "B3_PHASE_SOURCE_HELDOUT": "B3 phase source",
    }.get(track, track)


def write_tables(track_a: pd.DataFrame, drops: pd.DataFrame, role_map: pd.DataFrame) -> list[Path]:
    outputs: list[Path] = []
    full = drops.merge(
        track_a[["task", "model", "panel", "primary_metric_std", "n_repeats", "n_folds"]],
        on="task",
        how="left",
    )
    path = REPORT_TABLES / "benchmark_track_a_vs_track_b_full.csv"
    full.to_csv(path, index=False)
    outputs.append(path)
    path = REPORT_TABLES / "benchmark_task_role_map.csv"
    role_map.to_csv(path, index=False)
    outputs.append(path)
    protocol = pd.DataFrame(
        [
            {"item": "development/final split separation", "status": "sealed in R3 audit", "evidence_file": "reports/audit/r3_freeze_decision.md"},
            {"item": "final benchmark uses frozen parameters", "status": "sealed in R3 audit", "evidence_file": "reports/audit/r3_locked_final_audit.csv"},
            {"item": "Track B uses frozen parameters", "status": "sealed in R3 audit", "evidence_file": "reports/audit/r3_track_b_stress_test_audit.csv"},
            {"item": "preprocessing inside CV pipelines", "status": "sealed in R3 audit", "evidence_file": "reports/audit/r3_pipeline_leakage_audit.csv"},
        ]
    )
    path = REPORT_TABLES / "benchmark_protocol_audit_table.csv"
    protocol.to_csv(path, index=False)
    outputs.append(path)
    claims = pd.DataFrame(
        [
            {"claim_type": "Track A", "allowed_wording": "literature-domain interpolation benchmark", "forbidden_wording": "extrapolation proof"},
            {"claim_type": "Track B", "allowed_wording": "robustness stress test for role assignment", "forbidden_wording": "coating validation"},
            {"claim_type": "ML deployment", "allowed_wording": "risk-gated prioritization", "forbidden_wording": "model-certified optimization"},
        ]
    )
    path = REPORT_TABLES / "benchmark_claim_boundary_table.csv"
    claims.to_csv(path, index=False)
    outputs.append(path)
    return outputs


def write_caption() -> None:
    text = """# Formal benchmark figure caption draft

Figure 3. Locked benchmark performance and benchmark-informed deployment roles. (a) Track A locked benchmark results for the formal tasks, shown as primary metric mean with repeat-level uncertainty. Track A is interpreted as a literature-domain interpolation benchmark. (b) Benchmark-informed task-role map combining Track A performance with the worst Track B robustness category. Track B is retained as a robustness stress test; observed drops motivate risk-gated screening and conservative task roles rather than extrapolation claims. ML outputs support prioritization, not model-certified optimization or coating validation.
"""
    (REPORT_FIG / "benchmark_formal_caption_draft.md").write_text(text, encoding="utf-8")


def write_methods_text() -> None:
    text = """# Formal benchmark methods text

The final benchmark separates locked Track A interpolation performance from Track B robustness stress tests. Track A metrics are reported as the primary formal benchmark because they evaluate the frozen model configurations within the literature-domain release. Track B results are retained to define claim boundaries and deployment roles: tasks with moderate or severe degradation are assigned risk-gated or secondary roles rather than extrapolation claims. Task roles therefore reflect both Track A performance and Track B robustness.
"""
    (REPORT_FIG / "benchmark_formal_methods_text.md").write_text(text, encoding="utf-8")


def write_revision_notes() -> None:
    text = """# Benchmark formal figure revision notes

- Main benchmark figures now emphasize Track A locked interpolation performance and benchmark-informed deployment roles.
- Detailed Track B degradation is retained in supplementary figure/table outputs.
- No benchmark outputs were rerun or modified.
- No model tuning, retraining, candidate scoring, or experiment-plan changes were performed.
"""
    (REPORT_FIG / "benchmark_formal_revision_notes.md").write_text(text, encoding="utf-8")


def write_manifest(files: list[Path]) -> pd.DataFrame:
    timestamp = pd.Timestamp.now().isoformat()
    rows = []
    for path in files:
        rows.append(
            {
                "figure_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_files": "reports/figures/benchmark_formal_source_values.csv",
                "generated_by": "scripts/61_build_benchmark_formal_figures.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "benchmark_formal_manifest.csv", index=False)
    return manifest


def clean_axis(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=0.45, alpha=0.55)
    ax.tick_params(width=0.6, length=3)


def save_figure(fig: plt.Figure, stem: Path) -> list[Path]:
    paths = [stem.with_suffix(".svg"), stem.with_suffix(".pdf"), stem.with_suffix(".png")]
    fig.savefig(paths[0], format="svg", bbox_inches="tight")
    fig.savefig(paths[1], format="pdf", bbox_inches="tight")
    fig.savefig(paths[2], format="png", dpi=600, bbox_inches="tight")
    plt.close(fig)
    return paths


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
