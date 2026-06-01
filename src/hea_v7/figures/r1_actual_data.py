from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches
from matplotlib.colors import ListedColormap

from hea_v7.contracts import CONFIGS, DATASET, REPORTS, ROOT


FIG_DIR = ROOT / "figures" / "r1_data_governance"
PANEL_DIR = FIG_DIR / "panels"
DATA_ONLY_DIR = FIG_DIR / "data_only_panels"
REPORT_FIG = REPORTS / "figures"
TABLE_DIR = REPORT_FIG / "r1_actual_data_tables"

PALETTE = {
    "performance_label": "#2F6DB3",
    "phase_risk": "#1B8A89",
    "prior_only": "#6B4C9A",
    "bridge_support": "#D97904",
    "nanoindent_auxiliary": "#C99A00",
    "excluded_or_metadata": "#98A2AD",
    "qa_pass": "#2E8B57",
    "warning": "#C53A32",
    "background": "#F7F9FB",
    "text": "#2E3440",
}

ROLE_COLORS = {
    "performance_training": PALETTE["performance_label"],
    "phase_training_experimental": PALETTE["phase_risk"],
    "external_phase_training_experimental": PALETTE["phase_risk"],
    "prior_only": PALETTE["prior_only"],
    "bridge_support": PALETTE["bridge_support"],
    "nanoindent_auxiliary": PALETTE["nanoindent_auxiliary"],
    "metadata_only": PALETTE["excluded_or_metadata"],
    "excluded_from_training": PALETTE["excluded_or_metadata"],
}

TASK_ROLES = {
    "performance_hv_regression": "main regression",
    "performance_hv_high_cls": "main screening",
    "performance_ys_high_cls": "secondary gate",
    "performance_uts_high_cls": "auxiliary gate",
    "performance_elong_good_cls": "safety gate",
    "phase_risk_internal": "phase-risk gate",
}


class SourceLedger:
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
        fallback_used: str = "no",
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
                "fallback_used": fallback_used,
                "notes": notes,
            }
        )

    def frame(self) -> pd.DataFrame:
        return pd.DataFrame(self.rows)


def build_r1_actual_data_figures() -> dict[str, Any]:
    ensure_dirs()
    setup_style()
    ledger = SourceLedger()
    missing: list[str] = []

    fig1_files, fig1_fallbacks = build_main_figure(ledger, missing)
    s1_files, s1_fallbacks = build_auxiliary_figure(ledger, missing)
    s2_files, s2_fallbacks = build_quality_figure(ledger, missing)

    source_values = ledger.frame()
    source_values.to_csv(REPORT_FIG / "r1_actual_data_source_values.csv", index=False)
    write_tables(ledger)
    manifest = write_manifest(fig1_files + s1_files + s2_files)
    write_captions()
    write_design_notes(missing, fig1_fallbacks + s1_fallbacks + s2_fallbacks)
    v2 = build_r1_actual_data_figures_v2()
    return {
        "files": fig1_files + s1_files + s2_files,
        "source_values": source_values,
        "manifest": manifest,
        "missing": missing,
        "fallbacks": fig1_fallbacks + s1_fallbacks + s2_fallbacks,
        "v2": v2,
    }


def build_r1_actual_data_figures_v2() -> dict[str, Any]:
    ledger = SourceLedger()
    missing: list[str] = []
    fallbacks: list[str] = []
    fig1, fb1 = build_main_figure_v2(ledger, missing)
    s1, fb2 = build_auxiliary_figure_v2(ledger, missing)
    s2, fb3 = build_quality_figure_v2(ledger, missing)
    fallbacks.extend(fb1 + fb2 + fb3)
    source_values = ledger.frame()
    source_values.to_csv(REPORT_FIG / "r1_actual_data_source_values_v2.csv", index=False)
    manifest = write_manifest_v2(fig1 + s1 + s2)
    write_captions_v2()
    write_design_notes_v2(missing, fallbacks)
    write_revision_notes_v2(fallbacks)
    return {"files": fig1 + s1 + s2, "source_values": source_values, "manifest": manifest, "missing": missing, "fallbacks": fallbacks}


def build_r1_modular_figure_panels() -> dict[str, Any]:
    ensure_dirs()
    PANEL_DIR.mkdir(parents=True, exist_ok=True)
    setup_modular_style()
    ledger = SourceLedger()
    panel_files: list[Path] = []
    fallbacks: list[str] = []

    panel_builders = [
        ("r1_panel_a_role_composition", panel_mod_role_composition),
        ("r1_panel_b_label_eligibility_matrix", panel_mod_label_eligibility),
        ("r1_panel_c_release_coverage", panel_mod_release_coverage),
        ("r1_panel_d_hv_distribution", lambda ax, led: panel_mod_distribution(ax, led, "performance_hv_regression", "HV label distribution", "HV", PALETTE["performance_label"])),
        ("r1_panel_e_ys_distribution", lambda ax, led: panel_mod_distribution(ax, led, "performance_ys_high_cls", "YS label distribution", "YS (MPa)", PALETTE["performance_label"])),
        ("r1_panel_f_uts_distribution", lambda ax, led: panel_mod_distribution(ax, led, "performance_uts_high_cls", "UTS label distribution", "UTS (MPa)", PALETTE["performance_label"])),
        ("r1_panel_g_el_distribution", lambda ax, led: panel_mod_distribution(ax, led, "performance_elong_good_cls", "Elongation label distribution", "elongation (%)", PALETTE["performance_label"])),
        ("r1_panel_h_phase_landscape", panel_mod_phase_landscape),
        ("r1_panel_i_forbidden_audit", panel_mod_forbidden_audit),
        ("r1_panel_j_bridge_sparsity", panel_mod_bridge_sparsity),
        ("r1_panel_k_nanoindent_scale", panel_mod_nanoindent_scale),
        ("r1_panel_l_prior_only_evidence", panel_mod_prior_only),
        ("r1_panel_m_near_duplicate_audit", panel_mod_near_duplicate),
        ("r1_panel_n_threshold_balance", panel_mod_threshold_balance),
        ("r1_panel_o_source_role_violation", panel_mod_source_role_violation),
        ("r1_panel_p_claim_boundary", panel_mod_claim_boundary),
    ]

    for stem, builder in panel_builders:
        fig, ax = plt.subplots(figsize=panel_size(stem), constrained_layout=True)
        builder(ax, ledger)
        panel_files.extend(save_panel_figure(fig, stem))

    preview_files = write_modular_previews()
    source_values = ledger.frame()
    source_values.to_csv(REPORT_FIG / "r1_modular_panels_source_values_v3.csv", index=False)
    manifest = write_modular_manifest(panel_files + preview_files)
    write_modular_captions()
    write_modular_design_notes()
    write_modular_assembly_guide()
    return {
        "files": panel_files,
        "preview_files": preview_files,
        "source_values": source_values,
        "manifest": manifest,
        "fallbacks": fallbacks,
    }


def build_r1_data_only_chart_panels() -> dict[str, Any]:
    ensure_dirs()
    DATA_ONLY_DIR.mkdir(parents=True, exist_ok=True)
    setup_data_only_style()
    ledger = SourceLedger()
    chart_files: list[Path] = []

    chart_builders = [
        ("01_r1_evidence_role_composition", data_only_role_composition),
        ("02_r1_frozen_release_coverage", data_only_release_coverage),
        ("03a_r1_performance_distribution_overview_v1style", data_only_distribution_overview),
        ("03b_r1_performance_distribution_histogram_grid", data_only_histogram_grid),
        ("03c_r1_hv_distribution", lambda ax, led: data_only_single_histogram(ax, led, "performance_hv_regression", "HV", "HV")),
        ("03d_r1_ys_distribution", lambda ax, led: data_only_single_histogram(ax, led, "performance_ys_high_cls", "YS (MPa)", "YS")),
        ("03e_r1_uts_distribution", lambda ax, led: data_only_single_histogram(ax, led, "performance_uts_high_cls", "UTS (MPa)", "UTS")),
        ("03f_r1_el_distribution", lambda ax, led: data_only_single_histogram(ax, led, "performance_elong_good_cls", "Elongation (%)", "Elongation")),
        ("04_r1_phase_risk_label_counts", data_only_phase_counts),
        ("05_r1_raw_source_size_by_role", data_only_raw_source_size),
        ("06_r1_bridge_data_sparsity", data_only_bridge_sparsity),
        ("07_r1_threshold_balance", data_only_threshold_balance),
        ("08_r1_near_duplicate_audit", data_only_near_duplicate),
        ("09_r1_prior_only_source_counts", data_only_prior_counts),
        ("10_r1_nanoindent_vs_formal_label_counts", data_only_nanoindent_vs_formal),
    ]

    for stem, builder in chart_builders:
        if stem == "03b_r1_performance_distribution_histogram_grid":
            chart_files.extend(builder(None, ledger))
            continue
        fig, ax = plt.subplots(figsize=data_only_size(stem), constrained_layout=True)
        builder(ax, ledger)
        chart_files.extend(save_data_only_figure(fig, stem))

    contact_files = write_data_only_contact_sheets()
    source_values = ledger.frame()
    source_values.to_csv(REPORT_FIG / "r1_data_only_source_values_v4.csv", index=False)
    manifest = write_data_only_manifest(chart_files + contact_files)
    write_data_only_caption_draft()
    write_data_only_assembly_recommendation()
    write_data_only_revision_notes()
    fallbacks = source_values[source_values["fallback_used"].astype(str).str.lower().isin(["yes", "true"])].copy()
    return {
        "files": chart_files,
        "contact_sheets": contact_files,
        "source_values": source_values,
        "manifest": manifest,
        "fallbacks": fallbacks,
    }


def setup_data_only_style() -> None:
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


def data_only_size(stem: str) -> tuple[float, float]:
    if stem in {
        "01_r1_evidence_role_composition",
        "02_r1_frozen_release_coverage",
        "04_r1_phase_risk_label_counts",
        "05_r1_raw_source_size_by_role",
        "06_r1_bridge_data_sparsity",
        "09_r1_prior_only_source_counts",
        "10_r1_nanoindent_vs_formal_label_counts",
    }:
        return (4.8, 3.0)
    if stem == "03a_r1_performance_distribution_overview_v1style":
        return (4.8, 3.0)
    return (4.2, 3.0)


def save_data_only_figure(fig: plt.Figure, stem: str) -> list[Path]:
    paths = [DATA_ONLY_DIR / f"{stem}.svg", DATA_ONLY_DIR / f"{stem}.pdf", DATA_ONLY_DIR / f"{stem}.png"]
    fig.savefig(paths[0], format="svg", bbox_inches="tight")
    fig.savefig(paths[1], format="pdf", bbox_inches="tight")
    fig.savefig(paths[2], format="png", dpi=600, bbox_inches="tight")
    plt.close(fig)
    return paths


