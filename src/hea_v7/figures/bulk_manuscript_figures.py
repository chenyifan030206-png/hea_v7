from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

from hea_v7.contracts import REPORTS, ROOT


FIG_DIR = ROOT / "figures" / "bulk_manuscript" / "formal"
FIG_DIR_V2 = ROOT / "figures" / "bulk_manuscript" / "formal_v2"
FIG_DIR_V3 = ROOT / "figures" / "bulk_manuscript" / "final_v3"
REPORT_FIG = REPORTS / "figures"
REPORT_TABLES = REPORTS / "tables"

BLUE = "#2F6DB3"
TEAL = "#1B8A89"
PURPLE = "#6B4C9A"
ORANGE = "#D97904"
GREEN = "#2E8B57"
RED = "#C53A32"
GRAY = "#98A2AD"
TEXT = "#2E3440"
GRID = "#D9DEE7"
LIGHT = "#F7F9FB"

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

TASK_TARGETS = {
    "performance_hv_regression": "bulk HV",
    "performance_hv_high_cls": "high-hardness class",
    "performance_ys_high_cls": "high-yield-strength class",
    "performance_uts_high_cls": "high-UTS class",
    "performance_elong_good_cls": "acceptable elongation class",
    "phase_risk_internal": "internal phase-risk labels",
}

DEPLOYMENT_ROLES = {
    "performance_hv_regression": "primary performance signal",
    "performance_hv_high_cls": "primary high-hardness gate",
    "performance_ys_high_cls": "secondary strength gate",
    "performance_uts_high_cls": "auxiliary strength signal",
    "performance_elong_good_cls": "ductility-safety gate only",
    "phase_risk_internal": "phase-risk penalty",
}

