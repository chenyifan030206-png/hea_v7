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

from hea_v7.contracts import REPORTS, ROOT


FIG_DIR = ROOT / "figures" / "r2_feature_engineering" / "data_only_panels"
FORMAL_DIR = ROOT / "figures" / "r2_feature_engineering" / "formal"
REPORT_FIG = REPORTS / "figures"
REPORT_TABLES = REPORTS / "tables"
FEATURE_DIR = ROOT / "data" / "features"
RELEASE_DIR = ROOT / "data" / "releases"

COLORS = {
    "composition": "#2F6DB3",
    "physical": "#1B8A89",
    "thermo": "#6B4C9A",
    "mechanism": "#D97904",
    "context": "#C99A00",
    "qa_pass": "#2E8B57",
    "inactive": "#98A2AD",
    "warning": "#C53A32",
    "text": "#2E3440",
    "grid": "#D9DEE7",
}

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

GROUP_LABELS = {
    "X_comp": "X_comp",
    "X_phys_basic": "X_phys_basic",
    "X_thermo_active": "X_thermo_active",
    "X_feconicralti_mechanism": "X_mechanism",
    "X_processing_context": "X_context",
}

GROUP_COLORS = {
    "X_comp": COLORS["composition"],
    "X_phys_basic": COLORS["physical"],
    "X_thermo_active": COLORS["thermo"],
    "X_feconicralti_mechanism": COLORS["mechanism"],
    "X_processing_context": COLORS["context"],
}


class SourceValues:
    def __init__(self) -> None:
        self.rows: list[dict[str, Any]] = []

    def add(
        self,
        panel_id: str,
        variable: str,
        value: Any,
        unit: str,
        source_file: Path | str,
        extraction_method: str,
        fallback_used: str = "no",
        notes: str = "",
    ) -> None:
        self.rows.append(
            {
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


def build_r2_feature_engineering_figures() -> dict[str, Any]:
    ensure_dirs()
    setup_style()
    source_values = SourceValues()
    files: list[Path] = []

    chart_specs = [
        ("01_r2_active_feature_count_by_task", plot_active_feature_count_by_task, (4.8, 3.0)),
        ("02_r2_feature_group_composition", plot_feature_group_composition, (5.4, 3.2)),
        ("03_r2_descriptor_family_composition", plot_descriptor_family_composition, (4.8, 3.0)),
        ("04_r2_feature_row_alignment", plot_feature_row_alignment, (5.0, 3.0)),
        ("05_r2_feature_quality_audit", plot_feature_quality_audit, (4.4, 3.0)),
        ("06_r2_active_vs_inactive_feature_status", plot_active_vs_inactive_status, (5.0, 3.0)),
        ("07_r2_thermo_descriptor_status", plot_thermo_descriptor_status, (4.4, 2.8)),
    ]
    for stem, plotter, size in chart_specs:
        fig, ax = plt.subplots(figsize=size, constrained_layout=True)
        plotter(ax, source_values)
        files.extend(save_figure(fig, FIG_DIR / stem))

    contact = write_contact_sheet()
    values = source_values.frame()
    values.to_csv(REPORT_FIG / "r2_feature_engineering_source_values.csv", index=False)
    manifest = write_manifest(files + [contact])
    write_caption_draft()
    write_assembly_recommendation()
    write_revision_notes()
    return {"files": files, "contact_sheet": contact, "source_values": values, "manifest": manifest}


def build_r2_formal_feature_package() -> dict[str, Any]:
    ensure_dirs()
    FORMAL_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_TABLES.mkdir(parents=True, exist_ok=True)
    setup_style()
    source_values = SourceValues()
    files: list[Path] = []

    fig, ax = plt.subplots(figsize=(4.8, 3.0), constrained_layout=True)
    plot_formal_descriptor_family(ax, source_values)
    files.extend(save_figure(fig, FORMAL_DIR / "fig2a_descriptor_family_composition"))

    fig, ax = plt.subplots(figsize=(5.4, 3.2), constrained_layout=True)
    plot_formal_feature_group(ax, source_values)
    files.extend(save_figure(fig, FORMAL_DIR / "fig2b_feature_group_composition"))

    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.2), constrained_layout=True)
    plot_formal_descriptor_family(axes[0], source_values)
    plot_formal_feature_group(axes[1], source_values)
    axes[0].text(-0.12, 1.05, "a", transform=axes[0].transAxes, fontweight="bold", fontsize=9)
    axes[1].text(-0.12, 1.05, "b", transform=axes[1].transAxes, fontweight="bold", fontsize=9)
    files.extend(save_figure(fig, FORMAL_DIR / "fig2_feature_architecture_combined"))

    tables = write_formal_tables()
    source_frame = source_values.frame()
    source_frame.to_csv(REPORT_FIG / "r2_formal_source_values.csv", index=False)
    manifest = write_formal_manifest(files)
    write_formal_caption()
    write_formal_methods_text()
    write_formal_revision_notes()
    return {"files": files, "tables": tables, "source_values": source_frame, "manifest": manifest}