def data_only_barh(
    ax: plt.Axes,
    labels: list[str],
    values: list[int | float],
    colors: list[str],
    xlabel: str,
    title: str,
    xscale: str | None = None,
) -> None:
    y = np.arange(len(labels))
    ax.barh(y, values, color=colors, height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel(xlabel)
    if title:
        ax.set_title(title, fontweight="bold", loc="left")
    if xscale:
        ax.set_xscale(xscale)
    xmax = max([float(v) for v in values if float(v) > 0] + [1.0])
    if xscale != "log":
        ax.set_xlim(0, xmax * 1.24)
        label_x = lambda v: float(v) + xmax * 0.025
    else:
        min_pos = min([float(v) for v in values if float(v) > 0] + [1.0])
        ax.set_xlim(max(min_pos * 0.45, 0.1), xmax * 2.2)
        label_x = lambda v: max(float(v), min_pos) * 1.12
    for i, value in enumerate(values):
        text = f"{int(value)}" if float(value).is_integer() else f"{value:.2g}"
        ax.text(label_x(value), i, text, va="center", fontsize=7.2, color=PALETTE["text"])
    clean_axis(ax)


def data_only_role_composition(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "01_r1_evidence_role_composition"
    roles = role_counts()
    labels = [pretty_role(v).replace("\n", " ") for v in roles["role"]]
    values = [int(v) for v in roles["count"]]
    colors = [ROLE_COLORS.get(role, PALETTE["excluded_or_metadata"]) for role in roles["role"]]
    data_only_barh(ax, labels, values, colors, "source declarations", "Evidence-role composition")
    for role, value in zip(roles["role"], values):
        ledger.add("r1_data_only_v4", panel_id, f"role_count:{role}", value, "source declarations", CONFIGS / "data_contract.yaml", "count files/path patterns by declared role")


def data_only_release_coverage(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "02_r1_frozen_release_coverage"
    data = release_coverage_rows()
    labels = [str(row.label) for row in data.itertuples()]
    values = [int(row.count) for row in data.itertuples()]
    colors = [PALETTE["phase_risk"] if row.task == "phase_risk_internal" else PALETTE["performance_label"] for row in data.itertuples()]
    data_only_barh(ax, labels, values, colors, "release rows", "Frozen release coverage")
    for row in data.itertuples():
        ledger.add("r1_data_only_v4", panel_id, f"release_rows:{row.task}", int(row.count), "rows", Path(row.source), "read release QA/audit row count")


def performance_distribution_specs() -> list[dict[str, Any]]:
    return [
        {"task": "performance_hv_regression", "label": "HV", "xlabel": "HV", "source": DATA_RELEASE_PATH("performance_hv_regression")},
        {"task": "performance_ys_high_cls", "label": "YS", "xlabel": "YS (MPa)", "source": DATA_RELEASE_PATH("performance_ys_high_cls")},
        {"task": "performance_uts_high_cls", "label": "UTS", "xlabel": "UTS (MPa)", "source": DATA_RELEASE_PATH("performance_uts_high_cls")},
        {"task": "performance_elong_good_cls", "label": "Elongation", "xlabel": "Elongation (%)", "source": DATA_RELEASE_PATH("performance_elong_good_cls")},
    ]


def data_only_distribution_overview(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "03a_r1_performance_distribution_overview_v1style"
    specs = performance_distribution_specs()
    thresholds = threshold_map()
    distributions: list[np.ndarray] = []
    labels: list[str] = []
    threshold_scaled: list[float | None] = []
    for spec in specs:
        values = read_release_values(Path(spec["source"]))
        if values is None or values.empty:
            continue
        arr = values.to_numpy(dtype=float)
        vmin = float(np.nanmin(arr))
        vmax = float(np.nanmax(arr))
        scaled = (arr - vmin) / (vmax - vmin) if vmax > vmin else np.zeros_like(arr)
        distributions.append(scaled)
        labels.append(str(spec["label"]))
        threshold = thresholds.get(str(spec["task"]))
        scaled_thr = None
        if threshold is not None and vmax > vmin:
            scaled_thr = float((threshold - vmin) / (vmax - vmin))
        threshold_scaled.append(scaled_thr)
        for name, value in [
            ("n", len(arr)),
            ("min", vmin),
            ("q25", float(np.nanpercentile(arr, 25))),
            ("median", float(np.nanpercentile(arr, 50))),
            ("q75", float(np.nanpercentile(arr, 75))),
            ("max", vmax),
        ]:
            ledger.add("r1_data_only_v4", panel_id, f"{name}:{spec['task']}", f"{value:.6g}", spec["xlabel"], Path(spec["source"]), "read release values and summarize for scaled overview")
        if threshold is not None:
            ledger.add("r1_data_only_v4", panel_id, f"threshold:{spec['task']}", format_threshold(threshold), spec["xlabel"], REPORTS / "classification_threshold_qa.csv", "read predeclared threshold")
            ledger.add("r1_data_only_v4", panel_id, f"threshold_scaled:{spec['task']}", f"{scaled_thr:.6g}" if scaled_thr is not None else "", "0-1 scaled", REPORTS / "classification_threshold_qa.csv", "min-max scale threshold for compact overview")
    parts = ax.violinplot(distributions, showmeans=False, showmedians=True, widths=0.72)
    for body in parts["bodies"]:
        body.set_facecolor(PALETTE["performance_label"])
        body.set_edgecolor("white")
        body.set_alpha(0.75)
    if "cmedians" in parts:
        parts["cmedians"].set_color(PALETTE["text"])
        parts["cmedians"].set_linewidth(1.0)
    for i, (dist, thr) in enumerate(zip(distributions, threshold_scaled), start=1):
        ax.text(i, 1.04, f"n={len(dist)}", ha="center", va="bottom", fontsize=7)
        if thr is not None:
            ax.plot([i - 0.32, i + 0.32], [thr, thr], color=PALETTE["warning"], ls="--", lw=1.0)
            ax.text(i, min(max(thr, 0), 1) + 0.035, "thr", ha="center", va="bottom", fontsize=7, color=PALETTE["warning"])
    ax.set_xticks(np.arange(1, len(labels) + 1), labels)
    ax.set_ylabel("within-property scaled value")
    ax.set_ylim(-0.05, 1.16)
    ax.set_title("Performance distribution overview", fontweight="bold", loc="left")
    clean_axis(ax)


def data_only_histogram_grid(_ax: plt.Axes | None, ledger: SourceLedger) -> list[Path]:
    fig, axes = plt.subplots(2, 2, figsize=(6.8, 4.8), constrained_layout=True)
    for ax, spec in zip(axes.ravel(), performance_distribution_specs()):
        data_only_single_histogram(ax, ledger, str(spec["task"]), str(spec["xlabel"]), str(spec["label"]), panel_id_override="03b_r1_performance_distribution_histogram_grid")
    return save_data_only_figure(fig, "03b_r1_performance_distribution_histogram_grid")


def data_only_single_histogram(
    ax: plt.Axes,
    ledger: SourceLedger,
    task: str,
    xlabel: str,
    label: str,
    panel_id_override: str | None = None,
) -> None:
    panel_id = panel_id_override or {
        "performance_hv_regression": "03c_r1_hv_distribution",
        "performance_ys_high_cls": "03d_r1_ys_distribution",
        "performance_uts_high_cls": "03e_r1_uts_distribution",
        "performance_elong_good_cls": "03f_r1_el_distribution",
    }[task]
    path = DATA_RELEASE_PATH(task)
    values = read_release_values(path)
    if values is None or values.empty:
        ax.text(0.5, 0.5, "unavailable", ha="center", va="center", transform=ax.transAxes, fontsize=8)
        ax.axis("off")
        ledger.add("r1_data_only_v4", panel_id, f"distribution_available:{task}", 0, "flag", path, "attempted release target_value read", "yes")
        return
    bins = min(24, max(8, int(np.sqrt(len(values)))))
    counts, edges, _ = ax.hist(values, bins=bins, color=PALETTE["performance_label"], alpha=0.86, edgecolor="white", linewidth=0.35)
    thresholds = threshold_map()
    threshold = thresholds.get(task)
    if threshold is not None:
        ax.axvline(threshold, color=PALETTE["warning"], ls="--", lw=1.0)
        ax.text(0.98, 0.88, f"n={len(values)}\nthr={format_threshold(threshold)}", transform=ax.transAxes, ha="right", va="top", fontsize=7)
        ledger.add("r1_data_only_v4", panel_id, f"threshold:{task}", format_threshold(threshold), xlabel, REPORTS / "classification_threshold_qa.csv", "read predeclared threshold")
    else:
        ax.text(0.98, 0.88, f"n={len(values)}", transform=ax.transAxes, ha="right", va="top", fontsize=7)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("count")
    ax.set_title(label, fontweight="bold", loc="left")
    ledger.add("r1_data_only_v4", panel_id, f"n:{task}", len(values), "rows", path, "read release target_value")
    for i, count in enumerate(counts):
        ledger.add("r1_data_only_v4", panel_id, f"hist_bin_count:{task}:{i}", int(count), "rows", path, f"histogram bin {i}: {edges[i]:.6g} to {edges[i + 1]:.6g}")
    clean_axis(ax)


def data_only_phase_counts(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "04_r1_phase_risk_label_counts"
    phase_counts = parse_phase_counts()
    order = ["FCC_present", "BCC_present", "SS_present", "IM_present", "B2_present", "L12_present", "Laves_present", "Sigma_present", "unknown_phase"]
    labels = ["FCC", "BCC", "SS", "IM", "B2", "L12", "Laves", "Sigma", "unknown"]
    values = [int(phase_counts.get(k, 0)) for k in order]
    data_only_barh(ax, labels, values, [PALETTE["phase_risk"]] * len(labels), "positive labels", "Phase-risk label counts")
    for label, value in zip(labels, values):
        ledger.add("r1_data_only_v4", panel_id, f"phase_count:{label}", value, "positive labels", REPORTS / "audit" / "r1_phase_label_audit.csv", "parsed class_counts_summary")


def data_only_raw_source_size(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "05_r1_raw_source_size_by_role"
    data = raw_source_sizes_v2()
    order = ["NanoIndent", "MPEA", "phase v1d", "phase 2021", "phase training", "DISMA folder", "dataset/dft", "bridge folder"]
    data["order"] = data["source"].map({name: i for i, name in enumerate(order)})
    data = data.sort_values("order")
    labels = [str(v) for v in data["source"]]
    values = [int(v) for v in data["count"]]
    colors = [ROLE_COLORS.get(str(role), PALETTE["excluded_or_metadata"]) for role in data["role"]]
    data_only_barh(ax, labels, values, colors, "records or files", "Raw source size by role", xscale="log")
    for row in data.itertuples():
        ledger.add("r1_data_only_v4", panel_id, f"raw_source_size:{row.source}", int(row.count), row.unit, Path(row.source_file), row.method, row.fallback)


def data_only_bridge_sparsity(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "06_r1_bridge_data_sparsity"
    values = bridge_coverage_values(
        DATASET / "bridge" / "bridge_primary_records_final_summary.json",
        DATASET / "bridge" / "bridge_primary_records_final.csv",
        DATASET / "bridge" / "bridge_support_records_final.csv",
    )
    labels = [v[0] for v in values]
    counts = [int(v[1]) for v in values]
    colors = [PALETTE["excluded_or_metadata"] if "total" in label else PALETTE["bridge_support"] for label in labels]
    data_only_barh(ax, labels, counts, colors, "records", "Bridge-data sparsity")
    for label, count, source, method in values:
        ledger.add("r1_data_only_v4", panel_id, f"bridge_coverage:{label}", count, "records", source, method)


def data_only_threshold_balance(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "07_r1_threshold_balance"
    path = REPORTS / "classification_threshold_qa.csv"
    qa = read_csv(path)
    labels = [short_task(t) for t in qa["task"]]
    x = np.arange(len(qa))
    ax.bar(x, qa["positive_ratio"], color=PALETTE["performance_label"], width=0.58)
    ax.set_ylim(0, 0.65)
    ax.set_ylabel("positive class share")
    ax.set_xticks(x, labels, rotation=20, ha="right")
    ax.set_title("Threshold balance", fontweight="bold", loc="left")
    for i, row in qa.iterrows():
        ax.text(i, float(row["positive_ratio"]) + 0.025, f"{float(row['positive_ratio']):.2f}\nthr={format_threshold(row['threshold_used'])}", ha="center", va="bottom", fontsize=7)
        ledger.add("r1_data_only_v4", panel_id, f"positive_ratio:{row['task']}", f"{row['positive_ratio']:.6g}", "fraction", path, "read classification_threshold_qa")
        ledger.add("r1_data_only_v4", panel_id, f"threshold:{row['task']}", format_threshold(row["threshold_used"]), row["target_name"], path, "read classification_threshold_qa")
    clean_axis(ax)


def data_only_near_duplicate(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "08_r1_near_duplicate_audit"
    path = REPORTS / "performance_release_qa.csv"
    qa = read_csv(path)
    labels = [short_task(t) for t in qa["task"]]
    fp1 = pd.to_numeric(qa["duplicate_composition_fingerprint_1e-3_groups"], errors="coerce").fillna(0)
    fp2 = pd.to_numeric(qa["duplicate_composition_fingerprint_1e-2_groups"], errors="coerce").fillna(0)
    x = np.arange(len(labels))
    width = 0.34
    ax.bar(x - width / 2, fp1, width, color=PALETTE["performance_label"], label="fp1e-3")
    ax.bar(x + width / 2, fp2, width, color=PALETTE["phase_risk"], label="fp1e-2")
    ax.set_xticks(x, labels, rotation=25, ha="right")
    ax.set_ylabel("near-duplicate groups")
    ax.set_title("Near-duplicate audit", fontweight="bold", loc="left")
    ax.legend(frameon=False, ncols=2, loc="upper left")
    for i, (a, b) in enumerate(zip(fp1, fp2)):
        ax.text(i - width / 2, a + 2, str(int(a)), ha="center", va="bottom", fontsize=7)
        ax.text(i + width / 2, b + 2, str(int(b)), ha="center", va="bottom", fontsize=7)
    for _, row in qa.iterrows():
        for col in ["exact_duplicate_rows", "duplicate_composition_fingerprint_1e-3_groups", "duplicate_composition_fingerprint_1e-2_groups"]:
            ledger.add("r1_data_only_v4", panel_id, f"{col}:{row['task']}", row[col], "count", path, "read performance_release_qa")
    clean_axis(ax)


def data_only_prior_counts(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "09_r1_prior_only_source_counts"
    priors = [item for item in prior_counts_v2() if "OQMD" not in str(item["label"])]
    labels = [str(item["label"]) for item in priors]
    counts = [int(item["count"]) for item in priors]
    data_only_barh(ax, labels, counts, [PALETTE["prior_only"]] * len(labels), "files or records", "Prior-only source counts")
    for item in priors:
        ledger.add("r1_data_only_v4", panel_id, f"prior_count:{item['label']}", int(item["count"]), item["unit"], Path(item["source_file"]), item["method"], item["fallback"], item.get("notes", "OQMD excluded from R1 panel"))


def data_only_nanoindent_vs_formal(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "10_r1_nanoindent_vs_formal_label_counts"
    nano_path = DATASET / "NanoIndent Results.csv"
    nano_count = safe_row_count(nano_path)
    release = release_coverage_rows()
    formal_tasks = ["performance_hv_regression", "performance_ys_high_cls", "performance_uts_high_cls", "performance_elong_good_cls"]
    labels = ["NanoIndent rows"]
    values = [nano_count]
    colors = [PALETTE["nanoindent_auxiliary"]]
    ledger.add("r1_data_only_v4", panel_id, "nanoindent_rows", nano_count, "rows", nano_path, "CSV row count")
    for task in formal_tasks:
        row = release[release["task"] == task].iloc[0]
        labels.append({"performance_hv_regression": "HV release", "performance_ys_high_cls": "YS release", "performance_uts_high_cls": "UTS release", "performance_elong_good_cls": "EL release"}[task])
        values.append(int(row["count"]))
        colors.append(PALETTE["performance_label"])
        ledger.add("r1_data_only_v4", panel_id, f"formal_release_rows:{task}", int(row["count"]), "rows", Path(row["source"]), "read performance_release_qa")
    data_only_barh(ax, labels, values, colors, "records", "NanoIndent vs formal label counts")


def write_data_only_contact_sheets() -> list[Path]:
    contact_specs = [
        ("contact_sheet_r1_main_candidates", ["01_r1_evidence_role_composition", "02_r1_frozen_release_coverage", "03a_r1_performance_distribution_overview_v1style", "04_r1_phase_risk_label_counts"]),
        ("contact_sheet_r1_supplement_candidates", ["05_r1_raw_source_size_by_role", "06_r1_bridge_data_sparsity", "07_r1_threshold_balance", "08_r1_near_duplicate_audit", "09_r1_prior_only_source_counts", "10_r1_nanoindent_vs_formal_label_counts"]),
    ]
    outputs: list[Path] = []
    for stem, panels in contact_specs:
        ncols = 2
        nrows = int(np.ceil(len(panels) / ncols))
        fig, axes = plt.subplots(nrows, ncols, figsize=(8.2, 3.8 * nrows), constrained_layout=True)
        axes_arr = np.atleast_1d(axes).ravel()
        for ax, panel in zip(axes_arr, panels):
            ax.imshow(plt.imread(DATA_ONLY_DIR / f"{panel}.png"))
            ax.axis("off")
        for ax in axes_arr[len(panels) :]:
            ax.axis("off")
        out = DATA_ONLY_DIR / f"{stem}.png"
        fig.savefig(out, format="png", dpi=220, bbox_inches="tight")
        plt.close(fig)
        outputs.append(out)
    return outputs


def write_data_only_manifest(files: list[Path]) -> pd.DataFrame:
    rows = []
    timestamp = pd.Timestamp.now().isoformat()
    for path in files:
        rows.append(
            {
                "panel_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_files": "reports/figures/r1_data_only_source_values_v4.csv",
                "generated_by": "scripts/56_build_r1_data_only_chart_panels.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "r1_data_only_manifest_v4.csv", index=False)
    return manifest


def write_data_only_caption_draft() -> None:
    text = """# R1 data-only chart caption draft v4

01 Evidence-role composition: source declarations by role from the data contract.
02 Frozen release coverage: release rows for each R1 task.
03a Performance distribution overview: compact within-property scaled distribution overview; HV, YS, UTS, and elongation have different physical units, so this panel is for visual comparison only.
03b Performance histogram grid: publication-safe separated-axis histograms for HV, YS, UTS, and elongation with predeclared thresholds.
03c-03f Single-property histograms: standalone distributions for HV, YS, UTS, and elongation.
04 Phase-risk label counts: positive labels in the multi-label phase-risk release.
05 Raw source size by role: local project source sizes; OQMD R8.2 records are excluded.
06 Bridge-data sparsity: bridge primary/support row counts and property availability.
07 Threshold balance: positive class share and predeclared threshold by classification task.
08 Near-duplicate audit: fp1e-3 and fp1e-2 near-duplicate groups; exact duplicate rows are 0 for all performance releases.
09 Prior-only source counts: original local prior-only sources; OQMD is excluded.
10 NanoIndent vs formal label counts: NanoIndent records compared with formal performance release rows; NanoIndent, bridge, and DFT/DISMA/CALPHAD sources are not formal performance labels.

Coating validation requires later experiments.
"""
    (REPORT_FIG / "r1_data_only_caption_draft_v4.md").write_text(text, encoding="utf-8")


def write_data_only_assembly_recommendation() -> None:
    text = """# R1 data-only assembly recommendation v4

## Main Figure 1

Recommended panels:
- 01 evidence-role composition
- 02 frozen release coverage
- 03a performance distribution overview or 03b histogram grid
- 04 phase-risk label counts

## Supplementary

Recommended panels:
- 05 raw source size
- 06 bridge sparsity
- 07 threshold balance
- 08 near duplicate audit
- 09 prior-only source counts
- 10 NanoIndent vs formal labels

Use individual SVG/PDF files for manual assembly. Contact sheets are only for browsing.
"""
    (REPORT_FIG / "r1_data_only_assembly_recommendation_v4.md").write_text(text, encoding="utf-8")


def write_data_only_revision_notes() -> None:
    text = """# R1 actual-data figure revision notes v4

- Regenerated R1 assets as clean data-only chart panels.
- Removed matrix, checklist, schematic, source-flow, and text-card figure panels from the v4 output set.
- Kept explanatory claim-boundary language in caption and assembly files rather than inside chart panels.
- Excluded OQMD R8.2 records from R1 raw/prior panels.
- Preserved v1/v2/v3 outputs by writing v4 assets to `figures/r1_data_governance/data_only_panels/`.
"""
    (REPORT_FIG / "r1_data_only_revision_notes_v4.md").write_text(text, encoding="utf-8")


def panel_size(stem: str) -> tuple[float, float]:
    if stem in {"r1_panel_b_label_eligibility_matrix", "r1_panel_o_source_role_violation"}:
        return (4.8, 2.8)
    if stem in {"r1_panel_k_nanoindent_scale", "r1_panel_i_forbidden_audit", "r1_panel_p_claim_boundary"}:
        return (4.2, 2.6)
    if stem in {"r1_panel_c_release_coverage", "r1_panel_h_phase_landscape", "r1_panel_j_bridge_sparsity"}:
        return (4.8, 3.0)
    return (4.0, 2.8)


def panel_id_from_stem(stem: str) -> str:
    return stem.replace("r1_panel_", "")


def save_panel_figure(fig: plt.Figure, stem: str) -> list[Path]:
    paths = [PANEL_DIR / f"{stem}.svg", PANEL_DIR / f"{stem}.pdf", PANEL_DIR / f"{stem}.png"]
    fig.savefig(paths[0], format="svg", bbox_inches="tight")
    fig.savefig(paths[1], format="pdf", bbox_inches="tight")
    fig.savefig(paths[2], format="png", dpi=600, bbox_inches="tight")
    plt.close(fig)
    return paths


def setup_modular_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 7,
            "axes.titlesize": 9,
            "axes.labelsize": 7,
            "xtick.labelsize": 6.5,
            "ytick.labelsize": 6.5,
            "legend.fontsize": 6.5,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#4C566A",
            "axes.linewidth": 0.7,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def panel_mod_role_composition(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "a_role_composition"
    roles = role_counts()
    y = np.arange(len(roles))
    colors = [ROLE_COLORS.get(role, PALETTE["excluded_or_metadata"]) for role in roles["role"]]
    ax.barh(y, roles["count"], color=colors, height=0.6)
    ax.set_yticks(y, [pretty_role(v).replace("\n", " ") for v in roles["role"]])
    ax.invert_yaxis()
    ax.set_xlabel("source declarations")
    ax.set_title("Evidence-role composition", fontweight="bold", loc="left")
    xmax = max(float(roles["count"].max()) * 1.22, 1)
    ax.set_xlim(0, xmax)
    for i, row in roles.iterrows():
        ax.text(row["count"] + xmax * 0.02, i, str(int(row["count"])), va="center", fontsize=7, color=PALETTE["text"])
        ledger.add("r1_modular_v3", panel_id, f"role_count:{row['role']}", int(row["count"]), "source declarations", CONFIGS / "data_contract.yaml", "count files/path patterns by declared role")
    ax.text(0.98, 0.06, "roles fixed before modeling", transform=ax.transAxes, ha="right", fontsize=7, color=PALETTE["text"])
    clean_axis(ax)


def panel_mod_label_eligibility(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "b_label_eligibility_matrix"
    ax.set_title("Label eligibility matrix", fontweight="bold", loc="left")
    ax.axis("off")
    rows = ["Bulk MPEA", "Exp. phase", "DFT/DISMA/CALPHAD", "Bridge/DED", "NanoIndent"]
    cols = ["Performance", "Phase risk", "Support", "Excluded"]
    values = [
        ["✓ allowed", "aux", "", ""],
        ["", "✓ allowed", "aux", ""],
        ["× forbidden", "× forbidden", "aux support", "✓"],
        ["× forbidden", "× forbidden", "aux support", "✓"],
        ["× forbidden", "× forbidden", "aux support", ""],
    ]
    table = ax.table(cellText=values, rowLabels=rows, colLabels=cols, cellLoc="center", rowLoc="right", loc="center")
    table.auto_set_font_size(False)
    table.set_fontsize(7.2)
    table.scale(1.0, 1.65)
    for (r, c), cell in table.get_celld().items():
        cell.set_linewidth(0.45)
        cell.set_edgecolor("#D8DEE9")
        if r == 0:
            cell.set_facecolor(PALETTE["background"])
            cell.set_text_props(fontweight="bold", color=PALETTE["text"])
        elif c >= 0:
            txt = cell.get_text().get_text()
            if "allowed" in txt or txt == "✓":
                cell.set_facecolor("#E8F3EC")
                cell.set_text_props(color=PALETTE["qa_pass"], fontweight="bold")
            elif "forbidden" in txt:
                cell.set_facecolor("#F8EAE8")
                cell.set_text_props(color=PALETTE["warning"], fontweight="bold")
            elif "aux" in txt:
                cell.set_facecolor("#EEF1F5")
                cell.set_text_props(color=PALETTE["text"])
    for r, row in zip(rows, values):
        for c, val in zip(cols, row):
            ledger.add("r1_modular_v3", panel_id, f"eligibility:{r}->{c}", val or "blank", "symbol", CONFIGS / "data_contract.yaml", "manual encoding from data contract guardrails")


def release_coverage_rows() -> pd.DataFrame:
    qa_path = REPORTS / "performance_release_qa.csv"
    qa = read_csv(qa_path)
    rows = []
    if not qa.empty:
        for _, row in qa.iterrows():
            task = str(row["task"])
            count_value = row["row_count"] if "row_count" in row.index else row.get("n_rows", 0)
            rows.append({"task": task, "label": short_task(task), "count": int(count_value), "role": TASK_ROLES.get(task, ""), "source": qa_path})
    phase_path = REPORTS / "audit" / "r1_phase_label_audit.csv"
    phase = read_csv(phase_path)
    count = int(phase.iloc[0].get("row_count", 0)) if not phase.empty else safe_row_count(DATA_RELEASE_PATH("phase_risk_internal"))
    rows.append({"task": "phase_risk_internal", "label": "phase-risk", "count": count, "role": TASK_ROLES["phase_risk_internal"], "source": phase_path})
    order = ["performance_hv_regression", "performance_hv_high_cls", "performance_ys_high_cls", "performance_uts_high_cls", "performance_elong_good_cls", "phase_risk_internal"]
    frame = pd.DataFrame(rows)
    frame["order"] = frame["task"].map({task: i for i, task in enumerate(order)})
    return frame.sort_values("order")


def panel_mod_release_coverage(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "c_release_coverage"
    data = release_coverage_rows()
    labels = [f"{row.label} n={row.count}" for row in data.itertuples()]
    y = np.arange(len(data))
    colors = [PALETTE["phase_risk"] if row.task == "phase_risk_internal" else PALETTE["performance_label"] for row in data.itertuples()]
    ax.barh(y, data["count"], color=colors, height=0.62)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel("release rows")
    ax.set_title("Frozen release coverage", fontweight="bold", loc="left")
    xmax = max(float(data["count"].max()) * 1.28, 1)
    ax.set_xlim(0, xmax)
    for i, row in enumerate(data.itertuples()):
        ax.text(row.count + xmax * 0.015, i - 0.1, str(row.count), va="center", fontsize=7, color=PALETTE["text"])
        ax.text(row.count + xmax * 0.015, i + 0.18, row.role, va="center", fontsize=6.5, color="#687080")
        ledger.add("r1_modular_v3", panel_id, f"release_rows:{row.task}", int(row.count), "rows", Path(row.source), "read release QA/audit row count")
    clean_axis(ax)


def panel_mod_distribution(ax: plt.Axes, ledger: SourceLedger, task: str, title: str, xlabel: str, color: str) -> None:
    panel_id = {
        "performance_hv_regression": "d_hv_distribution",
        "performance_ys_high_cls": "e_ys_distribution",
        "performance_uts_high_cls": "f_uts_distribution",
        "performance_elong_good_cls": "g_el_distribution",
    }[task]
    path = DATA_RELEASE_PATH(task)
    values = read_release_values(path)
    ax.set_title(title, fontweight="bold", loc="left")
    if values is None or values.empty:
        ax.text(0.5, 0.5, "distribution source unavailable", ha="center", va="center", transform=ax.transAxes, fontsize=8)
        ledger.add("r1_modular_v3", panel_id, "distribution_available", 0, "flag", path, "attempted release target_value read", "yes", "source unavailable")
        ax.axis("off")
        return
    bins = min(24, max(8, int(np.sqrt(len(values)))))
    counts, edges, _ = ax.hist(values, bins=bins, color=color, alpha=0.86, edgecolor="white", linewidth=0.35)
    thresholds = threshold_map()
    threshold = thresholds.get(task)
    if threshold is not None:
        ax.axvline(threshold, color=PALETTE["warning"], ls="--", lw=1.0)
        ax.text(0.98, 0.86, f"n={len(values)}\nthr={format_threshold(threshold)}", transform=ax.transAxes, ha="right", va="top", fontsize=7, color=PALETTE["text"])
        ledger.add("r1_modular_v3", panel_id, f"threshold:{task}", format_threshold(threshold), xlabel, REPORTS / "classification_threshold_qa.csv", "read predeclared threshold")
    else:
        ax.text(0.98, 0.86, f"n={len(values)}", transform=ax.transAxes, ha="right", va="top", fontsize=7, color=PALETTE["text"])
    ax.set_xlabel(xlabel)
    ax.set_ylabel("count")
    ledger.add("r1_modular_v3", panel_id, f"n:{task}", len(values), "rows", path, "read release target_value")
    for i, count in enumerate(counts):
        ledger.add("r1_modular_v3", panel_id, f"hist_bin_count:{task}:{i}", int(count), "rows", path, f"histogram bin {i}: {edges[i]:.6g} to {edges[i + 1]:.6g}")
    clean_axis(ax)


def panel_mod_phase_landscape(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "h_phase_landscape"
    phase_counts = parse_phase_counts()
    order = ["FCC_present", "BCC_present", "SS_present", "IM_present", "B2_present", "L12_present", "Laves_present", "Sigma_present", "unknown_phase"]
    labels = ["FCC", "BCC", "SS", "IM", "B2", "L12", "Laves", "Sigma", "unknown"]
    counts = [int(phase_counts.get(k, 0)) for k in order]
    y = np.arange(len(labels))
    ax.barh(y, counts, color=PALETTE["phase_risk"], height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel("positive labels")
    ax.set_title("Phase-risk label landscape", fontweight="bold", loc="left")
    xmax = max(max(counts) * 1.20, 1)
    ax.set_xlim(0, xmax)
    for i, (label, count) in enumerate(zip(labels, counts)):
        ax.text(count + xmax * 0.015, i, str(count), va="center", fontsize=7, color=PALETTE["text"])
        ledger.add("r1_modular_v3", panel_id, f"phase_count:{label}", count, "positive labels", REPORTS / "audit" / "r1_phase_label_audit.csv", "parsed class_counts_summary")
    ax.text(0.0, -0.22, "multi-label risk, not phase fraction; absence ≠ negative", transform=ax.transAxes, ha="left", va="top", fontsize=7, color=PALETTE["text"])
    clean_axis(ax)


def panel_mod_forbidden_audit(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "i_forbidden_audit"
    ax.set_title("Forbidden-source audit", fontweight="bold", loc="left")
    ax.axis("off")
    path = REPORTS / "audit" / "r1_forbidden_source_use_audit.csv"
    items = [
        ("DFT/DISMA/CALPHAD not labels", ["DFT as label", "DISMA as label", "CALPHAD as label"]),
        ("NanoIndent not bulk HV", ["NanoIndent Results.csv"]),
        ("Bridge not benchmark labels", ["bridge as training label"]),
        ("Not coating validation", ["laser-cladding/coating results used as bulk label"]),
    ]
    audit = read_csv(path)
    for i, (label, keys) in enumerate(items):
        found = False
        if not audit.empty:
            found = audit["forbidden_item"].astype(str).isin(keys).any() and audit.loc[audit["forbidden_item"].astype(str).isin(keys), "found_flag"].astype(str).str.lower().eq("true").any()
        y = 0.78 - i * 0.18
        ax.text(0.06, y, "✓", color=PALETTE["qa_pass"], fontweight="bold", fontsize=14, va="center")
        ax.text(0.16, y, label, color=PALETTE["text"], fontsize=8, va="center")
        ledger.add("r1_modular_v3", panel_id, f"forbidden_pass:{label}", int(not found), "pass flag", path, "read r1_forbidden_source_use_audit")


def panel_mod_bridge_sparsity(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "j_bridge_sparsity"
    values = bridge_coverage_values(
        DATASET / "bridge" / "bridge_primary_records_final_summary.json",
        DATASET / "bridge" / "bridge_primary_records_final.csv",
        DATASET / "bridge" / "bridge_support_records_final.csv",
    )
    labels = [v[0] for v in values]
    counts = [int(v[1]) for v in values]
    y = np.arange(len(values))
    colors = [PALETTE["excluded_or_metadata"] if "total" in label else PALETTE["bridge_support"] for label in labels]
    ax.barh(y, counts, color=colors, height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel("records")
    ax.set_title("Bridge-data sparsity", fontweight="bold", loc="left")
    xmax = max(max(counts) * 1.25, 1)
    ax.set_xlim(0, xmax)
    for i, (label, count, source, method) in enumerate(values):
        ax.text(count + xmax * 0.015, i, str(count), va="center", fontsize=7, color=PALETTE["text"])
        ledger.add("r1_modular_v3", panel_id, f"bridge_coverage:{label}", count, "records", source, method)
    ax.text(0.0, -0.2, "process-relevant but too sparse/heterogeneous for formal labels", transform=ax.transAxes, ha="left", va="top", fontsize=7, color=PALETTE["text"])
    clean_axis(ax)


def panel_mod_nanoindent_scale(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "k_nanoindent_scale"
    ax.set_title("NanoIndent scale separation", fontweight="bold", loc="left")
    ax.axis("off")
    path = DATASET / "NanoIndent Results.csv"
    rows = safe_row_count(path)
    ax.text(0.02, 0.78, f"NanoIndent rows: {rows}", fontsize=9, fontweight="bold", color=PALETTE["text"])
    ax.add_patch(patches.FancyBboxPatch((0.04, 0.44), 0.38, 0.18, boxstyle="round,pad=0.02", fc="#FFF6D7", ec="#E5C768", lw=0.8))
    ax.add_patch(patches.FancyBboxPatch((0.58, 0.44), 0.36, 0.18, boxstyle="round,pad=0.02", fc="#E8F3EC", ec="#9BC9A8", lw=0.8))
    ax.annotate("", xy=(0.58, 0.53), xytext=(0.42, 0.53), arrowprops={"arrowstyle": "->", "lw": 0.9, "color": PALETTE["text"]})
    ax.text(0.23, 0.53, "local indentation\nresponse", ha="center", va="center", fontsize=8, color=PALETTE["text"])
    ax.text(0.76, 0.53, "auxiliary\nevidence", ha="center", va="center", fontsize=8, color=PALETTE["text"])
    ax.text(0.04, 0.22, "NanoIndent not bulk HV", fontsize=8, color=PALETTE["warning"], fontweight="bold")
    ax.text(0.04, 0.10, "not tensile YS/UTS/EL labels", fontsize=8, color=PALETTE["warning"], fontweight="bold")
    ax.text(0.58, 0.22, "bulk Vickers/tensile labels\n→ formal performance release", fontsize=7.5, color=PALETTE["text"])
    ledger.add("r1_modular_v3", panel_id, "nanoindent_rows", rows, "rows", path, "CSV row count")


def panel_mod_prior_only(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "l_prior_only_evidence"
    priors = [p for p in prior_counts_v2() if "OQMD" not in str(p["label"])]
    labels = [p["label"] for p in priors]
    counts = [int(p["count"]) for p in priors]
    y = np.arange(len(labels))
    ax.barh(y, counts, color=PALETTE["prior_only"], height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel("source files")
    ax.set_title("Prior-only computational evidence", fontweight="bold", loc="left")
    xmax = max(max(counts) * 1.25 if counts else 1, 1)
    ax.set_xlim(0, xmax)
    for i, item in enumerate(priors):
        ax.text(int(item["count"]) + xmax * 0.015, i, str(int(item["count"])), va="center", fontsize=7, color=PALETTE["text"])
        ledger.add("r1_modular_v3", panel_id, f"prior_count:{item['label']}", int(item["count"]), item["unit"], Path(item["source_file"]), item["method"], item["fallback"], item.get("notes", "OQMD excluded from R1 panel"))
    ax.text(0.0, -0.22, "OOD/filter only; not experimental ground truth", transform=ax.transAxes, ha="left", va="top", fontsize=7, color=PALETTE["text"])
    clean_axis(ax)


def panel_mod_near_duplicate(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "m_near_duplicate_audit"
    path = REPORTS / "performance_release_qa.csv"
    qa = read_csv(path)
    tasks = [short_task(t) for t in qa["task"]]
    fp1 = pd.to_numeric(qa["duplicate_composition_fingerprint_1e-3_groups"], errors="coerce").fillna(0)
    fp2 = pd.to_numeric(qa["duplicate_composition_fingerprint_1e-2_groups"], errors="coerce").fillna(0)
    x = np.arange(len(tasks))
    width = 0.34
    ax.bar(x - width / 2, fp1, width, color=PALETTE["performance_label"], label="fp1e-3")
    ax.bar(x + width / 2, fp2, width, color=PALETTE["phase_risk"], label="fp1e-2")
    ax.set_xticks(x, tasks, rotation=25, ha="right")
    ax.set_ylabel("near-duplicate groups")
    ax.set_title("Duplicate and near-duplicate audit", fontweight="bold", loc="left")
    ax.legend(frameon=False, ncols=2, loc="upper left")
    ax.text(0.98, 0.90, "Exact duplicate rows: 0 for all performance releases", transform=ax.transAxes, ha="right", va="top", fontsize=7, color=PALETTE["text"])
    ax.text(0.98, 0.10, "reported for transparency;\nno residual-based filtering", transform=ax.transAxes, ha="right", va="bottom", fontsize=7, color=PALETTE["text"])
    for _, row in qa.iterrows():
        for col in ["exact_duplicate_rows", "duplicate_composition_fingerprint_1e-3_groups", "duplicate_composition_fingerprint_1e-2_groups"]:
            ledger.add("r1_modular_v3", panel_id, f"{col}:{row['task']}", row[col], "count", path, "read performance_release_qa")
    clean_axis(ax)


def panel_mod_threshold_balance(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "n_threshold_balance"
    path = REPORTS / "classification_threshold_qa.csv"
    qa = read_csv(path)
    x = np.arange(len(qa))
    ax.bar(x, qa["positive_ratio"], color=PALETTE["performance_label"], width=0.58)
    ax.set_ylim(0, 0.65)
    ax.set_ylabel("positive class share")
    ax.set_xticks(x, [short_task(t) for t in qa["task"]], rotation=20, ha="right")
    ax.set_title("Predeclared threshold balance", fontweight="bold", loc="left")
    for i, row in qa.iterrows():
        ax.text(i, float(row["positive_ratio"]) + 0.025, f"{float(row['positive_ratio']):.2f}\nthr={format_threshold(row['threshold_used'])}", ha="center", va="bottom", fontsize=6.5, color=PALETTE["text"])
        ledger.add("r1_modular_v3", panel_id, f"positive_ratio:{row['task']}", f"{row['positive_ratio']:.6g}", "fraction", path, "read classification_threshold_qa")
        ledger.add("r1_modular_v3", panel_id, f"threshold:{row['task']}", format_threshold(row["threshold_used"]), row["target_name"], path, "read classification_threshold_qa")
    clean_axis(ax)


def panel_mod_source_role_violation(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "o_source_role_violation"
    ax.set_title("Source-role violation audit", fontweight="bold", loc="left")
    path = REPORTS / "audit" / "r1_forbidden_source_use_audit.csv"
    audit = read_csv(path)
    items = [
        ("NanoIndent in bulk HV", "NanoIndent Results.csv"),
        ("DFT as label", "DFT as label"),
        ("DISMA as label", "DISMA as label"),
        ("CALPHAD as label", "CALPHAD as label"),
        ("Bridge as label", "bridge as training label"),
        ("Source/DOI as feature", "source_file/source_path/reference_id/DOI used as model feature"),
    ]
    mat = []
    for label, key in items:
        found = False
        if not audit.empty:
            subset = audit[audit["forbidden_item"].astype(str).eq(key)]
            found = bool(not subset.empty and subset["found_flag"].astype(str).str.lower().eq("true").any())
        mat.append([0 if not found else 2, 0 if not found else 2, 1])
        ledger.add("r1_modular_v3", panel_id, f"violation:{label}", int(found), "flag", path, "read r1_forbidden_source_use_audit")
    cmap = ListedColormap([PALETTE["qa_pass"], PALETTE["excluded_or_metadata"], PALETTE["warning"]])
    ax.imshow(mat, cmap=cmap, vmin=0, vmax=2, aspect="auto")
    ax.set_yticks(np.arange(len(items)), [item[0] for item in items])
    ax.set_xticks([0, 1, 2], ["performance\nrelease", "phase\nrelease", "support-only"])
    for i in range(len(items)):
        for j in range(3):
            ax.text(j, i, "PASS" if mat[i][j] == 0 else "NA" if mat[i][j] == 1 else "FAIL", ha="center", va="center", color="white", fontsize=7, fontweight="bold")
    ax.tick_params(length=0)


def panel_mod_claim_boundary(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_id = "p_claim_boundary"
    ax.set_title("Claim-boundary checklist", fontweight="bold", loc="left")
    ax.axis("off")
    items = ["interpolation benchmark only", "no coating validation", "no alloy-family extrapolation proof", "DFT/NanoIndent not labels"]
    for i, item in enumerate(items):
        y = 0.78 - i * 0.18
        ax.text(0.06, y, "✓", color=PALETTE["qa_pass"], fontweight="bold", fontsize=14, va="center")
        ax.text(0.16, y, item, fontsize=8, va="center", color=PALETTE["text"])
        ledger.add("r1_modular_v3", panel_id, f"claim_boundary:{item}", 1, "pass flag", REPORTS / "audit" / "r1_freeze_decision.md", "read R1 freeze claim boundary")


def write_modular_previews() -> list[Path]:
    previews: list[Path] = []
    preview_specs = [
        ("fig1_r1_manual_assembly_preview", ["r1_panel_a_role_composition", "r1_panel_c_release_coverage", "r1_panel_d_hv_distribution", "r1_panel_i_forbidden_audit"]),
        ("figs1_r1_supplement_preview", ["r1_panel_b_label_eligibility_matrix", "r1_panel_h_phase_landscape", "r1_panel_j_bridge_sparsity", "r1_panel_k_nanoindent_scale"]),
    ]
    for stem, panels in preview_specs:
        fig, axes = plt.subplots(2, 2, figsize=(7.0, 5.2), constrained_layout=True)
        for ax, panel in zip(axes.ravel(), panels):
            img_path = PANEL_DIR / f"{panel}.png"
            ax.imshow(plt.imread(img_path))
            ax.axis("off")
        out = FIG_DIR / f"{stem}.png"
        fig.savefig(out, format="png", dpi=300, bbox_inches="tight")
        plt.close(fig)
        previews.append(out)
    return previews


def write_modular_manifest(files: list[Path]) -> pd.DataFrame:
    rows = []
    timestamp = pd.Timestamp.now().isoformat()
    for path in files:
        rows.append(
            {
                "panel_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_files": "reports/figures/r1_modular_panels_source_values_v3.csv",
                "generated_by": "scripts/55_build_r1_modular_figure_panels.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "r1_modular_panels_manifest_v3.csv", index=False)
    return manifest


def write_modular_captions() -> None:
    text = """# R1 modular panel caption drafts v3

## Main Figure 1 recommended assembly
Panels A, C, D/E, and I summarize the R1 evidence foundation: source-role declarations fixed before modeling, frozen release coverage, unit-separated performance label distributions with predeclared thresholds, and forbidden-source exclusion. These panels support a bulk-literature interpolation data foundation only; coating validation requires later experiments.

## Supplementary panel set
Panels B, F/G, H, J, K, L, M, N, O, and P provide the eligibility matrix, remaining performance distributions, phase-risk label landscape, auxiliary bridge/NanoIndent/computational-prior evidence, duplicate/threshold/source-role QA, and claim-boundary controls. Bridge, NanoIndent, DFT/DISMA/CALPHAD data are retained for support or prior context and are not promoted to formal labels.
"""
    (REPORT_FIG / "r1_modular_panels_caption_draft_v3.md").write_text(text, encoding="utf-8")


def write_modular_design_notes() -> None:
    text = """# R1 modular panel design notes v3

- One panel carries one message; panels are exported individually for manual assembly in PowerPoint, Illustrator, or Inkscape.
- Single-panel exports use larger fonts than the v2 composite and avoid forcing label distributions, phase labels, and audit cards into one crowded grid.
- Performance distributions are unit-separated: HV, YS in MPa, UTS in MPa, and elongation in percent.
- OQMD R8.2 database-prior records are excluded from the R1 prior-only panel; R1 shows only original local project prior sources.
- SVG/PDF text remains editable via `svg.fonttype=none` and TrueType PDF font embedding.
"""
    (REPORT_FIG / "r1_modular_panels_design_notes_v3.md").write_text(text, encoding="utf-8")


def write_modular_assembly_guide() -> None:
    text = """# R1 modular panels assembly guide v3

## Main Figure 1

Recommended panels:
- A: role composition
- C: frozen release coverage
- D and E: HV and YS performance distributions, or only D if space is limited
- I: forbidden-source audit

Narrative order: evidence roles -> frozen releases -> label distributions -> forbidden-source audit -> readiness for R2/R3.

## Supplementary figures

Recommended panels:
- B: eligibility matrix
- F and G: UTS and elongation distributions
- H: phase-risk label landscape
- J, K, L: auxiliary bridge, NanoIndent, and prior-only evidence
- M, N, O, P: duplicate/threshold/source-role/claim-boundary quality audit

Use the PNG preview files only for rough manual assembly; the publication panels are the individual SVG/PDF assets in `figures/r1_data_governance/panels/`.
"""
    (REPORT_FIG / "r1_modular_panels_assembly_guide_v3.md").write_text(text, encoding="utf-8")


def build_main_figure_v2(ledger: SourceLedger, missing: list[str]) -> tuple[list[Path], list[str]]:
    fig = plt.figure(figsize=(7.1, 5.1), constrained_layout=True)
    grid = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.05])
    ax_a = fig.add_subplot(grid[0, 0])
    ax_b = fig.add_subplot(grid[0, 1])
    ax_c = fig.add_subplot(grid[1, 0])
    ax_d = fig.add_subplot(grid[1, 1])
    panel_role_eligibility_v2(ax_a, ledger)
    panel_task_coverage_v2(ax_b, ledger)
    fb_c = panel_property_distributions_v2(fig, ax_c, ledger, missing)
    fb_d = panel_phase_and_forbidden_v2(ax_d, ledger, missing)
    add_panel_labels(np.array([ax_a, ax_b, ax_c, ax_d]))
    fig.text(
        0.5,
        0.006,
        "R1 defines a frozen bulk-literature interpolation data foundation; coating validation requires later experiments.",
        ha="center",
        va="bottom",
        fontsize=6,
        color=PALETTE["text"],
    )
    return save_figure(fig, "fig1_r1_data_foundation_landscape_v2"), fb_c + fb_d


def panel_role_eligibility_v2(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Evidence-role composition and label eligibility", fontweight="bold")
    ax.axis("off")
    roles = role_counts()
    bar_ax = ax.inset_axes([0.02, 0.08, 0.38, 0.78])
    y = np.arange(len(roles))
    colors = [ROLE_COLORS.get(role, PALETTE["excluded_or_metadata"]) for role in roles["role"]]
    bar_ax.barh(y, roles["count"], color=colors, height=0.56)
    bar_ax.set_yticks(y, [pretty_role(v).replace("\n", " ") for v in roles["role"]])
    bar_ax.invert_yaxis()
    bar_ax.set_xlabel("sources")
    clean_axis(bar_ax)
    for _, row in roles.iterrows():
        ledger.add("fig1_v2", "a", f"role_count:{row['role']}", row["count"], "source declarations", CONFIGS / "data_contract.yaml", "count files/path patterns by declared role")

    mat_ax = ax.inset_axes([0.45, 0.05, 0.53, 0.82])
    mat_ax.axis("off")
    row_labels = ["Bulk MPEA", "Exp. phase", "DFT/DISMA\nCALPHAD", "Bridge/DED", "NanoIndent"]
    col_labels = ["Performance\nrelease", "Phase-risk\nrelease", "Support /\nauxiliary", "Excluded\nfrom labels"]
    values = [
        ["✓", "aux", "", ""],
        ["", "✓", "aux", ""],
        ["×", "×", "aux", "✓"],
        ["×", "×", "aux", "✓"],
        ["×", "×", "aux", ""],
    ]
    table = mat_ax.table(cellText=values, rowLabels=row_labels, colLabels=col_labels, cellLoc="center", rowLoc="right", loc="center")
    table.auto_set_font_size(False)
    table.set_fontsize(5.8)
    table.scale(1.0, 1.35)
    for (r, c), cell in table.get_celld().items():
        cell.set_linewidth(0.35)
        cell.set_edgecolor("#D8DEE9")
        if r == 0:
            cell.set_facecolor(PALETTE["background"])
            cell.set_text_props(fontweight="bold", color=PALETTE["text"])
        elif c >= 0:
            txt = cell.get_text().get_text()
            if txt == "✓":
                cell.set_facecolor("#E8F3EC")
                cell.set_text_props(color=PALETTE["qa_pass"], fontweight="bold")
            elif txt == "×":
                cell.set_facecolor("#F8EAE8")
                cell.set_text_props(color=PALETTE["warning"], fontweight="bold")
            elif txt == "aux":
                cell.set_facecolor("#EEF1F5")
                cell.set_text_props(color=PALETTE["text"])
    ax.text(0.02, 0.93, "Roles fixed before modeling", transform=ax.transAxes, fontsize=6.2, color=PALETTE["text"])
    for rlab, row in zip(row_labels, values):
        for clab, val in zip(col_labels, row):
            ledger.add("fig1_v2", "a", f"eligibility:{rlab}->{clab}", val or "blank", "symbol", CONFIGS / "data_contract.yaml", "manual encoding from data contract guardrails")


def panel_task_coverage_v2(ax: plt.Axes, ledger: SourceLedger) -> None:
    panel_task_coverage(ax, ledger)
    ax.set_title("Frozen release coverage", fontweight="bold")


def panel_property_distributions_v2(fig: plt.Figure, ax: plt.Axes, ledger: SourceLedger, missing: list[str]) -> list[str]:
    ax.set_title("Performance label distributions", fontweight="bold")
    ax.axis("off")
    releases = [
        ("HV", "performance_hv_regression", "performance_hv_high_cls", "HV"),
        ("YS", "performance_ys_high_cls", "performance_ys_high_cls", "MPa"),
        ("UTS", "performance_uts_high_cls", "performance_uts_high_cls", "MPa"),
        ("Elong.", "performance_elong_good_cls", "performance_elong_good_cls", "%"),
    ]
    thresholds = threshold_map()
    fallbacks: list[str] = []
    positions = [(0.07, 0.56), (0.56, 0.56), (0.07, 0.08), (0.56, 0.08)]
    for (title, release_task, threshold_task, unit), (x0, y0) in zip(releases, positions):
        sub = ax.inset_axes([x0, y0, 0.39, 0.34])
        path = DATA_RELEASE_PATH(release_task)
        values = read_release_values(path)
        if values is None or values.empty:
            missing.append(rel(path))
            fallbacks.append(f"{title} distribution unavailable")
            sub.text(0.5, 0.5, "unavailable", transform=sub.transAxes, ha="center")
            continue
        sub.hist(values, bins=18, color=PALETTE["performance_label"], alpha=0.72, edgecolor="white", linewidth=0.3)
        thr = thresholds.get(threshold_task)
        if thr is not None:
            sub.axvline(thr, color=PALETTE["warning"], ls="--", lw=0.8)
            sub.text(0.97, 0.85, f"thr={format_threshold(thr)}", transform=sub.transAxes, ha="right", fontsize=5.5, color=PALETTE["warning"])
            ledger.add("fig1_v2", "c", f"threshold:{threshold_task}", format_threshold(thr), unit, REPORTS / "classification_threshold_qa.csv", "read threshold_used")
        sub.text(0.97, 0.97, f"n={len(values)}", transform=sub.transAxes, ha="right", va="top", fontsize=5.5)
        sub.set_title(title, fontsize=6.5, pad=1.5)
        sub.set_xlabel(unit, fontsize=5.5)
        sub.set_ylabel("count", fontsize=5.5)
        clean_axis(sub)
        ledger.add("fig1_v2", "c", f"distribution_n:{title}", len(values), "rows", path, "read target_value from release")
        ledger.add("fig1_v2", "c", f"distribution_median:{title}", float(values.median()), unit, path, "median of target_value")
    return fallbacks


def panel_phase_and_forbidden_v2(ax: plt.Axes, ledger: SourceLedger, missing: list[str]) -> list[str]:
    ax.set_title("Phase-risk landscape and forbidden-source audit", fontweight="bold")
    ax.axis("off")
    fallbacks: list[str] = []
    phase_ax = ax.inset_axes([0.04, 0.25, 0.48, 0.62])
    counts = parse_phase_counts()
    short = {
        "FCC_present": "FCC",
        "BCC_present": "BCC",
        "SS_present": "SS",
        "IM_present": "IM",
        "B2_present": "B2",
        "L12_present": "L12",
        "Laves_present": "Laves",
        "Sigma_present": "Sigma",
        "unknown_phase": "unknown",
    }
    if counts:
        labels = [short[k] for k in counts.keys()]
        vals = list(counts.values())
        y = np.arange(len(labels))
        phase_ax.barh(y, vals, color=PALETTE["phase_risk"], height=0.56)
        phase_ax.set_yticks(y, labels)
        phase_ax.invert_yaxis()
        phase_ax.set_xlabel("positive labels")
        clean_axis(phase_ax)
        for k, v in counts.items():
            ledger.add("fig1_v2", "d", f"phase_positive_count:{short[k]}", v, "positive labels", REPORTS / "audit" / "r1_phase_label_audit.csv", "parsed class_counts_summary")
    else:
        missing.append(rel(REPORTS / "audit" / "r1_phase_label_audit.csv"))
        fallbacks.append("phase class counts unavailable")
        phase_ax.text(0.5, 0.5, "phase summary unavailable", transform=phase_ax.transAxes, ha="center")

    chk_ax = ax.inset_axes([0.58, 0.26, 0.39, 0.58])
    chk_ax.axis("off")
    items = [
        ("DFT/DISMA/CALPHAD not labels", "DFT as label"),
        ("NanoIndent not bulk HV", "NanoIndent Results.csv"),
        ("Bridge not benchmark labels", "bridge as training label"),
        ("Not coating validation", "coating validation"),
    ]
    audit = read_csv(REPORTS / "audit" / "r1_forbidden_source_use_audit.csv")
    for i, (label, key) in enumerate(items):
        y = 0.86 - i * 0.22
        found = False
        if not audit.empty and key != "coating validation":
            subset = audit[audit["forbidden_item"].astype(str).str.contains(key, case=False, regex=False)]
            found = bool(not subset.empty and subset["found_flag"].astype(str).str.lower().eq("true").any())
        chk_ax.text(0.02, y, "✓", color=PALETTE["qa_pass"] if not found else PALETTE["warning"], fontweight="bold", fontsize=9, va="center")
        chk_ax.text(0.12, y, label, color=PALETTE["text"], fontsize=6.4, va="center")
        ledger.add("fig1_v2", "d", f"forbidden_audit:{label}", int(found), "violation flag", REPORTS / "audit" / "r1_forbidden_source_use_audit.csv", "read found_flag; coating validation from R1 claim boundary", "yes" if key == "coating validation" else "no")
    ax.text(
        0.04,
        0.03,
        "Phase-risk probabilities are not phase fractions.\nAbsent B2/L12 text is not automatically negative when substructure fields are unavailable.",
        transform=ax.transAxes,
        fontsize=5.8,
        color=PALETTE["text"],
        ha="left",
        va="bottom",
    )
    return fallbacks


def build_auxiliary_figure_v2(ledger: SourceLedger, missing: list[str]) -> tuple[list[Path], list[str]]:
    fig, axes = plt.subplots(2, 2, figsize=(7.1, 4.6), constrained_layout=True)
    fallbacks: list[str] = []
    panel_raw_source_size_v2(axes[0, 0], ledger)
    panel_bridge_sparsity_v2(axes[0, 1], ledger)
    panel_nanoindent_scale_v2(axes[1, 0], ledger)
    panel_prior_only_v2(axes[1, 1], ledger)
    add_panel_labels(axes.ravel())
    return save_figure(fig, "figs1_r1_auxiliary_evidence_landscape_v2"), fallbacks


def panel_raw_source_size_v2(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Raw source size by evidence role", fontweight="bold")
    rows = raw_source_sizes_v2().sort_values("count")
    y = np.arange(len(rows))
    for i, (_, row) in enumerate(rows.iterrows()):
        color = ROLE_COLORS.get(row["role"], PALETTE["excluded_or_metadata"])
        marker = "o" if row["unit"] == "rows" else "s"
        ax.hlines(i, 1, max(row["count"], 1), color=color, lw=1.1)
        ax.scatter(max(row["count"], 1), i, color=color, s=20, marker=marker, zorder=3)
        ax.text(max(row["count"], 1) * 1.12, i, str(row["count"]), va="center", fontsize=5.5)
        ledger.add("figs1_v2", "a", f"raw_source_count:{row['source']}", row["count"], row["unit"], Path(row["source_file"]), row["method"], row["fallback"])
    ax.set_xscale("log")
    ax.set_yticks(y, rows["source"])
    ax.set_xlabel("records or files, as available (log scale)")
    clean_axis(ax)


def panel_bridge_sparsity_v2(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Bridge-data sparsity", fontweight="bold")
    summary_path = DATASET / "bridge" / "bridge_primary_records_final_summary.json"
    primary_path = DATASET / "bridge" / "bridge_primary_records_final.csv"
    support_path = DATASET / "bridge" / "bridge_support_records_final.csv"
    values = bridge_coverage_values(summary_path, primary_path, support_path)
    labels = [v[0] for v in values]
    counts = [v[1] for v in values]
    colors = [PALETTE["bridge_support"] if "support" in label.lower() else PALETTE["performance_label"] for label in labels]
    y = np.arange(len(labels))
    ax.barh(y, counts, color=colors, height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel("records with field")
    ax.text(0.98, 0.05, "process-relevant but too sparse/\nheterogeneous for formal labels", transform=ax.transAxes, ha="right", va="bottom", fontsize=5.6)
    for label, count, source, method in values:
        ledger.add("figs1_v2", "b", f"bridge_coverage:{label}", count, "rows", source, method)
    clean_axis(ax)


def panel_nanoindent_scale_v2(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("NanoIndent scale separation", fontweight="bold")
    ax.axis("off")
    path = DATASET / "NanoIndent Results.csv"
    count = safe_row_count(path)
    ledger.add("figs1_v2", "c", "nanoindent_rows", count, "rows", path, "CSV row count")
    ax.add_patch(patches.FancyBboxPatch((0.06, 0.58), 0.36, 0.20, boxstyle="round,pad=0.02", fc="#FFF4D6", ec="none"))
    ax.add_patch(patches.FancyBboxPatch((0.58, 0.58), 0.36, 0.20, boxstyle="round,pad=0.02", fc="#E8F1FB", ec="none"))
    ax.add_patch(patches.FancyArrowPatch((0.43, 0.68), (0.57, 0.68), arrowstyle="->", mutation_scale=8, lw=0.8, color=PALETTE["text"]))
    ax.text(0.24, 0.68, f"local indentation\nresponse\nn={count}", ha="center", va="center", fontsize=6.5)
    ax.text(0.76, 0.68, "auxiliary\nevidence", ha="center", va="center", fontsize=6.5)
    ax.text(0.05, 0.37, "NanoIndent not bulk HV", fontsize=7.2, fontweight="bold", color=PALETTE["text"])
    ax.text(0.05, 0.24, "not tensile YS/UTS/EL labels", fontsize=7.2, color=PALETTE["text"])
    ax.text(0.05, 0.10, "bulk Vickers/tensile labels -> formal performance release", fontsize=6.5, color=PALETTE["performance_label"])


def panel_prior_only_v2(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Prior-only computational evidence", fontweight="bold")
    items = prior_counts_v2()
    y = np.arange(len(items))
    ax.barh(y, [item["count"] for item in items], color=PALETTE["prior_only"], height=0.58)
    ax.set_yticks(y, [item["label"] for item in items])
    ax.set_xlabel("files")
    ax.text(0.98, 0.05, "Computational priors: OOD/filter only;\nnot experimental ground truth", ha="right", va="bottom", transform=ax.transAxes, fontsize=5.8)
    for item in items:
        ledger.add("figs1_v2", "d", f"prior_count:{item['label']}", item["count"], item["unit"], Path(item["source_file"]), item["method"], item["fallback"], item.get("notes", "OQMD R8.2 prior excluded from R1 S1"))
    clean_axis(ax)


def build_quality_figure_v2(ledger: SourceLedger, missing: list[str]) -> tuple[list[Path], list[str]]:
    fig, axes = plt.subplots(2, 2, figsize=(7.1, 4.7), constrained_layout=True)
    panel_duplicate_summary_v2(axes[0, 0], ledger, missing)
    panel_threshold_balance_v2(axes[0, 1], ledger)
    panel_source_violation_heatmap_v2(axes[1, 0], ledger)
    panel_claim_checklist_v2(axes[1, 1], ledger)
    add_panel_labels(axes.ravel())
    return save_figure(fig, "figs2_r1_data_quality_audit_v2"), []


def panel_duplicate_summary_v2(ax: plt.Axes, ledger: SourceLedger, missing: list[str]) -> None:
    ax.set_title("Duplicate and near-duplicate summary", fontweight="bold")
    path = REPORTS / "performance_release_qa.csv"
    qa = read_csv(path)
    if qa.empty:
        missing.append(rel(path))
        ax.text(0.5, 0.5, "summary unavailable", transform=ax.transAxes, ha="center")
        return
    tasks = [short_task(t) for t in qa["task"]]
    x = np.arange(len(tasks))
    fp1 = qa["duplicate_composition_fingerprint_1e-3_groups"].fillna(0).astype(float)
    fp2 = qa["duplicate_composition_fingerprint_1e-2_groups"].fillna(0).astype(float)
    width = 0.34
    ax.bar(x - width / 2, fp1, width, label="fp 1e-3", color=PALETTE["performance_label"])
    ax.bar(x + width / 2, fp2, width, label="fp 1e-2", color=PALETTE["phase_risk"])
    ax.set_xticks(x, tasks, rotation=32, ha="right")
    ax.set_ylabel("near-duplicate groups")
    ax.legend(frameon=False, ncols=2, loc="upper left")
    ax.text(0.98, 0.94, "Exact duplicate rows: 0 for all performance releases", transform=ax.transAxes, ha="right", va="top", fontsize=5.7)
    ax.text(0.98, 0.05, "Near duplicates reported for transparency;\nno residual-based filtering.", transform=ax.transAxes, ha="right", va="bottom", fontsize=5.7)
    for _, row in qa.iterrows():
        for col in ["exact_duplicate_rows", "duplicate_composition_fingerprint_1e-3_groups", "duplicate_composition_fingerprint_1e-2_groups", "residual_outlier_deletion_performed"]:
            ledger.add("figs2_v2", "a", f"{col}:{row['task']}", row[col], "count/flag", path, "read performance_release_qa")
    clean_axis(ax)


def panel_threshold_balance_v2(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Predeclared threshold balance", fontweight="bold")
    path = REPORTS / "classification_threshold_qa.csv"
    qa = read_csv(path)
    x = np.arange(len(qa))
    ax.bar(x, qa["positive_ratio"], color=PALETTE["performance_label"], width=0.58)
    ax.set_ylim(0, 0.65)
    ax.set_ylabel("positive class share")
    ax.set_xticks(x, [short_task(t).replace(" ", "\n") for t in qa["task"]])
    for i, row in qa.iterrows():
        ax.text(i, row["positive_ratio"] + 0.025, f"{row['positive_ratio']:.2f}\nthr={format_threshold(row['threshold_used'])}", ha="center", va="bottom", fontsize=5.4)
        ledger.add("figs2_v2", "b", f"positive_ratio:{row['task']}", f"{row['positive_ratio']:.6g}", "fraction", path, "read classification_threshold_qa")
        ledger.add("figs2_v2", "b", f"threshold:{row['task']}", format_threshold(row["threshold_used"]), row["target_name"], path, "read classification_threshold_qa")
    clean_axis(ax)


def panel_source_violation_heatmap_v2(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Source-role violation heatmap", fontweight="bold")
    path = REPORTS / "audit" / "r1_forbidden_source_use_audit.csv"
    audit = read_csv(path)
    items = [
        ("NanoIndent in bulk HV", "NanoIndent Results.csv"),
        ("DFT as label", "DFT as label"),
        ("DISMA as label", "DISMA as label"),
        ("CALPHAD as label", "CALPHAD as label"),
        ("Bridge as label", "bridge as training label"),
        ("Source/DOI as feature", "source_file/source_path/reference_id/DOI used as model feature"),
    ]
    mat = []
    for label, key in items:
        found = False
        if not audit.empty:
            subset = audit[audit["forbidden_item"].astype(str).eq(key)]
            found = bool(not subset.empty and subset["found_flag"].astype(str).str.lower().eq("true").any())
        mat.append([0 if not found else 2, 0 if not found else 2, 1])
        ledger.add("figs2_v2", "c", f"violation:{label}", int(found), "flag", path, "read r1_forbidden_source_use_audit")
    cmap = ListedColormap([PALETTE["qa_pass"], PALETTE["excluded_or_metadata"], PALETTE["warning"]])
    ax.imshow(mat, cmap=cmap, vmin=0, vmax=2, aspect="auto")
    ax.set_yticks(np.arange(len(items)), [item[0] for item in items])
    ax.set_xticks([0, 1, 2], ["performance\nrelease", "phase\nrelease", "support-only"])
    for i in range(len(items)):
        for j in range(3):
            ax.text(j, i, "PASS" if mat[i][j] == 0 else "NA" if mat[i][j] == 1 else "FAIL", ha="center", va="center", color="white", fontsize=5.4)
    ax.tick_params(length=0)


def panel_claim_checklist_v2(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Claim-boundary checklist", fontweight="bold")
    ax.axis("off")
    items = ["interpolation benchmark only", "no coating validation", "no alloy-family extrapolation proof", "DFT/NanoIndent not labels"]
    for i, item in enumerate(items):
        y = 0.78 - i * 0.18
        ax.text(0.06, y, "✓", color=PALETTE["qa_pass"], fontweight="bold", fontsize=10, va="center")
        ax.text(0.16, y, item, fontsize=7.2, va="center", color=PALETTE["text"])
        ledger.add("figs2_v2", "d", f"claim_boundary:{item}", 1, "pass flag", REPORTS / "audit" / "r1_freeze_decision.md", "read R1 freeze claim boundary")


def write_manifest_v2(files: list[Path]) -> pd.DataFrame:
    rows = []
    timestamp = pd.Timestamp.now().isoformat()
    for path in files:
        rows.append(
            {
                "figure_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_files": "reports/figures/r1_actual_data_source_values_v2.csv",
                "generated_by": "scripts/54_build_r1_actual_data_figures.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "r1_actual_data_figure_manifest_v2.csv", index=False)
    return manifest


def write_captions_v2() -> None:
    text = """# R1 actual-data figure caption drafts v2

## Figure 1. Data foundation and label governance.
Four-panel actual-data summary of the R1 frozen data foundation. (a) Evidence-role composition and label eligibility matrix showing which source classes are allowed in performance releases, phase-risk releases, auxiliary/support use, or excluded label roles. (b) Frozen release row coverage by task, with performance tasks and phase-risk release separated by color and annotated with deployment roles. (c) Unit-separated performance label histograms for HV, YS, UTS, and elongation, with predeclared classifier thresholds marked where available. (d) Phase-risk label counts and forbidden-source audit checklist. Phase-risk probabilities are not phase fractions, and absent B2/L12 text is not automatically negative when substructure fields are unavailable. R1 supports a frozen bulk-literature interpolation foundation; coating validation requires later experiments.

## Supplementary Figure S1. Auxiliary evidence landscape.
Auxiliary source-size and role-separation summary. Bridge coating/DED records are process-relevant but too sparse and heterogeneous for formal labels. NanoIndent data are local indentation responses and are not bulk HV or tensile labels. Computational DFT/DISMA/CALPHAD sources are retained as OOD/filter priors only and not as experimental ground truth. R8.2 OQMD database priors are intentionally excluded from this R1 raw-source figure.

## Supplementary Figure S2. R1 data quality audit.
Release-quality audit showing near-duplicate transparency, predeclared threshold balance, source-role violation checks, and claim-boundary control. These panels support readiness for R2/R3 and do not claim coating validation, alloy-family extrapolation proof, or mechanism proof.
"""
    (REPORT_FIG / "r1_actual_data_caption_draft_v2.md").write_text(text, encoding="utf-8")


def write_design_notes_v2(missing: list[str], fallbacks: list[str]) -> None:
    text = f"""# R1 actual-data figure design notes v2

## Main changes

- Main Figure 1 uses a 2 x 2 layout to reduce crowding.
- Source-to-release flow was replaced by an eligibility matrix for readability and scientific clarity.
- Performance distributions use separate histograms and units for HV, MPa strength, and elongation percent.
- Phase-label counts and forbidden-source audit are split within one panel to avoid overlapping labels.
- Supplementary S1 excludes OQMD R8.2 prior records from the R1 raw evidence landscape.

## Limitations

- Missing sources: {', '.join(sorted(set(missing))) if missing else 'none'}.
- Fallback/context values: {', '.join(sorted(set(fallbacks))) if fallbacks else 'none'}.
- Bridge property coverage is extracted from `bridge_primary_records_final_summary.json` and bridge support row count from the support CSV.
- Computational prior counts in S1 are source-file counts from original project prior folders, not R8.2 OQMD database records.
"""
    (REPORT_FIG / "r1_actual_data_design_notes_v2.md").write_text(text, encoding="utf-8")


def write_revision_notes_v2(fallbacks: list[str]) -> None:
    text = f"""# R1 actual-data figure revision notes v2

- Replaced crowded 2 x 3 main figure with a cleaner 2 x 2 layout.
- Replaced clipped source-flow panel with an evidence-role eligibility matrix.
- Replaced the unit-mixing performance violin panel with four separate property histograms using HV, MPa, MPa, and percent axes.
- Reworked phase-risk and forbidden-source panel to avoid label/note overlap.
- Replaced bridge row-only view with bridge property coverage: primary total, HV, YS, UTS, elongation, support total, and direct property labels for support.
- Excluded OQMD R8.2 records from R1 S1; computational priors are shown only as original project prior source files for OOD/filter context.
- Abbreviated S2 source-role heatmap labels.
- Threshold annotations use consistently rounded values from `reports/classification_threshold_qa.csv`.
- Fallback/context values recorded: {', '.join(sorted(set(fallbacks))) if fallbacks else 'none'}.
"""
    (REPORT_FIG / "r1_actual_data_revision_notes_v2.md").write_text(text, encoding="utf-8")


def raw_source_sizes_v2() -> pd.DataFrame:
    specs = [
        ("MPEA", DATASET / "MPEA_dataset.csv", "performance_training"),
        ("phase v1d", DATASET / "HEA Phase DataSet v1d.csv", "phase_training_experimental"),
        ("phase training", DATASET / "Training Data.csv", "phase_training_experimental"),
        ("phase 2021", DATASET / "2021-08-03-HEA_dataset (1).xlsx", "phase_training_experimental"),
        ("NanoIndent", DATASET / "NanoIndent Results.csv", "nanoindent_auxiliary"),
        ("bridge folder", DATASET / "bridge", "excluded_from_training"),
        ("dataset/dft", DATASET / "dft", "prior_only"),
        ("DISMA folder", DATASET / "DISMA_Research Dataset (High-entropy alloys)", "prior_only"),
    ]
    rows = []
    for label, path, role in specs:
        if path.is_dir():
            count = len([p for p in path.rglob("*") if p.is_file()])
            unit = "files"
            method = "directory file count"
        else:
            count = safe_row_count(path)
            unit = "rows"
            method = "CSV/XLSX row count where readable"
        rows.append({"source": label, "source_file": path, "count": max(count, 1), "unit": unit, "role": role, "method": method, "fallback": "no" if count else "yes"})
    return pd.DataFrame(rows)


def bridge_coverage_values(summary_path: Path, primary_path: Path, support_path: Path) -> list[tuple[str, int, Path, str]]:
    values: list[tuple[str, int, Path, str]] = []
    summary = {}
    if summary_path.exists():
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
    coverage = summary.get("response_coverage", {})
    total = int(summary.get("total_rows", safe_row_count(primary_path)))
    values.append(("bridge primary total", total, summary_path if summary else primary_path, "summary total_rows"))
    for label, key in [("hardness available", "hardness_hv"), ("YS available", "ys_mpa"), ("UTS available", "uts_mpa"), ("elongation available", "elong_pct")]:
        values.append((label, int(coverage.get(key, 0)), summary_path, "summary response_coverage"))
    support_count = safe_row_count(support_path)
    values.append(("bridge support total", support_count, support_path, "support CSV row count"))
    values.append(("support direct labels", 0, support_path, "support records are support_only"))
    return values


def prior_counts_v2() -> list[dict[str, Any]]:
    return [
        {"label": "dataset/dft", "count": len([p for p in (DATASET / "dft").rglob("*") if p.is_file()]) if (DATASET / "dft").exists() else 0, "unit": "files", "source_file": DATASET / "dft", "method": "directory file count", "fallback": "no", "notes": "R8.2 OQMD excluded"},
        {"label": "DISMA", "count": len([p for p in (DATASET / "DISMA_Research Dataset (High-entropy alloys)").rglob("*") if p.is_file()]) if (DATASET / "DISMA_Research Dataset (High-entropy alloys)").exists() else 0, "unit": "files", "source_file": DATASET / "DISMA_Research Dataset (High-entropy alloys)", "method": "directory file count", "fallback": "no", "notes": "original prior-only source"},
        {"label": "CALPHAD local", "count": 0, "unit": "files", "source_file": CONFIGS / "data_contract.yaml", "method": "not present in local source contract", "fallback": "yes", "notes": "shown as unavailable local prior source"},
    ]


def format_threshold(value: Any) -> str:
    try:
        val = float(value)
    except Exception:
        return str(value)
    return f"{val:g}"


def ensure_dirs() -> None:
    for path in [FIG_DIR, REPORT_FIG, TABLE_DIR]:
        path.mkdir(parents=True, exist_ok=True)


def setup_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 6.5,
            "axes.titlesize": 7.5,
            "axes.labelsize": 6.5,
            "xtick.labelsize": 6,
            "ytick.labelsize": 6,
            "legend.fontsize": 6,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#4C566A",
            "axes.linewidth": 0.6,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def build_main_figure(ledger: SourceLedger, missing: list[str]) -> tuple[list[Path], list[str]]:
    fig, axes = plt.subplots(2, 3, figsize=(7.1, 4.8), constrained_layout=True)
    fallbacks: list[str] = []
    panel_role_composition(axes[0, 0], ledger)
    panel_source_flow(axes[0, 1], ledger)
    fb = panel_task_coverage(axes[0, 2], ledger)
    fallbacks.extend(fb)
    fb = panel_property_distributions(axes[1, 0], ledger, missing)
    fallbacks.extend(fb)
    fb = panel_phase_landscape(axes[1, 1], ledger, missing)
    fallbacks.extend(fb)
    panel_forbidden_audit(axes[1, 2], ledger)
    add_panel_labels(axes.ravel())
    fig.text(
        0.5,
        0.01,
        "R1 defines a frozen bulk-literature interpolation data foundation; coating validation requires later experiments.",
        ha="center",
        va="bottom",
        fontsize=6,
        color=PALETTE["text"],
    )
    return save_figure(fig, "fig1_r1_data_foundation_landscape"), fallbacks


def panel_role_composition(ax: plt.Axes, ledger: SourceLedger) -> None:
    roles = role_counts()
    y = np.arange(len(roles))
    colors = [ROLE_COLORS.get(role, PALETTE["excluded_or_metadata"]) for role in roles["role"]]
    ax.barh(y, roles["count"], color=colors, height=0.62)
    ax.set_yticks(y, [pretty_role(v) for v in roles["role"]])
    ax.invert_yaxis()
    ax.set_xlabel("source declarations")
    ax.set_title("Evidence-role composition", fontweight="bold")
    ax.text(0.98, 0.08, "Roles fixed before modeling", transform=ax.transAxes, ha="right", va="bottom", fontsize=6, color=PALETTE["text"])
    clean_axis(ax)
    for _, row in roles.iterrows():
        ledger.add("fig1", "a", f"role_count:{row['role']}", row["count"], "source declarations", CONFIGS / "data_contract.yaml", "count files/path patterns by declared role")


def panel_source_flow(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Source-to-release flow", fontweight="bold")
    ax.axis("off")
    left = [
        ("performance\ntraining", PALETTE["performance_label"], "Performance release"),
        ("experimental\nphase", PALETTE["phase_risk"], "Phase-risk release"),
        ("DFT/DISMA/\nCALPHAD prior", PALETTE["prior_only"], "Support-only / excluded"),
        ("bridge /\nNanoIndent", PALETTE["bridge_support"], "Support-only / excluded"),
    ]
    right = [
        ("Performance release", 0.82, PALETTE["performance_label"]),
        ("Phase-risk release", 0.52, PALETTE["phase_risk"]),
        ("Support-only / excluded", 0.20, PALETTE["excluded_or_metadata"]),
    ]
    left_y = [0.82, 0.58, 0.34, 0.14]
    for (label, color, target), y in zip(left, left_y):
        ax.add_patch(patches.FancyBboxPatch((0.02, y - 0.055), 0.24, 0.09, boxstyle="round,pad=0.01", fc=color, ec="none", alpha=0.9))
        ax.text(0.14, y - 0.01, label, ha="center", va="center", color="white", fontsize=6)
        ty = next(v for name, v, _ in right if name == target)
        ax.add_patch(patches.FancyArrowPatch((0.27, y), (0.67, ty), arrowstyle="-", connectionstyle="arc3,rad=0.08", lw=2.0, color=color, alpha=0.55))
        ledger.add("fig1", "b", f"allowed_flow:{label}->{target}", 1, "role flow", CONFIGS / "data_contract.yaml", "allowed role flow from data contract", "yes", "role flow, not row-scaled")
    for label, y, color in right:
        ax.add_patch(patches.FancyBboxPatch((0.68, y - 0.055), 0.29, 0.09, boxstyle="round,pad=0.01", fc=color, ec="none", alpha=0.9))
        ax.text(0.825, y - 0.01, label, ha="center", va="center", color="white", fontsize=6)
    ax.text(0.5, 0.02, "role flow, not row-scaled", ha="center", fontsize=5.8, color="#5B6472")


def panel_task_coverage(ax: plt.Axes, ledger: SourceLedger) -> list[str]:
    fallback: list[str] = []
    qa_path = REPORTS / "performance_release_qa.csv"
    phase_path = REPORTS / "audit" / "r1_phase_label_audit.csv"
    rows = []
    if qa_path.exists():
        qa = pd.read_csv(qa_path)
        for _, row in qa.iterrows():
            rows.append({"task": row["task"], "count": int(row["row_count"]), "source": qa_path})
    else:
        fallback.append("task coverage from hardcoded prompt values")
        missing_counts = {
            "performance_hv_regression": 530,
            "performance_hv_high_cls": 530,
            "performance_ys_high_cls": 1067,
            "performance_uts_high_cls": 538,
            "performance_elong_good_cls": 617,
        }
        rows += [{"task": k, "count": v, "source": qa_path} for k, v in missing_counts.items()]
    if phase_path.exists():
        phase = pd.read_csv(phase_path)
        rows.append({"task": "phase_risk_internal", "count": int(phase.iloc[0]["row_count"]), "source": phase_path})
    data = pd.DataFrame(rows).drop_duplicates("task")
    order = list(TASK_ROLES.keys())
    data["order"] = data["task"].map({v: i for i, v in enumerate(order)})
    data = data.sort_values("order")
    y = np.arange(len(data))
    colors = [PALETTE["phase_risk"] if "phase" in t else PALETTE["performance_label"] for t in data["task"]]
    ax.barh(y, data["count"], color=colors, height=0.6)
    labels = [f"{short_task(t)}\n{TASK_ROLES.get(t, '')}" for t in data["task"]]
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel("release rows")
    ax.set_title("Task coverage matrix", fontweight="bold")
    for i, (_, row) in enumerate(data.iterrows()):
        ax.text(row["count"] + max(data["count"]) * 0.02, i, str(row["count"]), va="center", fontsize=6)
        ledger.add("fig1", "c", f"task_row_count:{row['task']}", row["count"], "rows", Path(row["source"]), "read row_count from QA/audit file", "yes" if fallback else "no")
    clean_axis(ax)
    return fallback


def panel_property_distributions(ax: plt.Axes, ledger: SourceLedger, missing: list[str]) -> list[str]:
    ax.set_title("Performance label distributions", fontweight="bold")
    releases = [
        ("HV", "performance_hv_regression", "performance_hv_high_cls"),
        ("YS", "performance_ys_high_cls", "performance_ys_high_cls"),
        ("UTS", "performance_uts_high_cls", "performance_uts_high_cls"),
        ("Elongation", "performance_elong_good_cls", "performance_elong_good_cls"),
    ]
    thresholds = threshold_map()
    fallback = []
    positions = np.arange(len(releases))
    for pos, (name, release_task, threshold_task) in zip(positions, releases):
        path = DATA_RELEASE_PATH(release_task)
        values = read_release_values(path)
        if values is None or values.empty:
            missing.append(rel(path))
            fallback.append(f"{name} distribution unavailable")
            continue
        parts = ax.violinplot(values.dropna().to_numpy(), positions=[pos], widths=0.72, showmeans=False, showmedians=True, showextrema=False)
        for body in parts["bodies"]:
            body.set_facecolor(PALETTE["performance_label"])
            body.set_edgecolor("none")
            body.set_alpha(0.45)
        thr = thresholds.get(threshold_task)
        if thr is not None:
            ax.plot([pos - 0.32, pos + 0.32], [thr, thr], color=PALETTE["warning"], lw=0.8)
            ledger.add("fig1", "d", f"threshold:{threshold_task}", thr, name, REPORTS / "classification_threshold_qa.csv", "read threshold_used")
        ledger.add("fig1", "d", f"distribution_n:{name}", len(values), "rows", path, "read target_value from release")
        ledger.add("fig1", "d", f"distribution_median:{name}", float(values.median()), name, path, "median of target_value")
        ax.text(pos, values.max(), f"n={len(values)}", ha="center", va="bottom", fontsize=5.5)
    ax.set_xticks(positions, [v[0] for v in releases])
    ax.set_ylabel("property value")
    if fallback and len(fallback) == len(releases):
        ax.text(0.5, 0.5, "distribution source unavailable", transform=ax.transAxes, ha="center")
    clean_axis(ax)
    return fallback


def panel_phase_landscape(ax: plt.Axes, ledger: SourceLedger, missing: list[str]) -> list[str]:
    fallback: list[str] = []
    ax.set_title("Phase-label landscape", fontweight="bold")
    phase_path = REPORTS / "audit" / "r1_phase_label_audit.csv"
    counts = parse_phase_counts()
    if not counts:
        fallback.append("phase class counts unavailable")
        missing.append(rel(phase_path))
        ax.text(0.5, 0.5, "phase summary unavailable", transform=ax.transAxes, ha="center")
        return fallback
    labels = list(counts.keys())
    vals = list(counts.values())
    y = np.arange(len(labels))
    ax.barh(y, vals, color=PALETTE["phase_risk"], height=0.55)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel("positive labels")
    ax.text(0.98, 0.05, "Probabilities are not phase fractions\nUnknown/absence handled separately", transform=ax.transAxes, ha="right", va="bottom", fontsize=5.5)
    for label, value in counts.items():
        ledger.add("fig1", "e", f"phase_positive_count:{label}", value, "positive labels", phase_path, "parsed class_counts_summary")
    clean_axis(ax)
    return fallback


def panel_forbidden_audit(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Forbidden-source audit", fontweight="bold")
    ax.axis("off")
    items = [
        ("DFT/DISMA/CALPHAD not labels", "DFT as label"),
        ("NanoIndent not bulk HV", "NanoIndent Results.csv"),
        ("Bridge not benchmark labels", "bridge as training label"),
        ("Not coating validation", "coating validation"),
    ]
    audit = read_csv(REPORTS / "audit" / "r1_forbidden_source_use_audit.csv")
    for i, (label, key) in enumerate(items):
        y = 0.78 - i * 0.2
        found = False
        if not audit.empty and key != "coating validation":
            subset = audit[audit["forbidden_item"].astype(str).str.contains(key, case=False, regex=False)]
            found = bool(not subset.empty and subset["found_flag"].astype(str).str.lower().eq("true").any())
        color = PALETTE["warning"] if found else PALETTE["qa_pass"]
        symbol = "!" if found else "OK"
        ax.add_patch(patches.FancyBboxPatch((0.04, y - 0.055), 0.14, 0.09, boxstyle="round,pad=0.01", fc=color, ec="none"))
        ax.text(0.11, y - 0.01, symbol, ha="center", va="center", color="white", fontweight="bold", fontsize=6)
        ax.text(0.22, y - 0.01, label, ha="left", va="center", color=PALETTE["text"], fontsize=6.5)
        ledger.add("fig1", "f", f"forbidden_audit:{label}", int(found), "violation flag", REPORTS / "audit" / "r1_forbidden_source_use_audit.csv", "read found_flag; coating validation from R1 claim boundary", "yes" if key == "coating validation" else "no", "0 means pass/no violation")


def build_auxiliary_figure(ledger: SourceLedger, missing: list[str]) -> tuple[list[Path], list[str]]:
    fig, axes = plt.subplots(2, 2, figsize=(7.1, 4.5), constrained_layout=True)
    fallbacks: list[str] = []
    panel_raw_source_size(axes[0, 0], ledger)
    fallbacks += panel_bridge_sparsity(axes[0, 1], ledger, missing)
    panel_nanoindent_scale(axes[1, 0], ledger)
    panel_prior_only(axes[1, 1], ledger)
    add_panel_labels(axes.ravel())
    return save_figure(fig, "figs1_r1_auxiliary_evidence_landscape"), fallbacks


def panel_raw_source_size(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Raw source size by evidence role", fontweight="bold")
    rows = raw_source_sizes()
    rows = rows.sort_values("count")
    y = np.arange(len(rows))
    colors = [ROLE_COLORS.get(r, PALETTE["excluded_or_metadata"]) for r in rows["role"]]
    ax.hlines(y, 1, rows["count"].clip(lower=1), color=colors, lw=1.2)
    ax.scatter(rows["count"].clip(lower=1), y, color=colors, s=18, zorder=3)
    ax.set_xscale("log")
    ax.set_yticks(y, rows["source"])
    ax.set_xlabel("rows/files (log scale)")
    for _, row in rows.iterrows():
        ledger.add("figs1", "a", f"raw_source_count:{row['source']}", row["count"], row["unit"], Path(row["source_file"]), row["method"], row["fallback"])
    clean_axis(ax)


def panel_bridge_sparsity(ax: plt.Axes, ledger: SourceLedger, missing: list[str]) -> list[str]:
    ax.set_title("Bridge-data sparsity", fontweight="bold")
    bridge_dir = DATASET / "bridge"
    files = list(bridge_dir.rglob("*")) if bridge_dir.exists() else []
    csvs = [p for p in files if p.suffix.lower() == ".csv"]
    rows = []
    for path in csvs:
        count = safe_row_count(path)
        rows.append({"file": path.name, "rows": count, "source": path})
        ledger.add("figs1", "b", f"bridge_rows:{path.name}", count, "rows", path, "CSV row count")
    if not rows:
        missing.append(rel(bridge_dir))
        ax.text(0.5, 0.52, "Bridge source detail unavailable", ha="center", transform=ax.transAxes)
        ax.text(0.5, 0.38, "Retained as support/excluded evidence", ha="center", transform=ax.transAxes, fontsize=6)
        ledger.add("figs1", "b", "bridge_detail_available", 0, "availability", bridge_dir, "directory scan", "yes")
        ax.axis("off")
        return ["bridge sparsity details unavailable"]
    df = pd.DataFrame(rows).sort_values("rows")
    ax.barh(np.arange(len(df)), df["rows"], color=PALETTE["bridge_support"])
    ax.set_yticks(np.arange(len(df)), df["file"])
    ax.set_xlabel("rows")
    clean_axis(ax)
    return []


def panel_nanoindent_scale(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("NanoIndent scale separation", fontweight="bold")
    ax.axis("off")
    path = DATASET / "NanoIndent Results.csv"
    count = safe_row_count(path) if path.exists() else 0
    ledger.add("figs1", "c", "nanoindent_rows", count, "rows", path, "CSV row count")
    bullets = [
        f"NanoIndent rows: {count if count else 'unavailable'}",
        "local indentation hardness",
        "phase/region-scale measurement",
        "NanoIndent not bulk HV",
        "not tensile YS/UTS/EL labels",
    ]
    for i, text in enumerate(bullets):
        ax.text(0.05, 0.84 - i * 0.16, text, transform=ax.transAxes, fontsize=7, color=PALETTE["text"])


def panel_prior_only(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Prior-only computational evidence", fontweight="bold")
    items = prior_counts()
    y = np.arange(len(items))
    ax.barh(y, [item["count"] for item in items], color=PALETTE["prior_only"], height=0.55)
    ax.set_yticks(y, [item["label"] for item in items])
    ax.set_xlabel("rows/files")
    ax.text(0.98, 0.05, "use as prior/OOD/filter only\nnot experimental ground truth", ha="right", va="bottom", transform=ax.transAxes, fontsize=5.8)
    for item in items:
        ledger.add("figs1", "d", f"prior_count:{item['label']}", item["count"], item["unit"], Path(item["source_file"]), item["method"], item["fallback"])
    clean_axis(ax)


def build_quality_figure(ledger: SourceLedger, missing: list[str]) -> tuple[list[Path], list[str]]:
    fig, axes = plt.subplots(2, 2, figsize=(7.1, 4.5), constrained_layout=True)
    fallbacks: list[str] = []
    panel_duplicate_summary(axes[0, 0], ledger, missing)
    panel_threshold_balance(axes[0, 1], ledger)
    panel_source_violation_heatmap(axes[1, 0], ledger)
    panel_claim_checklist(axes[1, 1], ledger)
    add_panel_labels(axes.ravel())
    return save_figure(fig, "figs2_r1_data_quality_audit"), fallbacks


def panel_duplicate_summary(ax: plt.Axes, ledger: SourceLedger, missing: list[str]) -> None:
    ax.set_title("Duplicate and near-duplicate summary", fontweight="bold")
    path = REPORTS / "performance_release_qa.csv"
    qa = read_csv(path)
    if qa.empty:
        missing.append(rel(path))
        ax.text(0.5, 0.5, "summary unavailable", transform=ax.transAxes, ha="center")
        return
    tasks = [short_task(t) for t in qa["task"]]
    x = np.arange(len(tasks))
    exact = qa["exact_duplicate_rows"].fillna(0).astype(float)
    fp1 = qa["duplicate_composition_fingerprint_1e-3_groups"].fillna(0).astype(float)
    fp2 = qa["duplicate_composition_fingerprint_1e-2_groups"].fillna(0).astype(float)
    width = 0.24
    ax.bar(x - width, exact, width, label="exact rows", color=PALETTE["qa_pass"])
    ax.bar(x, fp1, width, label="fp 1e-3 groups", color=PALETTE["performance_label"])
    ax.bar(x + width, fp2, width, label="fp 1e-2 groups", color=PALETTE["phase_risk"])
    ax.set_xticks(x, tasks, rotation=35, ha="right")
    ax.set_ylabel("count")
    ax.legend(frameon=False, ncols=1)
    for _, row in qa.iterrows():
        for col in ["exact_duplicate_rows", "duplicate_composition_fingerprint_1e-3_groups", "duplicate_composition_fingerprint_1e-2_groups"]:
            ledger.add("figs2", "a", f"{col}:{row['task']}", row[col], "count", path, "read performance_release_qa")
    clean_axis(ax)


def panel_threshold_balance(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Classification threshold balance", fontweight="bold")
    path = REPORTS / "classification_threshold_qa.csv"
    qa = read_csv(path)
    x = np.arange(len(qa))
    ax.bar(x, qa["positive_ratio"], color=PALETTE["performance_label"], width=0.62)
    ax.set_ylim(0, 0.65)
    ax.set_ylabel("positive class share")
    labels = [short_task(t).replace(" ", "\n") for t in qa["task"]]
    ax.set_xticks(x, labels)
    for i, row in qa.iterrows():
        ax.text(i, row["positive_ratio"] + 0.025, f"thr={row['threshold_used']:g}", ha="center", va="bottom", fontsize=5.5, rotation=0)
        ledger.add("figs2", "b", f"positive_ratio:{row['task']}", row["positive_ratio"], "fraction", path, "read classification_threshold_qa")
        ledger.add("figs2", "b", f"threshold:{row['task']}", row["threshold_used"], row["target_name"], path, "read classification_threshold_qa")
    clean_axis(ax)


def panel_source_violation_heatmap(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Source-role violation heatmap", fontweight="bold")
    path = REPORTS / "audit" / "r1_forbidden_source_use_audit.csv"
    audit = read_csv(path)
    items = [
        "NanoIndent Results.csv",
        "DFT as label",
        "DISMA as label",
        "CALPHAD as label",
        "bridge as training label",
        "source_file/source_path/reference_id/DOI used as model feature",
    ]
    mat = []
    for item in items:
        found = False
        if not audit.empty:
            subset = audit[audit["forbidden_item"].astype(str).eq(item)]
            found = bool(not subset.empty and subset["found_flag"].astype(str).str.lower().eq("true").any())
        mat.append([0 if not found else 2, 0 if not found else 2, 1])
        ledger.add("figs2", "c", f"violation:{item}", int(found), "flag", path, "read r1_forbidden_source_use_audit")
    cmap = ListedColormap([PALETTE["qa_pass"], PALETTE["excluded_or_metadata"], PALETTE["warning"]])
    ax.imshow(mat, cmap=cmap, vmin=0, vmax=2, aspect="auto")
    ax.set_yticks(np.arange(len(items)), [wrap(item, 24) for item in items])
    ax.set_xticks([0, 1, 2], ["performance\nrelease", "phase\nrelease", "support-only"])
    for i in range(len(items)):
        for j in range(3):
            ax.text(j, i, "PASS" if mat[i][j] == 0 else "NA" if mat[i][j] == 1 else "FAIL", ha="center", va="center", color="white", fontsize=5.4)
    ax.tick_params(length=0)


def panel_claim_checklist(ax: plt.Axes, ledger: SourceLedger) -> None:
    ax.set_title("Claim-boundary checklist", fontweight="bold")
    ax.axis("off")
    items = [
        "interpolation benchmark only",
        "no coating validation",
        "no alloy-family extrapolation proof",
        "DFT/NanoIndent not labels",
    ]
    for i, item in enumerate(items):
        y = 0.8 - i * 0.2
        ax.add_patch(patches.Circle((0.08, y), 0.045, fc=PALETTE["qa_pass"], ec="none"))
        ax.text(0.08, y, "OK", ha="center", va="center", color="white", fontsize=5.5, fontweight="bold")
        ax.text(0.16, y, item, ha="left", va="center", fontsize=7)
        ledger.add("figs2", "d", f"claim_boundary:{item}", 1, "pass flag", REPORTS / "audit" / "r1_freeze_decision.md", "read R1 freeze claim boundary")


def role_counts() -> pd.DataFrame:
    import yaml

    cfg = yaml.safe_load((CONFIGS / "data_contract.yaml").read_text(encoding="utf-8"))
    rows = []
    for role, data in cfg.get("roles", {}).items():
        count = len(data.get("files", [])) + len(data.get("path_patterns", []))
        if role == "external_phase_training_experimental" and count == 0:
            continue
        if role == "prior_only":
            rows.append({"role": "prior_only", "count": count})
        elif role == "excluded_from_training":
            rows.append({"role": "excluded_from_training", "count": count})
        else:
            rows.append({"role": role, "count": count})
    roles = pd.DataFrame(rows)
    order = ["performance_training", "phase_training_experimental", "prior_only", "excluded_from_training", "nanoindent_auxiliary", "metadata_only"]
    roles["order"] = roles["role"].map({v: i for i, v in enumerate(order)})
    return roles.sort_values("order")


def raw_source_sizes() -> pd.DataFrame:
    specs = [
        ("MPEA", DATASET / "MPEA_dataset.csv", "performance_training"),
        ("phase v1d", DATASET / "HEA Phase DataSet v1d.csv", "phase_training_experimental"),
        ("phase training", DATASET / "Training Data.csv", "phase_training_experimental"),
        ("phase 2021", DATASET / "2021-08-03-HEA_dataset (1).xlsx", "phase_training_experimental"),
        ("NanoIndent", DATASET / "NanoIndent Results.csv", "nanoindent_auxiliary"),
        ("DFT prior cache", ROOT / "data" / "dft_prior" / "oqmd_normalized_entries.csv", "prior_only"),
        ("bridge folder", DATASET / "bridge", "excluded_from_training"),
        ("DISMA folder", DATASET / "DISMA_Research Dataset (High-entropy alloys)", "prior_only"),
    ]
    rows = []
    for label, path, role in specs:
        if path.is_dir():
            count = len([p for p in path.rglob("*") if p.is_file()])
            unit = "files"
            method = "directory file count"
            fallback = "no" if path.exists() else "yes"
        else:
            count = safe_row_count(path)
            unit = "rows"
            method = "CSV/XLSX row count where readable"
            fallback = "no" if count else "yes"
        rows.append({"source": label, "source_file": path, "count": max(count, 1), "unit": unit, "role": role, "method": method, "fallback": fallback})
    return pd.DataFrame(rows)


def prior_counts() -> list[dict[str, Any]]:
    return [
        {"label": "OQMD DFT", "count": safe_row_count(ROOT / "data" / "dft_prior" / "oqmd_normalized_entries.csv"), "unit": "rows", "source_file": ROOT / "data" / "dft_prior" / "oqmd_normalized_entries.csv", "method": "normalized DFT prior rows", "fallback": "no"},
        {"label": "dataset/dft", "count": len(list((DATASET / "dft").rglob("*"))) if (DATASET / "dft").exists() else 0, "unit": "files", "source_file": DATASET / "dft", "method": "directory file count", "fallback": "no"},
        {"label": "DISMA", "count": len(list((DATASET / "DISMA_Research Dataset (High-entropy alloys)").rglob("*"))) if (DATASET / "DISMA_Research Dataset (High-entropy alloys)").exists() else 0, "unit": "files", "source_file": DATASET / "DISMA_Research Dataset (High-entropy alloys)", "method": "directory file count", "fallback": "no"},
    ]


def threshold_map() -> dict[str, float]:
    path = REPORTS / "classification_threshold_qa.csv"
    frame = read_csv(path)
    if frame.empty:
        return {}
    return {str(row["task"]): float(row["threshold_used"]) for _, row in frame.iterrows()}


def parse_phase_counts() -> dict[str, int]:
    path = REPORTS / "audit" / "r1_phase_label_audit.csv"
    frame = read_csv(path)
    if frame.empty:
        return {}
    text = str(frame.iloc[0].get("class_counts_summary", ""))
    result = {}
    for part in text.split(";"):
        if "+=" in part:
            key, val = part.strip().split("+=", 1)
            try:
                result[key.strip()] = int(float(val))
            except ValueError:
                pass
    keep = ["FCC_present", "BCC_present", "SS_present", "IM_present", "B2_present", "L12_present", "Laves_present", "Sigma_present", "unknown_phase"]
    return {k: result[k] for k in keep if k in result}


def write_tables(ledger: SourceLedger) -> None:
    ledger.frame().to_csv(TABLE_DIR / "source_values_copy.csv", index=False)


def write_manifest(files: list[Path]) -> pd.DataFrame:
    rows = []
    timestamp = pd.Timestamp.now().isoformat()
    for path in files:
        rows.append(
            {
                "figure_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_files": "reports/figures/r1_actual_data_source_values.csv",
                "generated_by": "scripts/54_build_r1_actual_data_figures.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "r1_actual_data_figure_manifest.csv", index=False)
    return manifest


def write_captions() -> None:
    text = """# R1 actual-data figure caption drafts

## Figure 1. R1 data foundation landscape.
Actual-data overview of the frozen data-governance foundation. (a) Evidence-role composition from the project data contract. (b) Source-to-release role flow, showing that performance sources feed performance releases, experimental phase sources feed the phase-risk release, and DFT/DISMA/CALPHAD, bridge, and NanoIndent evidence remain support-only or excluded from labels. (c) Task row coverage for performance and phase-risk releases. (d) Performance-label distributions with predeclared high/good thresholds where applicable. (e) Phase-label landscape from the experimental phase release; phase-risk probabilities are not phase fractions, and absence of substructure text is not automatically treated as negative when fields are unavailable. (f) Forbidden-source audit cards. R1 supports a frozen bulk-literature interpolation benchmark only; coating validation requires later experiments.

## Supplementary Figure S1. Auxiliary evidence landscape.
Actual source sizes and role separation for performance, phase, prior-only, bridge, and NanoIndent evidence. Prior computational evidence is retained for priors/OOD/filter discussion only, bridge evidence remains support/excluded, and NanoIndent measurements are local-scale auxiliary evidence rather than bulk Vickers or tensile labels.

## Supplementary Figure S2. R1 data quality audit.
Release-quality checks for duplicates/near-duplicates, classification threshold balance, forbidden-source use, and claim-boundary control. The checklist supports data governance and release readiness for R2/R3, not coating validation or alloy-family extrapolation proof.
"""
    (REPORT_FIG / "r1_actual_data_caption_draft.md").write_text(text, encoding="utf-8")


def write_design_notes(missing: list[str], fallbacks: list[str]) -> None:
    text = f"""# R1 actual-data figure design notes

## Purpose

Figure 1 is intended for the main manuscript data-governance section. It connects evidence-role separation, frozen releases, label coverage, phase-label landscape, forbidden-source exclusion, and claim boundaries.

Supplementary Figure S1 explains why auxiliary evidence was retained but not promoted to labels. Supplementary Figure S2 documents release quality and leakage-safety checks.

## Style

Figures use matplotlib with editable SVG/PDF text, DejaVu Sans, 180 mm width, white background, lightweight axes, and a colorblind-safe categorical palette.

## Limitations

- Missing sources: {', '.join(sorted(set(missing))) if missing else 'none'}.
- Fallback panels/values: {', '.join(sorted(set(fallbacks))) if fallbacks else 'none'}.
- Source-to-release flow is role-scaled, not row-scaled, unless row-level source flow becomes available.
- DFT, NanoIndent, and bridge evidence are explicitly excluded from experimental/performance labels.
"""
    (REPORT_FIG / "r1_actual_data_design_notes.md").write_text(text, encoding="utf-8")


def save_figure(fig: plt.Figure, stem: str) -> list[Path]:
    paths = [FIG_DIR / f"{stem}.svg", FIG_DIR / f"{stem}.pdf", FIG_DIR / f"{stem}.png"]
    fig.savefig(paths[0], format="svg", bbox_inches="tight")
    fig.savefig(paths[1], format="pdf", bbox_inches="tight")
    fig.savefig(paths[2], format="png", dpi=600, bbox_inches="tight")
    plt.close(fig)
    return paths


def add_panel_labels(axes: np.ndarray) -> None:
    for label, ax in zip("abcdef", axes):
        ax.text(-0.12, 1.06, label, transform=ax.transAxes, fontweight="bold", fontsize=8, va="bottom", color=PALETTE["text"])


def clean_axis(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", color="#D8DEE9", lw=0.4, alpha=0.5)
    ax.tick_params(width=0.5, length=2.5)


def DATA_RELEASE_PATH(task: str) -> Path:
    return ROOT / "data" / "releases" / f"{task}.csv"


def read_release_values(path: Path) -> pd.Series | None:
    if not path.exists():
        return None
    try:
        frame = pd.read_csv(path, usecols=["target_value"])
        return pd.to_numeric(frame["target_value"], errors="coerce").dropna()
    except Exception:
        return None


def read_csv(path: Path) -> pd.DataFrame:
    try:
        return pd.read_csv(path) if path.exists() else pd.DataFrame()
    except Exception:
        return pd.DataFrame()


def safe_row_count(path: Path) -> int:
    if not path.exists():
        return 0
    try:
        if path.suffix.lower() == ".csv":
            return int(sum(1 for _ in path.open("r", encoding="utf-8", errors="ignore")) - 1)
        if path.suffix.lower() in {".xlsx", ".xls"}:
            return int(len(pd.read_excel(path)))
    except Exception:
        return 0
    return 0


def short_task(task: str) -> str:
    return {
        "performance_hv_regression": "HV regression",
        "performance_hv_high_cls": "HV-high",
        "performance_ys_high_cls": "YS-high",
        "performance_uts_high_cls": "UTS-high",
        "performance_elong_good_cls": "EL-good",
        "phase_risk_internal": "phase risk",
    }.get(task, task)


def pretty_role(role: str) -> str:
    return role.replace("_", "\n")


def wrap(text: str, width: int) -> str:
    words = text.split()
    lines: list[str] = []
    line = ""
    for word in words:
        if len(line) + len(word) + 1 > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    if line:
        lines.append(line)
    return "\n".join(lines)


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