CLAIM_BOUNDARIES = {
    "performance_hv_regression": "bulk-literature prioritization; not coating validation",
    "performance_hv_high_cls": "screening gate; not standalone final selection",
    "performance_ys_high_cls": "supporting strength gate; not sole ranking criterion",
    "performance_uts_high_cls": "auxiliary trend signal; not strong extrapolation claim",
    "performance_elong_good_cls": "safety gate; not ductility proof",
    "phase_risk_internal": "risk penalty; not phase fraction or L12 validation",
}

ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]
ELEMENT_COLORS = {
    "Fe": "#4C566A",
    "Co": "#2F6DB3",
    "Ni": "#1B8A89",
    "Cr": "#6B4C9A",
    "Al": "#D97904",
    "Ti": "#C99A00",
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


def build_bulk_manuscript_figures() -> dict[str, Any]:
    ensure_dirs()
    setup_style()
    source = SourceValues()

    track_a = load_track_a()
    track_b = load_track_b()
    role_policy = build_role_policy(track_a, track_b)
    shap_groups = load_shap_groups()
    physics = load_physics_consistency()
    shortlist = load_shortlist()
    virtual_shortlist = load_virtual_shortlist()

    files: list[Path] = []
    skipped: list[dict[str, str]] = []
    files.extend(plot_track_a(track_a, source))
    files.extend(plot_role_map(role_policy, source))
    files.extend(plot_benchmark_combined(track_a, role_policy, source))
    files.extend(plot_shap_group_summary(shap_groups, source))
    files.extend(plot_physics_consistency(physics, source))
    files.extend(plot_candidate_funnel(source))
    benefit_files = plot_benefit_risk_map(virtual_shortlist, shortlist, source)
    if benefit_files:
        files.extend(benefit_files)
    else:
        skipped.append(
            {
                "figure_id": "fig4b_benefit_risk_screening_map",
                "reason": "exact final shortlist benefit/risk score rows were unavailable",
                "replacement_table": "reports/tables/bulk_table_benefit_risk_screening_map_data.csv",
            }
        )
    files.extend(plot_final_shortlist_composition(shortlist, source))
    combined = plot_screening_combined(virtual_shortlist, shortlist, source)
    if combined:
        files.extend(combined)
    else:
        skipped.append(
            {
                "figure_id": "fig4_risk_gated_screening_combined",
                "reason": "combined panel was skipped because one component was unavailable or readability was poor",
                "replacement_table": "reports/tables/bulk_table_final_candidate_shortlist.csv",
            }
        )

    tables = write_tables(track_a, track_b, role_policy, shortlist, virtual_shortlist, physics)
    source_values = source.frame()
    source_values.to_csv(REPORT_FIG / "bulk_manuscript_source_values.csv", index=False)
    manifest = write_manifest(files)
    skipped_frame = pd.DataFrame(skipped)
    if skipped_frame.empty:
        skipped_frame = pd.DataFrame(columns=["figure_id", "reason", "replacement_table"])
    skipped_frame.to_csv(REPORT_FIG / "bulk_manuscript_skipped_figures.csv", index=False)
    write_caption()
    write_cn_narrative()
    write_methods_text()
    write_assembly_recommendation(bool(benefit_files), bool(combined))
    write_revision_notes()
    return {
        "files": files,
        "tables": tables,
        "source_values": source_values,
        "manifest": manifest,
        "skipped": skipped_frame,
        "role_policy": role_policy,
    }


def build_bulk_manuscript_figures_v2() -> dict[str, Any]:
    ensure_dirs()
    setup_style()
    source = SourceValues()

    track_a = load_track_a()
    track_b = load_track_b()
    role_policy = build_role_policy(track_a, track_b)
    shap_groups = load_shap_groups()
    physics = load_physics_consistency()
    shortlist = load_shortlist()
    virtual_shortlist = load_virtual_shortlist()
    virtual_background = load_virtual_background()

    files: list[Path] = []
    files.extend(plot_track_a_v2(track_a, source))
    files.extend(plot_shap_group_summary_v2(shap_groups, source))
    files.extend(plot_screening_workflow_v2(source))
    files.extend(plot_shortlist_benefit_risk_v2(virtual_background, virtual_shortlist, shortlist, source))
    files.extend(plot_final_shortlist_composition_v2(shortlist, source))

    tables = write_tables_v2(track_a, track_b, role_policy, shortlist, virtual_shortlist, physics)
    source_values = source.frame()
    source_values.to_csv(REPORT_FIG / "bulk_manuscript_source_values_v2.csv", index=False)
    manifest = write_manifest_v2(files)
    write_caption_v2()
    write_cn_narrative_v2()
    write_assembly_recommendation_v2()
    write_revision_notes_v2()
    return {
        "files": files,
        "tables": tables,
        "source_values": source_values,
        "manifest": manifest,
        "role_policy": role_policy,
    }


def build_bulk_manuscript_figures_v3() -> dict[str, Any]:
    ensure_dirs()
    setup_style()
    source = SourceValues()

    track_a = load_track_a()
    track_b = load_track_b()
    role_policy = build_role_policy(track_a, track_b)
    shap_groups = load_shap_groups()
    shortlist = load_shortlist()
    virtual_shortlist = load_virtual_shortlist()
    virtual_background = load_virtual_background()
    hv_oof = load_hv_oof_predictions()

    files: list[Path] = []
    files.extend(plot_model_reliability_interpretation_v3(hv_oof, track_a, shap_groups, source))
    files.extend(plot_candidate_prioritization_v3(virtual_background, virtual_shortlist, shortlist, source))

    tables = write_tables_v3(track_a, track_b, role_policy, shortlist)
    source_values = source.frame()
    source_values.to_csv(REPORT_FIG / "bulk_manuscript_source_values_v3.csv", index=False)
    manifest = write_manifest_v3(files)
    write_caption_v3()
    write_cn_narrative_v3()
    write_assembly_recommendation_v3()
    write_revision_notes_v3()
    return {
        "files": files,
        "tables": tables,
        "source_values": source_values,
        "manifest": manifest,
        "role_policy": role_policy,
    }


def ensure_dirs() -> None:
    for path in [FIG_DIR, FIG_DIR_V2, FIG_DIR_V3, REPORT_FIG, REPORT_TABLES]:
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


def load_track_b() -> pd.DataFrame:
    path = REPORTS / "track_b_vs_track_a_comparison.csv"
    frame = pd.read_csv(path)
    frame["task_order"] = frame["task"].map({task: i for i, task in enumerate(TASK_ORDER)})
    return frame.sort_values(["task_order", "track"])


def load_shap_groups() -> pd.DataFrame:
    return pd.read_csv(REPORTS / "shap_group_importance.csv")


def load_physics_consistency() -> pd.DataFrame:
    return pd.read_csv(REPORTS / "physics_consistency_audit.csv")


def load_shortlist() -> pd.DataFrame:
    return pd.read_csv(REPORTS / "final_experimental_shortlist_v3.csv")


def load_virtual_shortlist() -> pd.DataFrame:
    path = REPORTS / "virtual_alloy_shortlist.csv"
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame()


def load_virtual_background() -> pd.DataFrame:
    path = REPORTS / "virtual_alloy_ranking_full.csv"
    if path.exists():
        return pd.read_csv(path)
    path = REPORTS / "candidate_triage_ranking_full.csv"
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame()


def load_hv_oof_predictions() -> pd.DataFrame:
    path = ROOT / "outputs" / "final_benchmark" / "oof_predictions" / "performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv"
    frame = pd.read_csv(path)
    grouped = (
        frame.groupby("release_row_id", as_index=False)
        .agg(y_true=("y_true", "first"), y_pred=("y_pred", "mean"))
        .sort_values("release_row_id")
    )
    grouped["source_file"] = rel(path)
    return grouped


def worst_robustness(group: pd.DataFrame) -> str:
    severity = {"stable": 0, "moderate_drop": 1, "severe_drop": 2}
    inverse = {v: k for k, v in severity.items()}
    mapped = group["robustness_level"].map(severity).dropna()
    if mapped.empty:
        return "stable"
    return inverse[int(mapped.max())]


def pretty_robustness(value: str) -> str:
    return {"stable": "stable", "moderate_drop": "moderate drop", "severe_drop": "severe drop"}.get(value, value)


def build_role_policy(track_a: pd.DataFrame, track_b: pd.DataFrame) -> pd.DataFrame:
    worst = track_b.groupby("task").apply(worst_robustness).to_dict()
    ranges = (
        track_b.groupby("task")["track_b_primary_metric_mean"]
        .agg(["min", "max"])
        .rename(columns={"min": "track_b_min", "max": "track_b_max"})
    )
    rows = []
    for _, row in track_a.iterrows():
        task = row["task"]
        bmin = ranges.loc[task, "track_b_min"] if task in ranges.index else np.nan
        bmax = ranges.loc[task, "track_b_max"] if task in ranges.index else np.nan
        rows.append(
            {
                "task": task,
                "task_label": TASK_LABELS[task],
                "target": TASK_TARGETS[task],
                "primary_metric": row["primary_metric_name"],
                "track_a_mean": row["primary_metric_mean"],
                "track_a_std": row["primary_metric_std"],
                "track_b_range_or_robustness_category": (
                    f"{pretty_robustness(worst.get(task, 'stable'))}; Track B range {bmin:.3f}-{bmax:.3f}"
                    if pd.notna(bmin)
                    else pretty_robustness(worst.get(task, "stable"))
                ),
                "track_b_robustness_category": pretty_robustness(worst.get(task, "stable")),
                "assigned_role": DEPLOYMENT_ROLES[task],
                "claim_boundary": CLAIM_BOUNDARIES[task],
            }
        )
    return pd.DataFrame(rows)


def plot_track_a(track_a: pd.DataFrame, source: SourceValues) -> list[Path]:
    fig, ax = plt.subplots(figsize=(5.6, 3.25), constrained_layout=True)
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
    ax.set_title("Track A interpolation benchmark", fontweight="bold", loc="left")
    for i, row in enumerate(track_a.itertuples()):
        label = f"{row.primary_metric_name} {row.primary_metric_mean:.3f}"
        ax.text(min(float(row.primary_metric_mean) + float(row.primary_metric_std) + 0.025, 1.02), i, label, va="center", fontsize=7, color=TEXT)
        source.add("fig2a_track_a_locked_benchmark_performance", "track_a", f"metric_mean:{row.task}", f"{row.primary_metric_mean:.12g}", row.primary_metric_name, REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A task summary")
        source.add("fig2a_track_a_locked_benchmark_performance", "track_a", f"metric_std:{row.task}", f"{row.primary_metric_std:.12g}", row.primary_metric_name, REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A task summary")
    clean_axis(ax)
    return save_figure(fig, FIG_DIR / "fig2a_track_a_locked_benchmark_performance")


def plot_track_a_v2(track_a: pd.DataFrame, source: SourceValues) -> list[Path]:
    fig, ax = plt.subplots(figsize=(5.6, 3.25), constrained_layout=True)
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
    ax.set_title("Track A interpolation benchmark", fontweight="bold", loc="left")
    for i, row in enumerate(track_a.itertuples()):
        metric = display_metric_name(row.primary_metric_name, row.task)
        ax.text(
            min(float(row.primary_metric_mean) + float(row.primary_metric_std) + 0.025, 1.02),
            i,
            f"{metric} {row.primary_metric_mean:.3f}",
            va="center",
            fontsize=7,
            color=TEXT,
        )
        source.add("fig2a_track_a_locked_benchmark_performance", "track_a_v2", f"metric_mean:{row.task}", f"{row.primary_metric_mean:.12g}", metric, REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A task summary")
        source.add("fig2a_track_a_locked_benchmark_performance", "track_a_v2", f"metric_std:{row.task}", f"{row.primary_metric_std:.12g}", metric, REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A task summary")
    clean_axis(ax)
    return save_figure(fig, FIG_DIR_V2 / "fig2a_track_a_locked_benchmark_performance")


def plot_role_map(role_policy: pd.DataFrame, source: SourceValues) -> list[Path]:
    fig, ax = plt.subplots(figsize=(7.4, 3.3), constrained_layout=True)
    ax.axis("off")
    table_data = role_policy[["task_label", "primary_metric", "track_b_robustness_category", "assigned_role"]].copy()
    table_data["primary_metric"] = [
        f"{name} {mean:.3f}" for name, mean in zip(role_policy["primary_metric"], role_policy["track_a_mean"])
    ]
    col_labels = ["Task", "Track A metric", "Track B category", "Assigned role"]
    table = ax.table(cellText=table_data.values, colLabels=col_labels, loc="center", cellLoc="left", colLoc="left")
    table.auto_set_font_size(False)
    table.set_fontsize(7.0)
    table.scale(1.0, 1.45)
    colors = {"stable": "#E8F3EC", "moderate drop": "#FFF3D6", "severe drop": "#F9E4E1"}
    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor(GRID)
        cell.set_linewidth(0.45)
        if r == 0:
            cell.set_facecolor(LIGHT)
            cell.set_text_props(fontweight="bold", color=TEXT)
        elif c == 2:
            cell.set_facecolor(colors.get(cell.get_text().get_text(), "white"))
        elif c == 3:
            cell.set_facecolor("#EEF3FA")
    ax.set_title("Benchmark-informed task role map", fontweight="bold", loc="left")
    for row in role_policy.itertuples():
        source.add("fig2b_benchmark_informed_task_role_map", "role_map", f"track_a_metric:{row.task}", f"{row.track_a_mean:.12g}", row.primary_metric, REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A metric")
        source.add("fig2b_benchmark_informed_task_role_map", "role_map", f"robustness:{row.task}", row.track_b_robustness_category, "category", REPORTS / "track_b_vs_track_a_comparison.csv", "derive worst Track B robustness category")
    return save_figure(fig, FIG_DIR / "fig2b_benchmark_informed_task_role_map")


def plot_benchmark_combined(track_a: pd.DataFrame, role_policy: pd.DataFrame, source: SourceValues) -> list[Path]:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 3.4), constrained_layout=True, gridspec_kw={"width_ratios": [0.9, 1.35]})
    ax = axes[0]
    labels = [TASK_LABELS[t] for t in track_a["task"]]
    values = track_a["primary_metric_mean"].astype(float).to_numpy()
    errors = track_a["primary_metric_std"].astype(float).to_numpy()
    y = np.arange(len(labels))
    ax.barh(y, values, xerr=errors, color=[TEAL if t == "phase_risk_internal" else BLUE for t in track_a["task"]], ecolor=TEXT, capsize=2, height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("Primary metric")
    ax.set_title("a  Track A", fontweight="bold", loc="left")
    clean_axis(ax)
    ax2 = axes[1]
    ax2.axis("off")
    data = role_policy[["task_label", "track_b_robustness_category", "assigned_role"]].values
    table = ax2.table(cellText=data, colLabels=["Task", "Robustness", "Role"], loc="center", cellLoc="left", colLoc="left")
    table.auto_set_font_size(False)
    table.set_fontsize(6.8)
    table.scale(1.0, 1.45)
    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor(GRID)
        cell.set_linewidth(0.45)
        if r == 0:
            cell.set_facecolor(LIGHT)
            cell.set_text_props(fontweight="bold", color=TEXT)
    ax2.set_title("b  Task role policy", fontweight="bold", loc="left")
    source.add("fig2_benchmark_to_role_combined", "combined", "track_a_tasks", len(track_a), "tasks", REPORTS / "final_benchmark_task_summary.csv", "combine sealed Track A metrics")
    source.add("fig2_benchmark_to_role_combined", "combined", "role_policy_tasks", len(role_policy), "tasks", REPORTS / "track_b_vs_track_a_comparison.csv", "combine derived Track B role categories")
    return save_figure(fig, FIG_DIR / "fig2_benchmark_to_role_combined")


def plot_shap_group_summary(shap: pd.DataFrame, source: SourceValues) -> list[Path]:
    pivot = shap.pivot_table(index="task", columns="feature_group", values="normalized_group_importance", aggfunc="sum").reindex(TASK_ORDER)
    groups = [c for c in ["X_comp", "X_phys_basic", "X_thermo_active", "X_feconicralti_mechanism", "X_processing_context"] if c in pivot.columns]
    labels = [TASK_LABELS[t] for t in pivot.index]
    fig, ax = plt.subplots(figsize=(6.6, 3.35), constrained_layout=True)
    bottom = np.zeros(len(pivot))
    palette = {
        "X_comp": BLUE,
        "X_phys_basic": TEAL,
        "X_thermo_active": PURPLE,
        "X_feconicralti_mechanism": ORANGE,
        "X_processing_context": "#C99A00",
    }
    for group in groups:
        values = pivot[group].fillna(0).to_numpy()
        ax.barh(np.arange(len(pivot)), values, left=bottom, color=palette.get(group, GRAY), label=short_group(group), height=0.58)
        for task, value in zip(pivot.index, values):
            source.add("fig3a_shap_group_importance_summary", "shap_group", f"{group}:{task}", f"{value:.12g}", "normalized importance", REPORTS / "shap_group_importance.csv", "read normalized group SHAP importance")
        bottom += values
    ax.set_yticks(np.arange(len(labels)), labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.0)
    ax.set_xlabel("Normalized group importance")
    ax.set_title("Group-level model interpretation", fontweight="bold", loc="left")
    ax.legend(frameon=False, bbox_to_anchor=(1.02, 1.0), loc="upper left")
    clean_axis(ax)
    return save_figure(fig, FIG_DIR / "fig3a_shap_group_importance_summary")


def plot_shap_group_summary_v2(shap: pd.DataFrame, source: SourceValues) -> list[Path]:
    pivot = shap.pivot_table(index="task", columns="feature_group", values="normalized_group_importance", aggfunc="sum").reindex(TASK_ORDER)
    groups = [c for c in ["X_comp", "X_phys_basic", "X_thermo_active", "X_feconicralti_mechanism", "X_processing_context"] if c in pivot.columns]
    labels = [TASK_LABELS[t] for t in pivot.index]
    fig, ax = plt.subplots(figsize=(6.6, 3.35), constrained_layout=True)
    bottom = np.zeros(len(pivot))
    palette = {
        "X_comp": BLUE,
        "X_phys_basic": TEAL,
        "X_thermo_active": PURPLE,
        "X_feconicralti_mechanism": ORANGE,
        "X_processing_context": "#C99A00",
    }
    for group in groups:
        values = pivot[group].fillna(0).to_numpy()
        ax.barh(np.arange(len(pivot)), values, left=bottom, color=palette.get(group, GRAY), label=short_group_v2(group), height=0.58)
        for task, value in zip(pivot.index, values):
            source.add("fig3a_shap_group_importance_summary", "shap_group_v2", f"{group}:{task}", f"{value:.12g}", "normalized importance", REPORTS / "shap_group_importance.csv", "read normalized group SHAP importance")
        bottom += values
    ax.set_yticks(np.arange(len(labels)), labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.0)
    ax.set_xlabel("Normalized group importance")
    ax.set_title("Group-level model interpretation", fontweight="bold", loc="left")
    ax.legend(frameon=False, bbox_to_anchor=(1.02, 1.0), loc="upper left")
    clean_axis(ax)
    return save_figure(fig, FIG_DIR_V2 / "fig3a_shap_group_importance_summary")


def plot_physics_consistency(physics: pd.DataFrame, source: SourceValues) -> list[Path]:
    frame = physics.copy()
    frame["task_order"] = frame["task"].map({task: i for i, task in enumerate(TASK_ORDER)})
    frame = frame.sort_values("task_order")
    level_map = {"consistent": 2, "mixed": 1, "contradiction": 0}
    colors = {"consistent": GREEN, "mixed": ORANGE, "contradiction": RED}
    fig, ax = plt.subplots(figsize=(5.6, 2.9), constrained_layout=True)
    y = np.arange(len(frame))
    vals = frame["consistency_level"].map(level_map).fillna(1).to_numpy()
    ax.barh(y, vals, color=[colors.get(v, GRAY) for v in frame["consistency_level"]], height=0.58)
    ax.set_yticks(y, [TASK_LABELS.get(t, t) for t in frame["task"]])
    ax.set_xticks([0, 1, 2], ["contradiction", "mixed", "consistent"])
    ax.set_xlim(0, 2.2)
    ax.invert_yaxis()
    ax.set_title("Physics-consistency summary", fontweight="bold", loc="left")
    for i, row in enumerate(frame.itertuples()):
        ax.text(vals[i] + 0.05, i, str(row.consistency_level), va="center", fontsize=7, color=TEXT)
        source.add("fig3b_physics_consistency_summary", "physics_consistency", f"level:{row.task}", row.consistency_level, "category", REPORTS / "physics_consistency_audit.csv", "read sealed physics consistency audit")
    clean_axis(ax)
    return save_figure(fig, FIG_DIR / "fig3b_physics_consistency_summary")


def plot_candidate_funnel(source: SourceValues) -> list[Path]:
    counts = [
        ("S7 grid", 75885),
        ("dilution rows", 379425),
        ("strict gate pass", 0),
        ("virtual shortlist", len(load_virtual_shortlist())),
        ("final shortlist", len(load_shortlist())),
    ]
    source_files = {
        "S7 grid": REPORTS / "candidate_gate_failure_summary.md",
        "dilution rows": REPORTS / "candidate_dilution_grid.csv",
        "strict gate pass": REPORTS / "candidate_gate_failure_breakdown.csv",
        "virtual shortlist": REPORTS / "virtual_alloy_shortlist.csv",
        "final shortlist": REPORTS / "final_experimental_shortlist_v3.csv",
    }
    fig, ax = plt.subplots(figsize=(5.4, 3.0), constrained_layout=True)
    labels = [x[0] for x in counts]
    values = [x[1] for x in counts]
    y = np.arange(len(labels))
    ax.barh(y, values, color=[BLUE, TEAL, RED, ORANGE, GREEN], height=0.58)
    ax.set_yticks(y, labels)
    ax.set_xscale("symlog", linthresh=1)
    ax.set_xlabel("Candidate records")
    ax.set_title("Risk-gated candidate screening funnel", fontweight="bold", loc="left")
    for i, (label, value) in enumerate(counts):
        ax.text(value + (1 if value < 10 else value * 0.05), i, str(value), va="center", fontsize=7, color=TEXT)
        source.add("fig4a_candidate_generation_funnel", "candidate_funnel", label, value, "records", source_files[label], "read or derive from sealed candidate screening reports")
    clean_axis(ax)
    return save_figure(fig, FIG_DIR / "fig4a_candidate_generation_funnel")


def plot_screening_workflow_v2(source: SourceValues) -> list[Path]:
    steps = [
        ("Virtual powder grid", "75,885", "generation"),
        ("Dilution-expanded scenarios", "379,425", "expansion"),
        ("Strict gate", "0 automatic pass", "gate"),
        ("Conservative triage", "warning-labeled shortlist", "triage"),
        ("Experimental priorities", "5", "priority"),
    ]
    fig, ax = plt.subplots(figsize=(9.0, 2.25), constrained_layout=True)
    ax.axis("off")
    x_positions = np.linspace(0.05, 0.86, len(steps))
    width = 0.16
    height = 0.42
    colors = {
        "generation": "#EAF1FA",
        "expansion": "#E8F5F5",
        "gate": "#F9E4E1",
        "triage": "#FFF3D6",
        "priority": "#E8F3EC",
    }
    edge_colors = {
        "generation": BLUE,
        "expansion": TEAL,
        "gate": RED,
        "triage": ORANGE,
        "priority": GREEN,
    }
    for i, (title, count, kind) in enumerate(steps):
        x = x_positions[i]
        rect = Rectangle((x, 0.34), width, height, facecolor=colors[kind], edgecolor=edge_colors[kind], linewidth=0.9)
        ax.add_patch(rect)
        ax.text(x + width / 2, 0.62, title, ha="center", va="center", fontsize=7.5, fontweight="bold", color=TEXT)
        ax.text(x + width / 2, 0.48, count, ha="center", va="center", fontsize=8.0, color=TEXT)
        if i < len(steps) - 1:
            arrow = FancyArrowPatch((x + width + 0.01, 0.55), (x_positions[i + 1] - 0.01, 0.55), arrowstyle="-|>", mutation_scale=9, linewidth=0.7, color=GRAY)
            ax.add_patch(arrow)
        source.add("fig4a_risk_gated_screening_workflow", "workflow", title, count.replace(",", ""), "records/status", workflow_source_for(title), "read or derive from sealed candidate screening reports")
    ax.text(0.455, 0.22, "Dilution expansion is a scenario expansion step, not a filtering step.", ha="center", va="center", fontsize=7.2, color=TEXT)
    ax.set_xlim(0, 1.03)
    ax.set_ylim(0.1, 0.9)
    ax.set_title("Risk-gated candidate screening workflow", fontweight="bold", loc="left")
    return save_figure(fig, FIG_DIR_V2 / "fig4a_risk_gated_screening_workflow")


def plot_benefit_risk_map(virtual: pd.DataFrame, shortlist: pd.DataFrame, source: SourceValues) -> list[Path]:
    needed = {"virtual_candidate_id", "robust_score", "phase_risk_worst", "uncertainty_worst", "role", "triage_level"}
    if virtual.empty or not needed.issubset(set(virtual.columns)):
        write_benefit_risk_table(pd.DataFrame())
        return []
    ids = set(shortlist["candidate_id"])
    frame = virtual[virtual["virtual_candidate_id"].isin(ids)].copy()
    if len(frame) < len(ids):
        write_benefit_risk_table(frame)
        return []
    frame["risk_axis"] = frame[["phase_risk_worst", "uncertainty_worst"]].max(axis=1)
    write_benefit_risk_table(frame)
    color_map = {"triage_yellow": ORANGE, "triage_red": RED, "triage_green": GREEN}
    fig, ax = plt.subplots(figsize=(4.8, 3.5), constrained_layout=True)
    ax.scatter(frame["robust_score"], frame["risk_axis"], s=55, c=[color_map.get(x, GRAY) for x in frame["triage_level"]], edgecolor=TEXT, linewidth=0.5)
    for row in frame.itertuples():
        role = str(row.role).split("_")[0]
        ax.text(row.robust_score + 0.004, row.risk_axis, role, fontsize=7, va="center", color=TEXT)
        source.add("fig4b_benefit_risk_screening_map", "benefit_risk", f"robust_score:{row.virtual_candidate_id}", f"{row.robust_score:.12g}", "score", REPORTS / "virtual_alloy_shortlist.csv", "read sealed virtual alloy shortlist")
        source.add("fig4b_benefit_risk_screening_map", "benefit_risk", f"risk_axis:{row.virtual_candidate_id}", f"{row.risk_axis:.12g}", "risk proxy", REPORTS / "virtual_alloy_shortlist.csv", "max of sealed phase risk and uncertainty columns")
    ax.set_xlabel("Benefit score")
    ax.set_ylabel("Risk proxy")
    ax.set_title("Benefit-risk screening map", fontweight="bold", loc="left")
    clean_axis(ax)
    return save_figure(fig, FIG_DIR / "fig4b_benefit_risk_screening_map")


def plot_shortlist_benefit_risk_v2(background: pd.DataFrame, shortlist_scores: pd.DataFrame, shortlist: pd.DataFrame, source: SourceValues) -> list[Path]:
    needed = {"virtual_candidate_id", "robust_score", "phase_risk_worst", "uncertainty_worst", "role", "triage_level"}
    if shortlist_scores.empty or not needed.issubset(set(shortlist_scores.columns)):
        return []
    ids = set(shortlist["candidate_id"])
    highlighted = shortlist_scores[shortlist_scores["virtual_candidate_id"].isin(ids)].copy()
    if len(highlighted) < len(ids):
        return []
    highlighted["risk_proxy"] = highlighted[["phase_risk_worst", "uncertainty_worst"]].max(axis=1)

    fig, ax = plt.subplots(figsize=(5.2, 3.55), constrained_layout=True)
    bg_needed = {"robust_score", "phase_risk_worst", "uncertainty_worst"}
    if not background.empty and bg_needed.issubset(set(background.columns)):
        bg = background.copy()
        bg["risk_proxy"] = bg[["phase_risk_worst", "uncertainty_worst"]].max(axis=1)
        if len(bg) > 5000:
            bg = bg.sample(5000, random_state=7)
        ax.scatter(bg["robust_score"], bg["risk_proxy"], s=8, color="#D9DEE7", alpha=0.35, linewidth=0, label="background candidates")
        source.add("fig4b_shortlist_benefit_risk_positioning", "benefit_risk_v2", "background_candidates_shown", len(bg), "points", REPORTS / "virtual_alloy_ranking_full.csv", "sample sealed virtual alloy ranking background for readability")
        title = "Shortlist benefit-risk positioning"
    else:
        title = "Final shortlist positioning"
    colors = {"C0_baseline": BLUE, "C1_mechanism_centered_balanced": GREEN, "C3_dilution_robust_fallback": TEAL, "C2_high_hardness_boundary": RED, "R1_optional_reserve": ORANGE}
    for row in highlighted.itertuples():
        ax.scatter(row.robust_score, row.risk_proxy, s=62, color=colors.get(row.role, PURPLE), edgecolor=TEXT, linewidth=0.6, zorder=3)
        ax.text(row.robust_score + 0.004, row.risk_proxy, role_label(row.role), fontsize=7.2, va="center", color=TEXT)
        source.add("fig4b_shortlist_benefit_risk_positioning", "benefit_risk_v2", f"benefit_score:{row.virtual_candidate_id}", f"{row.robust_score:.12g}", "sealed scoring output", REPORTS / "virtual_alloy_shortlist.csv", "read sealed virtual alloy shortlist")
        source.add("fig4b_shortlist_benefit_risk_positioning", "benefit_risk_v2", f"risk_proxy:{row.virtual_candidate_id}", f"{row.risk_proxy:.12g}", "sealed risk-gate proxy", REPORTS / "virtual_alloy_shortlist.csv", "max of phase-risk and uncertainty proxies")
    ax.set_xlabel("Benefit score")
    ax.set_ylabel("Risk proxy")
    ax.set_title(title, fontweight="bold", loc="left")
    if not background.empty and bg_needed.issubset(set(background.columns)):
        ax.legend(frameon=False, loc="upper left")
    clean_axis(ax)
    return save_figure(fig, FIG_DIR_V2 / "fig4b_shortlist_benefit_risk_positioning")


def write_benefit_risk_table(frame: pd.DataFrame) -> Path:
    path = REPORT_TABLES / "bulk_table_benefit_risk_screening_map_data.csv"
    if frame.empty:
        pd.DataFrame(
            columns=["candidate_id", "robust_score", "phase_risk_worst", "uncertainty_worst", "triage_level", "reason"]
        ).to_csv(path, index=False)
    else:
        cols = [c for c in ["virtual_candidate_id", "role", "robust_score", "phase_risk_worst", "uncertainty_worst", "triage_level", "warning_labels"] if c in frame.columns]
        frame[cols].rename(columns={"virtual_candidate_id": "candidate_id"}).to_csv(path, index=False)
    return path


def plot_final_shortlist_composition(shortlist: pd.DataFrame, source: SourceValues) -> list[Path]:
    labels = [role_label(r) for r in shortlist["role"]]
    fig, ax = plt.subplots(figsize=(6.2, 3.25), constrained_layout=True)
    bottom = np.zeros(len(shortlist))
    x = np.arange(len(shortlist))
    for element in ELEMENTS:
        values = shortlist[f"{element}_at"].astype(float).to_numpy()
        ax.bar(x, values, bottom=bottom, color=ELEMENT_COLORS[element], label=element, width=0.72)
        for role, value in zip(shortlist["role"], values):
            source.add("fig4c_final_shortlist_composition", "composition", f"{element}:{role}", f"{value:.12g}", "at.%", REPORTS / "final_experimental_shortlist_v3.csv", "read fixed experimental shortlist composition")
        bottom += values
    ax.set_xticks(x, labels, rotation=20, ha="right")
    ax.set_ylabel("Nominal composition (at.%)")
    ax.set_ylim(0, 105)
    ax.set_title("Final experimental-priority shortlist", fontweight="bold", loc="left")
    ax.legend(frameon=False, ncols=6, loc="upper center", bbox_to_anchor=(0.5, 1.16))
    clean_axis(ax)
    return save_figure(fig, FIG_DIR / "fig4c_final_shortlist_composition")


def plot_final_shortlist_composition_v2(shortlist: pd.DataFrame, source: SourceValues) -> list[Path]:
    labels = [role_label(r) for r in shortlist["role"]]
    fig, ax = plt.subplots(figsize=(6.2, 3.25), constrained_layout=True)
    bottom = np.zeros(len(shortlist))
    x = np.arange(len(shortlist))
    for element in ELEMENTS:
        values = shortlist[f"{element}_at"].astype(float).to_numpy()
        ax.bar(x, values, bottom=bottom, color=ELEMENT_COLORS[element], label=element, width=0.72)
        for role, value in zip(shortlist["role"], values):
            source.add("fig4c_final_shortlist_composition", "composition_v2", f"{element}:{role}", f"{value:.12g}", "at.%", REPORTS / "final_experimental_shortlist_v3.csv", "read fixed experimental shortlist composition")
        bottom += values
    ax.set_xticks(x, labels, rotation=20, ha="right")
    ax.set_ylabel("Nominal composition (at.%)")
    ax.set_ylim(0, 105)
    ax.set_title("Final experimental-priority shortlist", fontweight="bold", loc="left")
    ax.legend(frameon=False, ncols=6, loc="upper center", bbox_to_anchor=(0.5, 1.16))
    clean_axis(ax)
    return save_figure(fig, FIG_DIR_V2 / "fig4c_final_shortlist_composition")


def plot_model_reliability_interpretation_v3(
    hv_oof: pd.DataFrame,
    track_a: pd.DataFrame,
    shap: pd.DataFrame,
    source: SourceValues,
) -> list[Path]:
    fig = plt.figure(figsize=(11.2, 3.55), constrained_layout=True)
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.0, 1.35])
    ax0 = fig.add_subplot(gs[0, 0])
    ax1 = fig.add_subplot(gs[0, 1])
    ax2 = fig.add_subplot(gs[0, 2])

    plot_hv_parity_panel(ax0, hv_oof, track_a, source)
    plot_task_performance_panel(ax1, track_a, source)
    plot_group_contribution_panel(ax2, shap, source)

    return save_figure(fig, FIG_DIR_V3 / "fig1_bulk_model_reliability_interpretation")


def plot_hv_parity_panel(ax: plt.Axes, hv_oof: pd.DataFrame, track_a: pd.DataFrame, source: SourceValues) -> None:
    ax.scatter(hv_oof["y_true"], hv_oof["y_pred"], s=12, color=BLUE, alpha=0.42, edgecolor="none")
    min_v = float(min(hv_oof["y_true"].min(), hv_oof["y_pred"].min()))
    max_v = float(max(hv_oof["y_true"].max(), hv_oof["y_pred"].max()))
    pad = (max_v - min_v) * 0.05
    ax.plot([min_v - pad, max_v + pad], [min_v - pad, max_v + pad], color=TEXT, lw=0.8, ls="--")
    ax.set_xlim(min_v - pad, max_v + pad)
    ax.set_ylim(min_v - pad, max_v + pad)
    ax.set_xlabel("Observed HV")
    ax.set_ylabel("OOF predicted HV")
    ax.set_title("a  HV regression OOF parity", fontweight="bold", loc="left")
    hv_row = track_a.loc[track_a["task"] == "performance_hv_regression"].iloc[0]
    rmse = float(hv_row["secondary_metric_mean"])
    r2 = float(hv_row["primary_metric_mean"])
    n = len(hv_oof)
    ax.text(0.04, 0.96, f"R² = {r2:.3f}\nRMSE = {rmse:.1f}\nn = {n}", transform=ax.transAxes, va="top", ha="left", fontsize=7.2, color=TEXT)
    path = ROOT / "outputs" / "final_benchmark" / "oof_predictions" / "performance_hv_regression__A4_X_all_active__extra_trees_regressor.csv"
    source.add("fig1_bulk_model_reliability_interpretation", "panel_a_hv_parity", "n_oof_points", n, "rows", path, "aggregate sealed OOF predictions by release row")
    source.add("fig1_bulk_model_reliability_interpretation", "panel_a_hv_parity", "R2", f"{r2:.12g}", "R²", REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A metric")
    source.add("fig1_bulk_model_reliability_interpretation", "panel_a_hv_parity", "RMSE", f"{rmse:.12g}", "HV", REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A secondary metric")
    clean_axis(ax)


def plot_task_performance_panel(ax: plt.Axes, track_a: pd.DataFrame, source: SourceValues) -> None:
    labels = [TASK_LABELS[t] for t in track_a["task"]]
    values = track_a["primary_metric_mean"].astype(float).to_numpy()
    errors = track_a["primary_metric_std"].astype(float).to_numpy()
    y = np.arange(len(labels))
    colors = [TEAL if task == "phase_risk_internal" else BLUE for task in track_a["task"]]
    ax.errorbar(values, y, xerr=errors, fmt="o", ms=5, color=TEXT, ecolor=GRAY, elinewidth=0.8, capsize=2)
    ax.hlines(y, 0, values, color=colors, lw=2.2, alpha=0.72)
    ax.scatter(values, y, s=32, color=colors, edgecolor=TEXT, linewidth=0.45, zorder=3)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("Primary metric")
    ax.set_title("b  Locked Track A metrics", fontweight="bold", loc="left")
    for i, row in enumerate(track_a.itertuples()):
        metric = display_metric_name(row.primary_metric_name, row.task)
        ax.text(min(row.primary_metric_mean + row.primary_metric_std + 0.04, 1.02), i, metric, va="center", fontsize=6.8, color=TEXT)
        source.add("fig1_bulk_model_reliability_interpretation", "panel_b_task_performance", f"metric_mean:{row.task}", f"{row.primary_metric_mean:.12g}", metric, REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A metric")
        source.add("fig1_bulk_model_reliability_interpretation", "panel_b_task_performance", f"metric_std:{row.task}", f"{row.primary_metric_std:.12g}", metric, REPORTS / "final_benchmark_task_summary.csv", "read sealed Track A metric")
    clean_axis(ax)


def plot_group_contribution_panel(ax: plt.Axes, shap: pd.DataFrame, source: SourceValues) -> None:
    representative = ["performance_hv_regression", "performance_hv_high_cls", "performance_ys_high_cls", "phase_risk_internal"]
    frame = shap[shap["task"].isin(representative)].copy()
    pivot = frame.pivot_table(index="task", columns="feature_group", values="normalized_group_importance", aggfunc="sum").reindex(representative)
    groups = [c for c in ["X_comp", "X_phys_basic", "X_thermo_active", "X_feconicralti_mechanism", "X_processing_context"] if c in pivot.columns]
    y = np.arange(len(pivot))
    bottom = np.zeros(len(pivot))
    palette = {
        "X_comp": BLUE,
        "X_phys_basic": TEAL,
        "X_thermo_active": PURPLE,
        "X_feconicralti_mechanism": ORANGE,
        "X_processing_context": "#C99A00",
    }
    for group in groups:
        values = pivot[group].fillna(0).to_numpy()
        ax.barh(y, values, left=bottom, color=palette.get(group, GRAY), height=0.62, label=short_group_v2(group))
        for task, value in zip(pivot.index, values):
            source.add("fig1_bulk_model_reliability_interpretation", "panel_c_group_contribution", f"{group}:{task}", f"{value:.12g}", "normalized importance", REPORTS / "shap_group_importance.csv", "read sealed SHAP group importance")
        bottom += values
    ax.set_yticks(y, [TASK_LABELS[t] for t in pivot.index])
    ax.invert_yaxis()
    ax.set_xlim(0, 1.0)
    ax.set_xlabel("Normalized contribution")
    ax.set_title("c  Descriptor-group contribution", fontweight="bold", loc="left")
    ax.legend(frameon=False, bbox_to_anchor=(1.02, 1.0), loc="upper left")
    clean_axis(ax)


def plot_candidate_prioritization_v3(
    background: pd.DataFrame,
    shortlist_scores: pd.DataFrame,
    shortlist: pd.DataFrame,
    source: SourceValues,
) -> list[Path]:
    fig = plt.figure(figsize=(11.2, 3.55), constrained_layout=True)
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.2, 1.25])
    ax0 = fig.add_subplot(gs[0, 0])
    ax1 = fig.add_subplot(gs[0, 1])
    ax2 = fig.add_subplot(gs[0, 2])

    plot_compact_workflow_panel(ax0, source)
    plot_benefit_risk_landscape_panel(ax1, background, shortlist_scores, shortlist, source)
    plot_nominal_composition_panel(ax2, shortlist, source)

    return save_figure(fig, FIG_DIR_V3 / "fig2_risk_gated_candidate_prioritization")


def plot_compact_workflow_panel(ax: plt.Axes, source: SourceValues) -> None:
    ax.axis("off")
    steps = [
        ("Virtual grid", "75,885"),
        ("Dilution scenarios", "379,425"),
        ("Strict gate", "0 pass"),
        ("Triage", "warning-labeled"),
        ("Priorities", "5"),
    ]
    y = np.linspace(0.84, 0.18, len(steps))
    for i, ((label, value), ypos) in enumerate(zip(steps, y)):
        color = [BLUE, TEAL, GRAY, ORANGE, GREEN][i]
        rect = Rectangle((0.08, ypos - 0.055), 0.72, 0.09, facecolor="#F7F9FB", edgecolor=color, linewidth=0.9)
        ax.add_patch(rect)
        ax.text(0.12, ypos, label, va="center", ha="left", fontsize=7.1, fontweight="bold", color=TEXT)
        ax.text(0.76, ypos, value, va="center", ha="right", fontsize=7.1, color=TEXT)
        if i < len(steps) - 1:
            arrow = FancyArrowPatch((0.44, ypos - 0.07), (0.44, y[i + 1] + 0.065), arrowstyle="-|>", mutation_scale=8, linewidth=0.7, color=GRAY)
            ax.add_patch(arrow)
        source.add("fig2_risk_gated_candidate_prioritization", "panel_a_workflow", label, value.replace(",", "").replace(" pass", ""), "records/status", workflow_source_for_v3(label), "read or derive from sealed candidate screening reports")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_title("a  Screening workflow", fontweight="bold", loc="left")


def plot_benefit_risk_landscape_panel(
    ax: plt.Axes,
    background: pd.DataFrame,
    shortlist_scores: pd.DataFrame,
    shortlist: pd.DataFrame,
    source: SourceValues,
) -> None:
    risk_col = risk_proxy_column(background, shortlist_scores)
    if not background.empty and {"robust_score", risk_col}.issubset(background.columns):
        bg = background[["robust_score", risk_col]].dropna().copy()
        if len(bg) > 9000:
            bg = bg.sample(9000, random_state=17)
        ax.scatter(bg["robust_score"], bg[risk_col], s=6, color="#C9D0DA", alpha=0.28, linewidth=0)
        source.add("fig2_risk_gated_candidate_prioritization", "panel_b_benefit_risk", "background_candidates_shown", len(bg), "points", REPORTS / "virtual_alloy_ranking_full.csv", "sample sealed virtual-alloy ranking background")
    ids = set(shortlist["candidate_id"])
    final_scores = shortlist_scores[shortlist_scores["virtual_candidate_id"].isin(ids)].copy()
    role_colors = {
        "C0_baseline": BLUE,
        "C1_mechanism_centered_balanced": GREEN,
        "C3_dilution_robust_fallback": TEAL,
        "R1_optional_reserve": ORANGE,
        "C2_high_hardness_boundary": RED,
    }
    label_offsets = {
        "C0_baseline": (0.006, -0.006),
        "C1_mechanism_centered_balanced": (0.006, 0.006),
        "C3_dilution_robust_fallback": (0.006, 0.012),
        "R1_optional_reserve": (0.006, -0.012),
        "C2_high_hardness_boundary": (0.006, 0.008),
    }
    for row in final_scores.itertuples():
        risk = getattr(row, risk_col)
        ax.scatter(row.robust_score, risk, s=62, color=role_colors.get(row.role, PURPLE), edgecolor="black", linewidth=0.7, zorder=4)
        dx, dy = label_offsets.get(row.role, (0.004, 0.004))
        ax.annotate(role_label(row.role), xy=(row.robust_score, risk), xytext=(row.robust_score + dx, risk + dy), fontsize=7, color=TEXT, arrowprops={"arrowstyle": "-", "lw": 0.45, "color": GRAY})
        source.add("fig2_risk_gated_candidate_prioritization", "panel_b_benefit_risk", f"benefit_score:{row.virtual_candidate_id}", f"{row.robust_score:.12g}", "sealed scoring output", REPORTS / "virtual_alloy_shortlist.csv", "read sealed virtual-alloy shortlist")
        source.add("fig2_risk_gated_candidate_prioritization", "panel_b_benefit_risk", f"risk_proxy:{row.virtual_candidate_id}", f"{risk:.12g}", "sealed risk-gate proxy", REPORTS / "virtual_alloy_shortlist.csv", f"read {risk_col}")
    ax.annotate("higher benefit\nlower risk", xy=(0.93, 0.15), xytext=(0.73, 0.32), xycoords="axes fraction", textcoords="axes fraction", ha="center", fontsize=7, arrowprops={"arrowstyle": "->", "lw": 0.7, "color": TEXT})
    ax.set_xlabel("Benefit score")
    ax.set_ylabel("Risk proxy")
    ax.set_title("b  Benefit-risk landscape", fontweight="bold", loc="left")
    clean_axis(ax)


def plot_nominal_composition_panel(ax: plt.Axes, shortlist: pd.DataFrame, source: SourceValues) -> None:
    frame = ordered_shortlist(shortlist)
    labels = [role_label(r) for r in frame["role"]]
    bottom = np.zeros(len(frame))
    x = np.arange(len(frame))
    for element in ELEMENTS:
        values = frame[f"{element}_at"].astype(float).to_numpy()
        ax.bar(x, values, bottom=bottom, color=ELEMENT_COLORS[element], width=0.72, label=element)
        for role, value in zip(frame["role"], values):
            source.add("fig2_risk_gated_candidate_prioritization", "panel_c_composition", f"{element}:{role}", f"{value:.12g}", "at.%", REPORTS / "final_experimental_shortlist_v3.csv", "read fixed experimental shortlist composition")
        bottom += values
    ax.set_xticks(x, labels)
    ax.set_ylabel("Nominal powder composition (at.%)")
    ax.set_ylim(0, 105)
    ax.set_title("c  Final nominal composition", fontweight="bold", loc="left")
    ax.legend(frameon=False, ncols=3, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    clean_axis(ax)


def plot_screening_combined(virtual: pd.DataFrame, shortlist: pd.DataFrame, source: SourceValues) -> list[Path]:
    needed = {"virtual_candidate_id", "robust_score", "phase_risk_worst", "uncertainty_worst", "role", "triage_level"}
    ids = set(shortlist["candidate_id"])
    if virtual.empty or not needed.issubset(set(virtual.columns)) or len(virtual[virtual["virtual_candidate_id"].isin(ids)]) < len(ids):
        return []
    fig, axes = plt.subplots(1, 3, figsize=(12.0, 3.25), constrained_layout=True, gridspec_kw={"width_ratios": [1.0, 1.0, 1.25]})
    # Funnel
    counts = [("S7 grid", 75885), ("dilution", 379425), ("strict pass", 0), ("shortlist", len(shortlist))]
    axes[0].barh(np.arange(len(counts)), [x[1] for x in counts], color=[BLUE, TEAL, RED, GREEN], height=0.58)
    axes[0].set_yticks(np.arange(len(counts)), [x[0] for x in counts])
    axes[0].set_xscale("symlog", linthresh=1)
    axes[0].set_title("a  Funnel", fontweight="bold", loc="left")
    clean_axis(axes[0])
    # Benefit risk
    frame = virtual[virtual["virtual_candidate_id"].isin(ids)].copy()
    frame["risk_axis"] = frame[["phase_risk_worst", "uncertainty_worst"]].max(axis=1)
    axes[1].scatter(frame["robust_score"], frame["risk_axis"], s=45, c=[ORANGE if "yellow" in str(x) else RED for x in frame["triage_level"]], edgecolor=TEXT, linewidth=0.5)
    for row in frame.itertuples():
        axes[1].text(row.robust_score + 0.004, row.risk_axis, str(row.role).split("_")[0], fontsize=6.8, va="center")
    axes[1].set_xlabel("Benefit score")
    axes[1].set_ylabel("Risk proxy")
    axes[1].set_title("b  Benefit-risk", fontweight="bold", loc="left")
    clean_axis(axes[1])
    # Composition
    bottom = np.zeros(len(shortlist))
    x = np.arange(len(shortlist))
    for element in ELEMENTS:
        values = shortlist[f"{element}_at"].astype(float).to_numpy()
        axes[2].bar(x, values, bottom=bottom, color=ELEMENT_COLORS[element], label=element, width=0.72)
        bottom += values
    axes[2].set_xticks(x, [role_label(r) for r in shortlist["role"]], rotation=25, ha="right")
    axes[2].set_ylabel("at.%")
    axes[2].set_title("c  Shortlist composition", fontweight="bold", loc="left")
    axes[2].legend(frameon=False, ncols=3, fontsize=6.5)
    clean_axis(axes[2])
    source.add("fig4_risk_gated_screening_combined", "combined", "final_shortlist_candidates", len(shortlist), "candidates", REPORTS / "final_experimental_shortlist_v3.csv", "combine sealed candidate shortlist panels")
    return save_figure(fig, FIG_DIR / "fig4_risk_gated_screening_combined")


def write_tables(
    track_a: pd.DataFrame,
    track_b: pd.DataFrame,
    role_policy: pd.DataFrame,
    shortlist: pd.DataFrame,
    virtual: pd.DataFrame,
    physics: pd.DataFrame,
) -> list[Path]:
    outputs: list[Path] = []

    path = REPORT_TABLES / "bulk_table_task_role_policy.csv"
    role_policy[
        [
            "task",
            "target",
            "primary_metric",
            "track_a_mean",
            "track_a_std",
            "track_b_range_or_robustness_category",
            "assigned_role",
            "claim_boundary",
        ]
    ].to_csv(path, index=False)
    outputs.append(path)

    candidate_table = build_candidate_table(shortlist)
    path = REPORT_TABLES / "bulk_table_final_candidate_shortlist.csv"
    candidate_table.to_csv(path, index=False)
    outputs.append(path)

    claims = pd.DataFrame(
        [
            {"item": "bulk ML benchmark", "allowed wording": "bulk-literature interpolation benchmark", "forbidden wording": "alloy-family extrapolation proof", "reason": "Track B stress tests show degradation outside the interpolation setting."},
            {"item": "candidate shortlist", "allowed wording": "warning-labeled experimental-priority candidates", "forbidden wording": "model-certified optimum compositions", "reason": "Candidates are computational triage outputs with OOD and risk caveats."},
            {"item": "laser-cladding outcome", "allowed wording": "requires later laser-cladding validation", "forbidden wording": "coating validation", "reason": "No coating experiments are part of the sealed bulk workflow."},
            {"item": "L12 mechanism", "allowed wording": "readiness or hypothesis only", "forbidden wording": "L12 precipitation or strengthening proof", "reason": "Mechanism claims require advanced characterization."},
            {"item": "phase-risk output", "allowed wording": "phase-risk penalty", "forbidden wording": "phase fraction prediction", "reason": "Phase-risk probabilities are not phase fractions."},
        ]
    )
    path = REPORT_TABLES / "bulk_table_claim_boundary.csv"
    claims.to_csv(path, index=False)
    outputs.append(path)

    path = REPORT_TABLES / "bulk_supp_track_b_robustness_full.csv"
    track_b.to_csv(path, index=False)
    outputs.append(path)

    protocol = pd.DataFrame(
        [
            {"item": "final benchmark parameters", "status": "sealed", "evidence_file": "reports/audit/r3_freeze_decision.md"},
            {"item": "Track A interpretation", "status": "bulk-literature interpolation", "evidence_file": "reports/audit/r4_freeze_decision.md"},
            {"item": "Track B use", "status": "robustness stress test for claim boundaries", "evidence_file": "reports/track_b_vs_track_a_comparison.csv"},
            {"item": "task roles", "status": "policy table derived from sealed metrics", "evidence_file": "reports/task_deployment_role_policy.csv"},
        ]
    )
    path = REPORT_TABLES / "bulk_supp_benchmark_protocol_audit_summary.csv"
    protocol.to_csv(path, index=False)
    outputs.append(path)

    feature_qa = collect_feature_qa_summary()
    path = REPORT_TABLES / "bulk_supp_feature_qa_summary.csv"
    feature_qa.to_csv(path, index=False)
    outputs.append(path)

    scoring_index = build_candidate_scoring_index(virtual)
    path = REPORT_TABLES / "bulk_supp_candidate_scoring_index.csv"
    scoring_index.to_csv(path, index=False)
    outputs.append(path)

    dft_path = REPORTS / "dft_prior" / "dft_prior_candidate_risk_matrix.csv"
    if dft_path.exists():
        dft = pd.read_csv(dft_path)
        path = REPORT_TABLES / "bulk_supp_dft_prior_candidate_risk_support.csv"
        dft.to_csv(path, index=False)
        outputs.append(path)

    powder = build_powder_recipe_index()
    path = REPORT_TABLES / "bulk_supp_powder_recipe_index.csv"
    powder.to_csv(path, index=False)
    outputs.append(path)

    path = REPORT_TABLES / "bulk_supp_physics_consistency_summary.csv"
    physics.to_csv(path, index=False)
    outputs.append(path)
    return outputs


def write_tables_v2(
    track_a: pd.DataFrame,
    track_b: pd.DataFrame,
    role_policy: pd.DataFrame,
    shortlist: pd.DataFrame,
    virtual: pd.DataFrame,
    physics: pd.DataFrame,
) -> list[Path]:
    outputs: list[Path] = []
    main_role = role_policy.copy()
    main_role["Track A primary metric"] = [
        f"{display_metric_name(metric, task)} {mean:.3f} +/- {std:.3f}"
        for metric, task, mean, std in zip(main_role["primary_metric"], main_role["task"], main_role["track_a_mean"], main_role["track_a_std"])
    ]
    path = REPORT_TABLES / "bulk_table_task_role_policy_main.csv"
    main_role[
        [
            "task",
            "target",
            "Track A primary metric",
            "track_b_robustness_category",
            "assigned_role",
            "claim_boundary",
        ]
    ].rename(
        columns={
            "track_b_robustness_category": "Track B robustness category",
            "assigned_role": "assigned role",
            "claim_boundary": "claim boundary",
        }
    ).to_csv(path, index=False)
    outputs.append(path)

    path = REPORT_TABLES / "bulk_table_physics_consistency_summary.csv"
    physics.to_csv(path, index=False)
    outputs.append(path)

    outputs.extend(write_tables(track_a, track_b, role_policy, shortlist, virtual, physics))
    return outputs


def write_tables_v3(
    track_a: pd.DataFrame,
    track_b: pd.DataFrame,
    role_policy: pd.DataFrame,
    shortlist: pd.DataFrame,
) -> list[Path]:
    outputs: list[Path] = []
    main_role = role_policy.copy()
    main_role["Task"] = main_role["task"].map(TASK_LABELS)
    main_role["Track A metric"] = [
        f"{display_metric_name(metric, task)} = {mean:.3f} ± {std:.3f}"
        for metric, task, mean, std in zip(main_role["primary_metric"], main_role["task"], main_role["track_a_mean"], main_role["track_a_std"])
    ]
    role_table = main_role[
        ["Task", "Track A metric", "track_b_robustness_category", "assigned_role", "claim_boundary"]
    ].rename(
        columns={
            "track_b_robustness_category": "Track B category",
            "assigned_role": "Assigned role",
            "claim_boundary": "Claim boundary",
        }
    )
    path = REPORT_TABLES / "bulk_table_task_role_policy_main_v3.csv"
    role_table.to_csv(path, index=False)
    outputs.append(path)

    path = REPORT_TABLES / "bulk_table_final_experimental_priority_shortlist_v3.csv"
    build_candidate_table_v3(shortlist).to_csv(path, index=False)
    outputs.append(path)

    # Refresh retained supplementary tables without creating new main figures.
    path = REPORT_TABLES / "bulk_supp_track_b_robustness_full.csv"
    track_b.to_csv(path, index=False)
    outputs.append(path)
    physics = load_physics_consistency()
    path = REPORT_TABLES / "bulk_table_physics_consistency_summary.csv"
    physics.to_csv(path, index=False)
    outputs.append(path)
    path = REPORT_TABLES / "bulk_table_claim_boundary.csv"
    pd.DataFrame(
        [
            {"item": "candidate shortlist", "allowed wording": "warning-labeled experimental-priority candidates", "forbidden wording": "optimum alloy", "reason": "Computational screening only."},
            {"item": "laser-cladding outcome", "allowed wording": "requires future validation", "forbidden wording": "coating validation", "reason": "No coating experiments are part of this sealed package."},
            {"item": "L12-related signal", "allowed wording": "readiness or hypothesis", "forbidden wording": "L12 proof", "reason": "Requires advanced characterization."},
            {"item": "Track B", "allowed wording": "claim-boundary stress test", "forbidden wording": "alloy-family extrapolation proof", "reason": "Stress-test degradation limits claims."},
            {"item": "phase-risk output", "allowed wording": "risk proxy or penalty", "forbidden wording": "phase-fraction prediction", "reason": "Probabilities are not phase fractions."},
        ]
    ).to_csv(path, index=False)
    outputs.append(path)
    return outputs


def build_candidate_table_v3(shortlist: pd.DataFrame) -> pd.DataFrame:
    frame = ordered_shortlist(shortlist)
    role_names = {
        "C0_baseline": "baseline",
        "C1_mechanism_centered_balanced": "first-round candidate",
        "C3_dilution_robust_fallback": "first-round candidate",
        "R1_optional_reserve": "reserve",
        "C2_high_hardness_boundary": "high-risk boundary",
    }
    rationale = {
        "C0_baseline": "baseline comparator for Fe-Co-Ni-Cr-Al-Ti design space",
        "C1_mechanism_centered_balanced": "balanced mechanism-centered candidate",
        "C3_dilution_robust_fallback": "dilution-robust fallback candidate",
        "R1_optional_reserve": "reserve mechanism-centered candidate",
        "C2_high_hardness_boundary": "boundary probe for high-hardness/high-risk region",
    }
    caveat = {
        "C0_baseline": "baseline, not model optimum",
        "C1_mechanism_centered_balanced": "warning-labeled computational triage",
        "C3_dilution_robust_fallback": "warning-labeled computational triage",
        "R1_optional_reserve": "reserve only",
        "C2_high_hardness_boundary": "high-risk Ti/Cr boundary",
    }
    rows = []
    for row in frame.itertuples():
        composition = " ".join([f"{el}{getattr(row, el + '_at'):g}" for el in ELEMENTS])
        rows.append(
            {
                "Candidate": role_label(row.role),
                "Nominal composition": composition,
                "Role": role_names.get(row.role, row.role),
                "Selection rationale": rationale.get(row.role, str(row.rationale)),
                "Main caveat": caveat.get(row.role, str(row.warning_labels)),
                "Experimental use": "experimental-priority powder for later laser-cladding validation; no validation claim",
            }
        )
    return pd.DataFrame(rows)


def build_candidate_table(shortlist: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for row in shortlist.itertuples():
        role = str(row.role)
        composition = " ".join([f"{el}{getattr(row, el + '_at'):g}" for el in ELEMENTS])
        priority = "first round" if row.must_do_flag == "yes" else ("reserve" if row.reserve_flag == "yes" else "optional")
        main_benefit = {
            "C0_baseline": "baseline comparator",
            "C1_mechanism_centered_balanced": "balanced mechanism-centered candidate",
            "C3_dilution_robust_fallback": "dilution-robust fallback",
            "C2_high_hardness_boundary": "high-hardness boundary probe",
            "R1_optional_reserve": "reserve balanced candidate",
        }.get(role, str(row.rationale))
        rows.append(
            {
                "candidate ID": row.candidate_id,
                "composition": composition,
                "role": role,
                "first-round priority": priority,
                "main benefit": main_benefit,
                "main risk/caveat": str(row.warning_labels),
                "experimental use": "later laser-cladding validation priority; no validation claim",
            }
        )
    return pd.DataFrame(rows)


def collect_feature_qa_summary() -> pd.DataFrame:
    candidates = [
        REPORT_TABLES / "r2_feature_quality_audit_summary.csv",
        REPORTS / "figures" / "r2_formal_methods_text.md",
        REPORTS / "audit" / "r2_active_feature_safety_audit.csv",
    ]
    audit = REPORTS / "audit" / "r2_active_feature_safety_audit.csv"
    if audit.exists():
        frame = pd.read_csv(audit)
        return pd.DataFrame(
            [
                {
                    "source_file": rel(audit),
                    "summary_item": "active feature safety audit rows",
                    "value": len(frame),
                    "notes": "Full R2 audit retained as supplementary evidence; no all-zero QA chart generated.",
                }
            ]
        )
    return pd.DataFrame(
        [{"source_file": rel(path), "summary_item": "feature QA source", "value": "available" if path.exists() else "missing", "notes": ""} for path in candidates]
    )


def build_candidate_scoring_index(virtual: pd.DataFrame) -> pd.DataFrame:
    files = [
        REPORTS / "virtual_alloy_shortlist.csv",
        REPORTS / "virtual_alloy_score_components.csv",
        REPORTS / "candidate_triage_ranking_full.csv",
        REPORTS / "final_triage_recommended_candidates.csv",
    ]
    rows = []
    for path in files:
        if path.exists():
            try:
                n_rows = len(pd.read_csv(path))
            except Exception:
                n_rows = ""
            rows.append({"file_path": rel(path), "exists": "yes", "rows": n_rows, "use": "supplementary index to sealed candidate scoring evidence"})
        else:
            rows.append({"file_path": rel(path), "exists": "no", "rows": "", "use": "missing"})
    if not virtual.empty:
        rows.append({"file_path": "reports/virtual_alloy_shortlist.csv", "exists": "yes", "rows": len(virtual), "use": "source for final benefit-risk map"})
    return pd.DataFrame(rows)


def build_powder_recipe_index() -> pd.DataFrame:
    files = [REPORTS / "powder_batch_recipe_50g.csv", REPORTS / "powder_batch_recipe_100g.csv", REPORTS / "single_track_experiment_plan.md"]
    rows = []
    for path in files:
        rows.append(
            {
                "file_path": rel(path),
                "exists": "yes" if path.exists() else "no",
                "rows_or_bytes": len(pd.read_csv(path)) if path.exists() and path.suffix == ".csv" else (path.stat().st_size if path.exists() else ""),
                "main_manuscript_use": "index only",
            }
        )
    return pd.DataFrame(rows)


def write_caption() -> None:
    text = """# Bulk manuscript caption draft

**Figure 2. Locked benchmark performance and benchmark-informed task roles.** (a) Track A locked benchmark performance for the formal bulk tasks, shown as the primary metric mean with repeat-level uncertainty. Track A is interpreted as a bulk literature-domain interpolation benchmark. (b) Task-role map derived from the sealed Track A metrics and Track B robustness categories. Track B is retained as a robustness stress test that motivates risk-gated screening and conservative deployment roles. The model outputs support prioritization, not model-certified optimization, coating validation, or alloy-family extrapolation proof.

**Figure 3. Group-level interpretation and physics-consistency checks.** (a) Normalized group-level SHAP importance summarizes model behavior across composition, physical descriptors, thermodynamic descriptors available to the formal feature view, FeCoNiCrAlTi mechanism proxies, and processing/context descriptors. (b) Physics-consistency summary records whether model behavior is broadly aligned with expected metallurgical trends. These panels support interpretation of model behavior only and do not prove causal mechanisms or L12 precipitation.

**Figure 4. Risk-gated candidate screening and final experimental priorities.** (a) Candidate screening funnel from the broad virtual grid through risk gates and final shortlist. (b) Benefit-risk map for the final virtual-alloy shortlist, where available from sealed scoring outputs. (c) Nominal Fe-Co-Ni-Cr-Al-Ti compositions for C0, C1, C3, C2, and R1. The candidates are warning-labeled experimental priorities for later validation, not validated coatings or optimum alloys.
"""
    (REPORT_FIG / "bulk_manuscript_caption_draft.md").write_text(text, encoding="utf-8")


def write_cn_narrative() -> None:
    text = """# Bulk-mainline figures: 中文结果叙述草稿

## Figure 2
该图把封存后的 Track A 基准性能与最终任务角色放在同一逻辑链条中。左侧强调模型在体相文献域内的插值能力，右侧把 Track B 鲁棒性压力测试转化为部署角色，而不是把外推退化作为主图中心。这样可以说明：硬度回归和高硬度分类是主要性能信号，屈服强度与抗拉强度相关任务作为支持信号，延伸率只作为安全门控，phase-risk 只作为风险惩罚。不能据此声称涂层性能已经验证，也不能声称合金族外推已经被证明。

## Figure 3
该图展示模型解释层面的证据：不同任务的 SHAP 组重要性主要来自成分、物理描述符和 FeCoNiCrAlTi 机制相关代理特征；物理一致性汇总显示大多数任务与冶金预期大体一致，但延伸率任务需要保留 mixed caveat。该图的作用是支持“模型行为具有物理可解释性”的叙述，而不是证明因果机制、L12 析出或强化机制。

## Figure 4
该图展示风险门控筛选流程和最终实验优先候选。候选从虚拟合金池进入风险惩罚和 triage 逻辑，最终形成 C0/C1/C3/C2/R1 的实验优先级。C0/C1/C3 是首轮更稳健的实验组合，C2 是高风险边界探索，R1 是备用候选。该部分只能表述为计算筛选和实验优先级建议，不能表述为涂层验证、最优合金认证或 L12 析出证明。
"""
    (REPORT_FIG / "bulk_manuscript_results_narrative_cn.md").write_text(text, encoding="utf-8")


def write_methods_text() -> None:
    text = """# Bulk manuscript methods text

The manuscript figure package was generated only from sealed reports and existing outputs. Track A metrics were used as the formal bulk literature-domain interpolation benchmark, while Track B metrics were retained as robustness stress tests for claim-boundary and task-role assignment. No model was retrained, tuned, or rerun.

Feature interpretation was summarized at the group level using existing SHAP group-importance outputs and existing physics-consistency audits. These outputs are treated as model-behavior interpretation, not causal mechanism proof.

Candidate figures and tables use the sealed virtual-alloy and final experimental shortlist outputs. Candidate scores and risk gates are interpreted as warning-labeled prioritization for later experiments. The workflow does not claim coating validation, L12 precipitation, phase fractions, or model-certified optimum compositions.
"""
    (REPORT_FIG / "bulk_manuscript_methods_text_en.md").write_text(text, encoding="utf-8")


def write_assembly_recommendation(has_benefit: bool, has_combined: bool) -> None:
    fig4b = "include fig4b benefit-risk map" if has_benefit else "use bulk_table_benefit_risk_screening_map_data.csv instead of fig4b"
    combined = "fig4_risk_gated_screening_combined is available" if has_combined else "assemble Figure 4 from separate panels for readability"
    text = f"""# Bulk manuscript assembly recommendation

Main manuscript:
- Figure 2: use `fig2_benchmark_to_role_combined` or separate `fig2a` and `fig2b` if the journal layout is narrow.
- Figure 3: use `fig3a_shap_group_importance_summary` plus `fig3b_physics_consistency_summary`.
- Figure 4: use `fig4a_candidate_generation_funnel`, {fig4b}, and `fig4c_final_shortlist_composition`; {combined}.

Main tables:
- `bulk_table_task_role_policy.csv`
- `bulk_table_final_candidate_shortlist.csv`
- `bulk_table_claim_boundary.csv`

Supplementary:
- Track B full robustness table, benchmark protocol summary, feature QA summary, candidate scoring index, DFT-prior risk support table if available, and powder recipe index.
"""
    (REPORT_FIG / "bulk_manuscript_assembly_recommendation.md").write_text(text, encoding="utf-8")


def write_revision_notes() -> None:
    text = """# Bulk manuscript revision notes

- Created a bulk-mainline figure and table package from sealed reports only.
- Main figures emphasize Track A interpolation evidence, benchmark-informed task roles, group-level interpretation, and risk-gated candidate prioritization.
- Detailed Track B degradation and audit/pass-fail evidence are retained as supplementary tables instead of main pass/fail charts.
- No dataset, release, feature, benchmark, deployment, candidate, powder, or experiment-plan artifact was modified.
- No model training, tuning, benchmark rerun, deployment rerun, or candidate generation was performed.
- Mainline captions exclude non-formal data sources and preserve claim boundaries.
"""
    (REPORT_FIG / "bulk_manuscript_revision_notes.md").write_text(text, encoding="utf-8")


def write_caption_v2() -> None:
    text = """# Bulk manuscript caption draft v2

**Figure 2. Track A bulk-domain interpolation benchmark.** Locked Track A benchmark results for the formal bulk tasks, shown as the primary metric mean with repeat-level uncertainty. Regression performance is reported as R², classification tasks as PR-AUC, and phase-risk as macro PR-AUC. Track A is the bulk interpolation benchmark; Track B is retained in Table 1 as a claim-boundary stress test for role assignment.

**Figure 3. Risk-gated candidate screening and experimental priorities.** (a) Screening workflow from the 75,885-member virtual powder grid to 379,425 dilution-expanded scenarios, strict-gate review with zero automatic passes, conservative warning-labeled triage, and five final experimental priorities. The dilution-expanded scenarios are an expansion step, not a filtering step. (b) Shortlist benefit-risk positioning using sealed scoring outputs; the benefit score is the sealed scoring output and the risk proxy is the sealed risk-gate proxy. C2 is retained as a high-risk boundary candidate. (c) Nominal Fe-Co-Ni-Cr-Al-Ti powder compositions for C0, C1, C3, C2, and R1. C2 is a high-risk boundary and R1 is a reserve candidate. These candidates are warning-labeled experimental priorities, not validated coatings, optimum alloys, L12 proof, alloy-family extrapolation proof, or phase-fraction predictions.

**Optional supplementary figure.** Group-level SHAP importance summarizes model behavior by active descriptor group. It is model interpretation only and does not prove causal mechanisms.
"""
    (REPORT_FIG / "bulk_manuscript_caption_draft_v2.md").write_text(text, encoding="utf-8")


def write_cn_narrative_v2() -> None:
    text = """# Bulk-mainline figures: 中文结果叙述草稿 v2

## Figure 2
修订后的 Figure 2 只保留 Track A 锁定基准性能，突出体相文献域内插值能力。回归任务使用 R²，分类任务使用 PR-AUC，phase-risk 使用 macro PR-AUC。Track B 不再作为主图弱点展示，而是进入主表作为 claim-boundary stress test，用来决定每个任务在后续风险门控筛选中的角色。

## Main Table 1
任务角色表把 Track A 性能、Track B 鲁棒性类别和最终部署角色连接起来。这样可以避免把 Track B 退化画成主图失败，同时保留审稿人需要的透明度。允许的叙述是：Track B 用于限制结论和分配任务角色；不能说它证明了合金族外推。

## Figure 3
Figure 3 聚焦候选筛选主线：虚拟粉末网格经过稀释情景扩展，再经过严格门控和保守 triage，最终形成五个实验优先候选。稀释扩展被明确为 scenario expansion，而不是 filtering。benefit-risk 图展示最终候选在封存评分与风险代理下的位置；C2 是高风险边界，R1 是备用候选。成分图只表示名义粉末成分，不能等同于最终涂层成分，也不能作为实验验证或最优合金证明。

## Supplementary
SHAP 组重要性可以作为补充图，用来说明模型行为与物理描述符、成分和上下文描述符之间的关系。物理一致性改为表格，不再用条形长度表示 consistent/mixed 等类别状态。
"""
    (REPORT_FIG / "bulk_manuscript_results_narrative_cn_v2.md").write_text(text, encoding="utf-8")


def write_assembly_recommendation_v2() -> None:
    text = """# Bulk manuscript assembly recommendation v2

Main Figure 2:
- `fig2a_track_a_locked_benchmark_performance` only.

Main Table 1:
- `reports/tables/bulk_table_task_role_policy_main.csv`.

Main Figure 3:
- `fig4a_risk_gated_screening_workflow`
- `fig4b_shortlist_benefit_risk_positioning`
- `fig4c_final_shortlist_composition`

Optional or supplementary:
- `fig3a_shap_group_importance_summary`
- `reports/tables/bulk_table_physics_consistency_summary.csv`

Do not use `fig2_benchmark_to_role_combined` as a recommended main figure. Do not use categorical/pass-fail state bar charts in the main figure package.
"""
    (REPORT_FIG / "bulk_manuscript_assembly_recommendation_v2.md").write_text(text, encoding="utf-8")


def write_revision_notes_v2() -> None:
    text = """# Bulk manuscript revision notes v2

- Figure 2 was reduced to the Track A interpolation benchmark only.
- Metric labels were revised to R², PR-AUC, and macro PR-AUC.
- The task-role map was moved from a figure to `bulk_table_task_role_policy_main.csv`.
- Physics consistency was moved from a categorical bar chart to `bulk_table_physics_consistency_summary.csv`.
- Figure 4a was rebuilt as a count-based workflow that distinguishes dilution expansion from filtering and avoids log-scale zero representation.
- Figure 4b was renamed to shortlist benefit-risk positioning and uses background virtual candidates where available.
- Captions and assembly recommendations now emphasize bulk-domain screening and conservative experimental prioritization.
- No sealed data, release, feature, benchmark, deployment, candidate, or experiment artifact was modified.
"""
    (REPORT_FIG / "bulk_manuscript_revision_notes_v2.md").write_text(text, encoding="utf-8")


def write_caption_v3() -> None:
    text = """# Bulk manuscript caption draft v3

**Main Figure 1. Bulk model reliability and interpretation.** (a) OOF parity plot for the locked HV regression model, using sealed final-benchmark out-of-fold predictions aggregated by release row. This is a bulk literature-domain OOF prediction assessment, not coating validation. (b) Compact Track A performance summary for the formal tasks: HV regression is reported as R², classification tasks as PR-AUC, and phase-risk as macro PR-AUC. Track B is not plotted here; it is retained in Main Table 1 as a claim-boundary stress test for role assignment. (c) Descriptor-group contribution from sealed SHAP group-importance outputs for representative tasks. These values summarize model behavior only and do not prove causal mechanisms, L12 precipitation, or strengthening.

**Main Figure 2. Risk-gated candidate prioritization.** (a) Compact screening workflow from the 75,885-member virtual powder grid to 379,425 dilution-expanded scenarios, strict-gate review with zero automatic passes, conservative warning-labeled triage, and five final experimental priorities. Dilution-expanded scenarios are scenario expansion, not filtering. (b) Shortlist positioning in the benefit-risk landscape. The benefit score is the sealed scoring output, and the risk proxy is the sealed B2/Laves/Sigma risk-gate proxy. Background virtual candidates are shown in light gray; C0, C1, C3, R1, and C2 are highlighted. C2 is retained as a high-risk boundary candidate. (c) Final nominal powder compositions for C0, C1, C3, R1, and C2. These are nominal powder compositions, not measured coating compositions. The shortlist represents warning-labeled experimental priorities, not coating validation, not validated coatings, optimum alloys, alloy-family extrapolation proof, L12 proof, or phase-fraction prediction.
"""
    (REPORT_FIG / "bulk_manuscript_caption_draft_v3.md").write_text(text, encoding="utf-8")


def write_cn_narrative_v3() -> None:
    text = """# Bulk-mainline final figures: 中文结果叙述草稿 v3

## Main Figure 1
第一张主图把体相主线模型的“可靠性证据”和“解释证据”放在一起。a 图使用封存 final benchmark 的 HV 回归 OOF 预测，展示 observed HV 与 OOF predicted HV 的一致性；这只能说明体相文献域内的 OOF 预测能力，不能解释为涂层验证。b 图用简洁的 lollipop/误差线展示 Track A 锁定基准性能，避免在主图中过度强调 Track B 退化。c 图展示代表性任务的 SHAP 组贡献，用于说明模型行为由成分、物理描述符、活跃热力学描述符、机制代理和上下文描述符共同支撑，但不能作为因果机制或 L12 析出证明。

## Main Table 1
Track B 结果被保留在任务角色表中，用来约束结论和分配部署角色。该处理方式比把 Track B 退化做成主图更适合正式论文叙事：Track A 负责展示体相插值能力，Track B 负责定义 claim boundary。

## Main Figure 2
第二张主图展示风险门控候选优先级。a 图是紧凑筛选流程，明确稀释扩展是 scenario expansion，不是过滤步骤；严格门控没有自动通过候选，因此后续只保留 warning-labeled triage。b 图把背景虚拟候选作为浅灰色点，突出 C0/C1/C3/R1/C2 在 benefit-risk landscape 中的位置；C2 是高风险边界候选。c 图展示最终候选的名义粉末成分，顺序为 C0、C1、C3、R1、C2。该图不能被解读为实际涂层成分、涂层性能验证、最优合金认证或 L12 机制证明。

## Main Table 2
候选表给出每个候选的名义成分、角色、选择依据、主要 caveat 和实验用途。表述重点应保持为 experimental-priority shortlist，而不是 validated coating 或 optimum composition。
"""
    (REPORT_FIG / "bulk_manuscript_results_narrative_cn_v3.md").write_text(text, encoding="utf-8")


def write_assembly_recommendation_v3() -> None:
    text = """# Bulk manuscript assembly recommendation v3

Main figures:
- Main Figure 1: `fig1_bulk_model_reliability_interpretation`
- Main Figure 2: `fig2_risk_gated_candidate_prioritization`

Main tables:
- Main Table 1: `reports/tables/bulk_table_task_role_policy_main_v3.csv`
- Main Table 2: `reports/tables/bulk_table_final_experimental_priority_shortlist_v3.csv`

Supplementary retained:
- detailed Track B degradation table/figure
- full SHAP group-importance table if the representative main panel is not sufficient
- physics consistency table only, not a categorical figure
- claim-boundary table

Do not use categorical/pass-fail/all-zero charts as main figures.
"""
    (REPORT_FIG / "bulk_manuscript_assembly_recommendation_v3.md").write_text(text, encoding="utf-8")


def write_revision_notes_v3() -> None:
    text = """# Bulk manuscript revision notes v3

- Rebuilt the bulk manuscript package as two top-journal-style main figures and two main tables.
- Added HV regression OOF parity using sealed final-benchmark OOF predictions.
- Kept Track A performance as a compact main figure and moved Track B role logic to Main Table 1.
- Used representative SHAP group contributions in Main Figure 1 and retained physics consistency as a table only.
- Rebuilt candidate prioritization as compact workflow, benefit-risk landscape with light-gray background candidates, and ordered nominal composition panel.
- Candidate order is C0, C1, C3, R1, C2.
- No datasets, releases, features, models, benchmarks, deployment artifacts, candidate rankings, or experiment plans were modified.
"""
    (REPORT_FIG / "bulk_manuscript_revision_notes_v3.md").write_text(text, encoding="utf-8")


def write_manifest(files: list[Path]) -> pd.DataFrame:
    timestamp = pd.Timestamp.now().isoformat()
    rows = []
    for path in files:
        rows.append(
            {
                "figure_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_values": "reports/figures/bulk_manuscript_source_values.csv",
                "generated_by": "scripts/62_build_bulk_manuscript_figures.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "bulk_manuscript_manifest.csv", index=False)
    return manifest


def write_manifest_v2(files: list[Path]) -> pd.DataFrame:
    timestamp = pd.Timestamp.now().isoformat()
    rows = []
    for path in files:
        rows.append(
            {
                "figure_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_values": "reports/figures/bulk_manuscript_source_values_v2.csv",
                "generated_by": "scripts/62_build_bulk_manuscript_figures.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "bulk_manuscript_manifest_v2.csv", index=False)
    return manifest


def write_manifest_v3(files: list[Path]) -> pd.DataFrame:
    timestamp = pd.Timestamp.now().isoformat()
    rows = []
    for path in files:
        rows.append(
            {
                "figure_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_values": "reports/figures/bulk_manuscript_source_values_v3.csv",
                "generated_by": "scripts/62_build_bulk_manuscript_figures.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "bulk_manuscript_manifest_v3.csv", index=False)
    return manifest


def short_group(value: str) -> str:
    return {
        "X_comp": "composition",
        "X_phys_basic": "physical",
        "X_thermo_active": "thermo active",
        "X_feconicralti_mechanism": "mechanism proxies",
        "X_processing_context": "processing/context",
    }.get(value, value)


def short_group_v2(value: str) -> str:
    return {
        "X_comp": "composition",
        "X_phys_basic": "physical descriptors",
        "X_thermo_active": "active thermo",
        "X_feconicralti_mechanism": "mechanism proxies",
        "X_processing_context": "context descriptors",
    }.get(value, value)


def display_metric_name(metric: str, task: str) -> str:
    if task == "performance_hv_regression" or metric == "R2":
        return "R²"
    if task == "phase_risk_internal" or metric == "macro_PR_AUC":
        return "macro PR-AUC"
    if metric == "PR_AUC":
        return "PR-AUC"
    if metric == "ROC_AUC":
        return "ROC-AUC"
    return str(metric).replace("_", "-")


def workflow_source_for(title: str) -> Path:
    if title == "Virtual powder grid":
        return REPORTS / "candidate_gate_failure_summary.md"
    if title == "Dilution-expanded scenarios":
        return REPORTS / "candidate_dilution_grid.csv"
    if title == "Strict gate":
        return REPORTS / "candidate_gate_failure_summary.md"
    if title == "Conservative triage":
        return REPORTS / "virtual_alloy_shortlist.csv"
    return REPORTS / "final_experimental_shortlist_v3.csv"


def workflow_source_for_v3(label: str) -> Path:
    if label == "Virtual grid":
        return REPORTS / "candidate_gate_failure_summary.md"
    if label == "Dilution scenarios":
        return REPORTS / "candidate_dilution_grid.csv"
    if label == "Strict gate":
        return REPORTS / "candidate_gate_failure_summary.md"
    if label == "Triage":
        return REPORTS / "virtual_alloy_shortlist.csv"
    return REPORTS / "final_experimental_shortlist_v3.csv"


def risk_proxy_column(background: pd.DataFrame, shortlist_scores: pd.DataFrame) -> str:
    for col in ["B2_Laves_Sigma_risk_worst", "phase_risk_worst"]:
        if (not background.empty and col in background.columns) or (not shortlist_scores.empty and col in shortlist_scores.columns):
            return col
    return "phase_risk_worst"


def ordered_shortlist(shortlist: pd.DataFrame) -> pd.DataFrame:
    order = {
        "C0_baseline": 0,
        "C1_mechanism_centered_balanced": 1,
        "C3_dilution_robust_fallback": 2,
        "R1_optional_reserve": 3,
        "C2_high_hardness_boundary": 4,
    }
    frame = shortlist.copy()
    frame["_order"] = frame["role"].map(order).fillna(99)
    return frame.sort_values("_order").drop(columns=["_order"])


def role_label(role: str) -> str:
    return {
        "C0_baseline": "C0",
        "C1_mechanism_centered_balanced": "C1",
        "C3_dilution_robust_fallback": "C3",
        "C2_high_hardness_boundary": "C2",
        "R1_optional_reserve": "R1",
    }.get(role, role)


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