def ensure_dirs() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_FIG.mkdir(parents=True, exist_ok=True)


def plot_formal_descriptor_family(ax: plt.Axes, source_values: SourceValues) -> None:
    before = len(source_values.rows)
    plot_descriptor_family_composition(ax, source_values)
    ax.set_title("Descriptor family composition", fontweight="bold", loc="left")
    for row in source_values.rows[before:]:
        row["panel_id"] = "fig2a_descriptor_family_composition"


def plot_formal_feature_group(ax: plt.Axes, source_values: SourceValues) -> None:
    before = len(source_values.rows)
    plot_feature_group_composition(ax, source_values)
    ax.set_title("Feature group composition", fontweight="bold", loc="left")
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles, labels, frameon=False, ncols=1, loc="center left", bbox_to_anchor=(1.02, 0.5))
    for row in source_values.rows[before:]:
        row["panel_id"] = "fig2b_feature_group_composition"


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


def task_manifest(task: str) -> dict[str, Any]:
    path = FEATURE_DIR / task / "active_feature_manifest.json"
    return json.loads(path.read_text(encoding="utf-8"))


def task_activation(task: str) -> pd.DataFrame:
    return pd.read_csv(FEATURE_DIR / task / "feature_activation_manifest.csv")


def task_active_counts() -> pd.DataFrame:
    rows = []
    for task in TASK_ORDER:
        manifest = task_manifest(task)
        rows.append(
            {
                "task": task,
                "label": TASK_LABELS[task],
                "active": int(manifest["active_feature_count"]),
                "inactive": int(manifest["inactive_feature_count"]),
                "original": int(manifest["original_feature_count"]),
                "source": FEATURE_DIR / task / "active_feature_manifest.json",
            }
        )
    return pd.DataFrame(rows)


def plot_active_feature_count_by_task(ax: plt.Axes, source_values: SourceValues) -> None:
    panel = "01_r2_active_feature_count_by_task"
    data = task_active_counts()
    y = np.arange(len(data))
    ax.barh(y, data["active"], color=COLORS["physical"], height=0.6)
    ax.set_yticks(y, data["label"])
    ax.invert_yaxis()
    ax.set_xlabel("active features")
    ax.set_title("Active feature count by task", fontweight="bold", loc="left")
    xmax = max(data["active"]) * 1.18
    ax.set_xlim(0, xmax)
    for i, row in data.iterrows():
        ax.text(row["active"] + xmax * 0.015, i, str(int(row["active"])), va="center", fontsize=7, color=COLORS["text"])
        source_values.add(panel, f"active_feature_count:{row['task']}", int(row["active"]), "features", row["source"], "read active_feature_manifest.json")
    clean_axis(ax)


def group_counts_by_task() -> pd.DataFrame:
    rows = []
    for task in TASK_ORDER:
        frame = task_activation(task)
        active = frame[frame["active_for_modeling"].astype(str).str.lower().eq("true")].copy()
        active["plot_group"] = active["feature_set"].map(normalize_feature_group)
        counts = active["plot_group"].value_counts().to_dict()
        for group in GROUP_LABELS:
            rows.append({"task": task, "label": TASK_LABELS[task], "group": group, "count": int(counts.get(group, 0)), "source": FEATURE_DIR / task / "feature_activation_manifest.csv"})
    return pd.DataFrame(rows)


def normalize_feature_group(group: str) -> str:
    text = str(group)
    if text == "X_thermo_heuristic":
        return "X_thermo_active"
    if text in GROUP_LABELS:
        return text
    return text


def plot_feature_group_composition(ax: plt.Axes, source_values: SourceValues) -> None:
    panel = "02_r2_feature_group_composition"
    counts = group_counts_by_task()
    labels = [TASK_LABELS[task] for task in TASK_ORDER]
    y = np.arange(len(labels))
    left = np.zeros(len(labels))
    for group in GROUP_LABELS:
        values = []
        for task in TASK_ORDER:
            value = int(counts[(counts["task"] == task) & (counts["group"] == group)]["count"].sum())
            values.append(value)
            source_values.add(panel, f"group_count:{task}:{group}", value, "active features", FEATURE_DIR / task / "feature_activation_manifest.csv", "count active features by feature_set")
        ax.barh(y, values, left=left, color=GROUP_COLORS[group], height=0.62, label=GROUP_LABELS[group])
        left += np.array(values)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel("active features")
    ax.set_title("Feature group composition", fontweight="bold", loc="left")
    ax.legend(frameon=False, ncols=2, loc="lower right")
    clean_axis(ax)


def descriptor_family_counts() -> pd.DataFrame:
    active_features: dict[str, Path] = {}
    for task in TASK_ORDER:
        frame = task_activation(task)
        active = frame[frame["active_for_modeling"].astype(str).str.lower().eq("true")]
        for feature in active["feature_name"].astype(str):
            active_features.setdefault(feature, FEATURE_DIR / task / "feature_activation_manifest.csv")
    rows = []
    for feature, source in active_features.items():
        rows.append({"feature": feature, "family": infer_descriptor_family(feature), "source": source})
    return pd.DataFrame(rows)


def infer_descriptor_family(feature: str) -> str:
    if feature.startswith("at_") or feature in {
        "n_elements",
        "max_fraction",
        "min_nonzero_fraction",
        "top1_fraction",
        "top2_fraction_sum",
        "top3_fraction_sum",
        "herfindahl_index",
        "composition_entropy_R_units",
        "composition_entropy_J_molK",
        "equiatomicity_score",
    }:
        return "composition fractions"
    if any(key in feature for key in ["ideal_configurational_entropy", "delta_h_mix_", "omega_", "mixing", "entropy"]):
        return "available thermodynamic descriptors"
    if any(key in feature for key in ["FeCoNiCr", "Al_plus_Ti", "Al_over_Ti", "Ni_over_AlTi", "stabilizer", "refractory", "readiness", "risk_heuristic", "base_fraction"]):
        return "FeCoNiCrAlTi mechanism proxies"
    if any(key in feature for key in ["processing", "test_", "anneal", "temperature", "strain_rate", "route", "cast", "wrought", "as_", "condition"]):
        return "processing/context descriptors"
    if any(key in feature for key in ["mismatch", "delta", "VEC", "vec", "valence", "electronegativity", "melting", "density", "modulus", "radius", "atomic_", "boiling", "cohesive", "electron"]):
        return "HEA physical descriptors"
    return "elemental-property statistics"


def plot_descriptor_family_composition(ax: plt.Axes, source_values: SourceValues) -> None:
    panel = "03_r2_descriptor_family_composition"
    frame = descriptor_family_counts()
    order = [
        "composition fractions",
        "elemental-property statistics",
        "HEA physical descriptors",
        "available thermodynamic descriptors",
        "FeCoNiCrAlTi mechanism proxies",
        "processing/context descriptors",
    ]
    counts = frame["family"].value_counts().reindex(order, fill_value=0)
    colors = [COLORS["composition"], COLORS["physical"], COLORS["physical"], COLORS["thermo"], COLORS["mechanism"], COLORS["context"]]
    y = np.arange(len(counts))
    ax.barh(y, counts.values, color=colors, height=0.58)
    ax.set_yticks(y, counts.index)
    ax.invert_yaxis()
    ax.set_xlabel("unique active features")
    ax.set_title("Descriptor family composition", fontweight="bold", loc="left")
    xmax = max(counts.max() * 1.22, 1)
    ax.set_xlim(0, xmax)
    sources = ";".join(sorted({rel(Path(p)) for p in frame["source"].unique()}))
    for i, (family, value) in enumerate(counts.items()):
        ax.text(value + xmax * 0.015, i, str(int(value)), va="center", fontsize=7, color=COLORS["text"])
        source_values.add(panel, f"descriptor_family_count:{family}", int(value), "unique active features", sources, "infer descriptor family from active feature names")
    clean_axis(ax)


def release_row_counts() -> dict[str, tuple[int, Path]]:
    result: dict[str, tuple[int, Path]] = {}
    qa_path = REPORTS / "performance_release_qa.csv"
    qa = pd.read_csv(qa_path)
    for _, row in qa.iterrows():
        result[str(row["task"])] = (int(row["row_count"]), qa_path)
    phase_path = REPORTS / "audit" / "r1_phase_label_audit.csv"
    if phase_path.exists():
        phase = pd.read_csv(phase_path)
        result["phase_risk_internal"] = (int(phase.iloc[0].get("row_count", 0)), phase_path)
    else:
        result["phase_risk_internal"] = (count_csv_rows(RELEASE_DIR / "phase_risk_internal.csv"), RELEASE_DIR / "phase_risk_internal.csv")
    return result


def plot_feature_row_alignment(ax: plt.Axes, source_values: SourceValues) -> None:
    panel = "04_r2_feature_row_alignment"
    safety_path = REPORTS / "audit" / "r2_active_feature_safety_audit.csv"
    safety = pd.read_csv(safety_path)
    release_counts = release_row_counts()
    labels = [TASK_LABELS[task] for task in TASK_ORDER]
    release_values = [release_counts[task][0] for task in TASK_ORDER]
    feature_values = [int(safety[safety["task"] == task]["row_count"].iloc[0]) for task in TASK_ORDER]
    x = np.arange(len(TASK_ORDER))
    width = 0.36
    ax.bar(x - width / 2, release_values, width, color=COLORS["composition"], label="release rows")
    ax.bar(x + width / 2, feature_values, width, color=COLORS["physical"], label="feature rows")
    ax.set_xticks(x, labels, rotation=25, ha="right")
    ax.set_ylabel("rows")
    ax.set_title("Feature row alignment", fontweight="bold", loc="left")
    ax.legend(frameon=False, loc="upper left")
    for task, rel_value, feat_value in zip(TASK_ORDER, release_values, feature_values):
        source_values.add(panel, f"release_rows:{task}", rel_value, "rows", release_counts[task][1], "read final release row count")
        source_values.add(panel, f"feature_rows:{task}", feat_value, "rows", safety_path, "read R2 active feature safety audit row_count")
    clean_axis(ax)


def plot_feature_quality_audit(ax: plt.Axes, source_values: SourceValues) -> None:
    panel = "05_r2_feature_quality_audit"
    safety_path = REPORTS / "audit" / "r2_active_feature_safety_audit.csv"
    safety = pd.read_csv(safety_path)
    release_counts = release_row_counts()
    row_mismatches = 0
    for _, row in safety.iterrows():
        task = str(row["task"])
        if int(row["row_count"]) != int(release_counts.get(task, (0, safety_path))[0]):
            row_mismatches += 1
    metrics = {
        "target leakage": int(safety["target_leakage_name_flag"].astype(str).str.lower().eq("true").sum()),
        "forbidden columns": int(safety["forbidden_active_columns"].fillna("").astype(str).str.len().gt(0).sum()),
        "all-NaN active": int(safety["all_nan_active_columns"].fillna("").astype(str).str.len().gt(0).sum()),
        "nonnumeric active": int(safety["non_numeric_active_columns"].fillna("").astype(str).str.len().gt(0).sum()),
        "row mismatches": row_mismatches,
    }
    x = np.arange(len(metrics))
    ax.bar(x, list(metrics.values()), color=COLORS["qa_pass"], width=0.58)
    ax.set_xticks(x, list(metrics.keys()), rotation=25, ha="right")
    ax.set_ylabel("count")
    ax.set_title("Feature quality audit", fontweight="bold", loc="left")
    ax.set_ylim(0, max(max(metrics.values()) + 1, 1))
    for i, (name, value) in enumerate(metrics.items()):
        ax.text(i, value + 0.03, str(value), ha="center", va="bottom", fontsize=7)
        source_values.add(panel, f"qa_metric:{name}", value, "count", safety_path, "summarize R2 active feature safety audit")
    clean_axis(ax)


def plot_active_vs_inactive_status(ax: plt.Axes, source_values: SourceValues) -> None:
    panel = "06_r2_active_vs_inactive_feature_status"
    data = task_active_counts()
    x = np.arange(len(data))
    width = 0.36
    ax.bar(x - width / 2, data["active"], width, color=COLORS["physical"], label="active")
    ax.bar(x + width / 2, data["inactive"], width, color=COLORS["inactive"], label="inactive")
    ax.set_xticks(x, data["label"], rotation=25, ha="right")
    ax.set_ylabel("features")
    ax.set_title("Active vs inactive feature status", fontweight="bold", loc="left")
    ax.legend(frameon=False, loc="upper right")
    for _, row in data.iterrows():
        source_values.add(panel, f"active_features:{row['task']}", int(row["active"]), "features", row["source"], "read active_feature_manifest.json")
        source_values.add(panel, f"inactive_features:{row['task']}", int(row["inactive"]), "features", row["source"], "read active_feature_manifest.json")
    clean_axis(ax)


def plot_thermo_descriptor_status(ax: plt.Axes, source_values: SourceValues) -> None:
    panel = "07_r2_thermo_descriptor_status"
    task = "performance_hv_regression"
    path = FEATURE_DIR / task / "feature_activation_manifest.csv"
    frame = task_activation(task)
    items = [
        ("ideal entropy", frame["feature_name"].astype(str).str.contains("ideal_configurational_entropy").to_numpy()),
        ("delta_h_mix", frame["feature_name"].astype(str).str.contains("delta_h_mix_kj_mol$|delta_h_mix_kj_mol_strict|delta_h_mix_partial", regex=True).to_numpy()),
        ("omega", frame["feature_name"].astype(str).str.contains("omega_parameter$|omega_parameter_strict|omega_partial", regex=True).to_numpy()),
    ]
    labels = []
    active_values = []
    inactive_values = []
    for label, mask in items:
        subset = frame[mask]
        active = int(subset["active_for_modeling"].astype(str).str.lower().eq("true").sum())
        inactive = int((~subset["active_for_modeling"].astype(str).str.lower().eq("true")).sum())
        labels.append(label)
        active_values.append(active)
        inactive_values.append(inactive)
        source_values.add(panel, f"thermo_active:{label}", active, "features", path, "count representative formal active manifest")
        source_values.add(panel, f"thermo_inactive:{label}", inactive, "features", path, "count representative formal active manifest")
    x = np.arange(len(labels))
    width = 0.36
    ax.bar(x - width / 2, active_values, width, color=COLORS["thermo"], label="active")
    ax.bar(x + width / 2, inactive_values, width, color=COLORS["inactive"], label="inactive/deferred")
    ax.set_xticks(x, labels, rotation=15, ha="right")
    ax.set_ylabel("features")
    ax.set_title("Thermodynamic descriptor status", fontweight="bold", loc="left")
    ax.legend(frameon=False, loc="upper right")
    clean_axis(ax)


def write_contact_sheet() -> Path:
    stems = ["01_r2_active_feature_count_by_task", "02_r2_feature_group_composition", "05_r2_feature_quality_audit"]
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.3), constrained_layout=True)
    for ax, stem in zip(axes, stems):
        ax.imshow(plt.imread(FIG_DIR / f"{stem}.png"))
        ax.axis("off")
    out = FIG_DIR / "08_r2_feature_release_overview_contact_sheet.png"
    fig.savefig(out, format="png", dpi=220, bbox_inches="tight")
    plt.close(fig)
    return out


def write_formal_tables() -> list[Path]:
    outputs: list[Path] = []

    active = task_active_counts()[["task", "label", "active"]].rename(
        columns={"label": "task_label", "active": "active_feature_count"}
    )
    path = REPORT_TABLES / "r2_active_feature_count_by_task.csv"
    active.to_csv(path, index=False)
    outputs.append(path)

    release_counts = release_row_counts()
    safety_path = REPORTS / "audit" / "r2_active_feature_safety_audit.csv"
    safety = pd.read_csv(safety_path)
    rows = []
    for task in TASK_ORDER:
        release_rows = int(release_counts[task][0])
        feature_rows = int(safety[safety["task"] == task]["row_count"].iloc[0])
        rows.append(
            {
                "task": task,
                "task_label": TASK_LABELS[task],
                "release_rows": release_rows,
                "active_feature_rows": feature_rows,
                "difference": feature_rows - release_rows,
            }
        )
    path = REPORT_TABLES / "r2_feature_row_alignment_summary.csv"
    pd.DataFrame(rows).to_csv(path, index=False)
    outputs.append(path)

    qa_rows = feature_quality_summary_rows()
    path = REPORT_TABLES / "r2_feature_quality_audit_summary.csv"
    pd.DataFrame(qa_rows).to_csv(path, index=False)
    outputs.append(path)

    thermo = thermo_status_rows()
    path = REPORT_TABLES / "r2_thermo_descriptor_status_summary.csv"
    pd.DataFrame(thermo).to_csv(path, index=False)
    outputs.append(path)
    return outputs


def feature_quality_summary_rows() -> list[dict[str, Any]]:
    safety_path = REPORTS / "audit" / "r2_active_feature_safety_audit.csv"
    safety = pd.read_csv(safety_path)
    release_counts = release_row_counts()
    row_mismatches = 0
    for _, row in safety.iterrows():
        task = str(row["task"])
        if int(row["row_count"]) != int(release_counts.get(task, (0, safety_path))[0]):
            row_mismatches += 1
    return [
        {
            "metric": "target leakage active features found",
            "count": int(safety["target_leakage_name_flag"].astype(str).str.lower().eq("true").sum()),
            "source_file": rel(safety_path),
        },
        {
            "metric": "forbidden active columns found",
            "count": int(safety["forbidden_active_columns"].fillna("").astype(str).str.len().gt(0).sum()),
            "source_file": rel(safety_path),
        },
        {
            "metric": "all-NaN active columns found",
            "count": int(safety["all_nan_active_columns"].fillna("").astype(str).str.len().gt(0).sum()),
            "source_file": rel(safety_path),
        },
        {
            "metric": "nonnumeric active columns found",
            "count": int(safety["non_numeric_active_columns"].fillna("").astype(str).str.len().gt(0).sum()),
            "source_file": rel(safety_path),
        },
        {
            "metric": "row-count mismatches",
            "count": row_mismatches,
            "source_file": rel(safety_path),
        },
    ]


def thermo_status_rows() -> list[dict[str, Any]]:
    task = "performance_hv_regression"
    path = FEATURE_DIR / task / "feature_activation_manifest.csv"
    frame = task_activation(task)
    specs = [
        ("ideal entropy active", "ideal_configurational_entropy", "active if present in formal manifest"),
        ("delta_h_mix status", "delta_h_mix_kj_mol$|delta_h_mix_kj_mol_strict|delta_h_mix_partial", "deferred until verified binary enthalpy table"),
        ("omega status", "omega_parameter$|omega_parameter_strict|omega_partial", "deferred until verified binary enthalpy table"),
    ]
    rows = []
    for item, pattern, default_reason in specs:
        subset = frame[frame["feature_name"].astype(str).str.contains(pattern, case=False, regex=True)]
        active_count = int(subset["active_for_modeling"].astype(str).str.lower().eq("true").sum())
        inactive_count = int(len(subset) - active_count)
        if active_count and not inactive_count:
            status = "active"
            reason = "deterministic active descriptor"
        elif active_count and inactive_count:
            status = "partially_active"
            reason = default_reason
        else:
            status = "inactive_or_deferred"
            reason = default_reason
        rows.append(
            {
                "item": item,
                "status": status,
                "active_feature_count": active_count,
                "inactive_feature_count": inactive_count,
                "reason_if_deferred": reason,
                "source_file": rel(path),
            }
        )
    return rows


def write_formal_manifest(files: list[Path]) -> pd.DataFrame:
    timestamp = pd.Timestamp.now().isoformat()
    rows = []
    for path in files:
        rows.append(
            {
                "figure_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_files": "reports/figures/r2_formal_source_values.csv",
                "generated_by": "scripts/59_build_r2_formal_feature_package.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "r2_formal_manifest.csv", index=False)
    return manifest


def write_formal_caption() -> None:
    text = """# R2 formal Figure 2 caption draft

Figure 2. Formal active feature architecture. (a) Descriptor-family composition of the frozen active feature views, summarized across unique active feature names. (b) Active feature-group composition by formal task. Active features are deterministic, pre-model descriptors derived from the frozen releases. Feature QA passed with no active target-leakage columns, forbidden columns, all-NaN active columns, nonnumeric active columns, or row-count mismatches. Inactive or deferred descriptors were not used as active model inputs.
"""
    (REPORT_FIG / "r2_formal_caption_draft.md").write_text(text, encoding="utf-8")


def write_formal_methods_text() -> None:
    text = """# R2 formal methods text

For each formal task, the active feature view was built deterministically from the frozen release records and frozen before model selection. Only active features listed in the task-specific active feature manifests were used in formal modeling. The active feature safety audit found no active target-leakage columns, forbidden identifier columns, all-NaN active columns, nonnumeric active columns, or row-count mismatches between release records and active feature views. Enthalpy-derived thermodynamic descriptors requiring an unverified binary enthalpy table were deferred and were not used as active model inputs.
"""
    (REPORT_FIG / "r2_formal_methods_text.md").write_text(text, encoding="utf-8")


def write_formal_revision_notes() -> None:
    text = """# R2 formal feature package revision notes

- Reduced the formal manuscript figure package to the two visually informative panels: descriptor-family composition and feature-group composition.
- Moved all-zero feature QA, row alignment, active feature counts, and thermodynamic descriptor status into supplementary CSV tables.
- Removed formal figures for pass/fail-only audits, perfectly aligned row-count checks, all-zero QA counts, and inactive/deferred status.
- Scientific results were not changed; no feature tables, release files, models, benchmarks, candidates, or experiment plans were modified.
"""
    (REPORT_FIG / "r2_formal_revision_notes.md").write_text(text, encoding="utf-8")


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
                "panel_id": path.stem,
                "file_path": rel(path),
                "file_type": path.suffix.lstrip("."),
                "source_files": "reports/figures/r2_feature_engineering_source_values.csv",
                "generated_by": "scripts/58_build_r2_feature_engineering_figures.py",
                "timestamp": timestamp,
                "sha256_if_practical": sha256(path),
                "status": "created" if path.exists() and path.stat().st_size > 0 else "failed",
            }
        )
    manifest = pd.DataFrame(rows)
    manifest.to_csv(REPORT_FIG / "r2_feature_engineering_manifest.csv", index=False)
    return manifest


def write_caption_draft() -> None:
    text = """# R2 feature-engineering figure caption drafts

## Main Figure 2. Formal active feature release.
Data-only summary of the frozen active feature views used by the formal modeling workflow. The panels report active feature counts by task, active descriptor group composition, descriptor-family composition, and feature-quality audit results. Active features are deterministic, pre-model descriptors derived from the frozen formal releases. The quality audit confirmed no active target-leakage columns, forbidden columns, all-NaN active columns, nonnumeric active columns, or row-count mismatches.

## Supplementary R2 panels.
Feature row alignment compares formal release rows with active feature-view rows. Active versus inactive counts document the frozen feature status by task. The thermodynamic descriptor status panel records that inactive/deferred thermodynamic descriptors were not used as formal model inputs.
"""
    (REPORT_FIG / "r2_feature_engineering_caption_draft.md").write_text(text, encoding="utf-8")


def write_assembly_recommendation() -> None:
    text = """# R2 feature-engineering assembly recommendation

## Main Figure 2

Recommended panels:
- 01 active feature count by task
- 02 feature group composition
- 03 descriptor family composition
- 05 feature quality audit

## Supplementary

Recommended panels:
- 04 feature row alignment
- 06 active vs inactive status
- 07 thermodynamic descriptor status
"""
    (REPORT_FIG / "r2_feature_engineering_assembly_recommendation.md").write_text(text, encoding="utf-8")


def write_revision_notes() -> None:
    text = """# R2 feature-engineering figure revision notes

- Generated clean data-only panels for the formal active feature release.
- Main panels show only active formal feature counts, active group composition, active descriptor-family composition, and formal feature QA.
- Supplementary panels show row alignment, active/inactive status, and thermodynamic deferred status.
- No model training, feature regeneration, candidate scoring, or data mutation was performed.
"""
    (REPORT_FIG / "r2_feature_engineering_revision_notes.md").write_text(text, encoding="utf-8")


def clean_axis(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color=COLORS["grid"], lw=0.45, alpha=0.55)
    ax.tick_params(width=0.6, length=3)


def count_csv_rows(path: Path) -> int:
    return max(sum(1 for _ in path.open("r", encoding="utf-8", errors="ignore")) - 1, 0)


def rel(path: Path | str) -> str:
    if isinstance(path, str):
        return path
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
