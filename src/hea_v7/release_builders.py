from __future__ import annotations

import hashlib
from collections import Counter
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.composition import (
    add_composition_metadata,
    add_composition_metadata_from_formula,
    parse_element_fraction_columns,
    parse_formula,
    parse_numbered_element_columns,
)
from hea_v7.contracts import DATA, DATASET, REPORTS, ensure_output_dirs, load_yaml, reviewer_guardrail_text
from hea_v7.io import read_table, write_markdown
from hea_v7.phase_labels import PHASE_LABELS, map_phase_labels, normalize_phase_text


MPEA = DATASET / "MPEA_dataset.csv"

TARGET_COLUMNS = {
    "HV": "PROPERTY: HV",
    "YS": "PROPERTY: YS (MPa)",
    "UTS": "PROPERTY: UTS (MPa)",
    "Elongation": "PROPERTY: Elongation (%)",
}
PHYSICAL_FILTERS = {
    "HV": (20.0, 1500.0),
    "YS": (20.0, 4000.0),
    "UTS": (50.0, 4000.0),
    "Elongation": (0.0, 100.0),
}


def build_performance_releases() -> dict[str, Any]:
    ensure_output_dirs()
    labels_cfg = load_yaml(Path("configs") / "labels.yaml")
    raw = read_table(MPEA)
    base = pd.DataFrame(
        {
            "source_file": MPEA.name,
            "source_dataset": "MPEA_dataset",
            "source_row_id": raw.index.astype(int),
            "reference_id": raw.get("IDENTIFIER: Reference ID"),
            "doi": raw.get("REFERENCE: doi"),
            "year": raw.get("REFERENCE: year"),
            "title": raw.get("REFERENCE: title"),
            "processing_method": raw.get("PROPERTY: Processing method"),
            "test_temperature": raw.get("PROPERTY: Test temperature ($^\\circ$C)"),
            "formula": raw.get("FORMULA"),
            "phase_text": raw.get("PROPERTY: Microstructure"),
        }
    )
    base = add_composition_metadata_from_formula(base, "formula")

    cleaning_rows: list[dict[str, Any]] = []
    thresholds: dict[str, float] = {}
    row_counts: dict[str, int] = {}

    hv = target_frame(base, raw, "HV")
    hv.to_csv(DATA / "releases" / "performance_hv_regression.csv", index=False)
    row_counts["performance_hv_regression"] = len(hv)

    task_specs = {
        "performance_hv_high_cls": ("HV", "hv_high_cls"),
        "performance_ys_high_cls": ("YS", "ys_high_cls"),
        "performance_uts_high_cls": ("UTS", "uts_high_cls"),
        "performance_elong_good_cls": ("Elongation", "elong_good_cls"),
    }
    for output_name, (target, label_key) in task_specs.items():
        frame = target_frame(base, raw, target)
        cfg = labels_cfg["classification_thresholds"][label_key]
        threshold = float(frame["target_value"].quantile(float(cfg["quantile"])))
        thresholds[label_key] = threshold
        frame["label"] = (frame["target_value"] >= threshold).astype(int)
        frame["label_name"] = label_key
        if label_key == "elong_good_cls":
            frame["label_sensitivity_el_ge_20"] = (frame["target_value"] >= 20.0).astype(int)
        frame.to_csv(DATA / "releases" / f"{output_name}.csv", index=False)
        row_counts[output_name] = len(frame)

    for target in TARGET_COLUMNS:
        before = len(raw)
        frame = target_frame(base, raw, target)
        cleaning_rows.append(
            {
                "target": target,
                "source_file": MPEA.name,
                "input_rows": before,
                "valid_rows_after_physical_filter": len(frame),
                "filter": f"{PHYSICAL_FILTERS[target][0]} to {PHYSICAL_FILTERS[target][1]}",
                "outlier_policy": "No residual-based outlier deletion.",
            }
        )
    pd.DataFrame(cleaning_rows).to_csv(REPORTS / "target_cleaning_log.csv", index=False)
    write_markdown(
        REPORTS / "performance_release_summary.md",
        "Performance release summary",
        [
            "- Source: `dataset/MPEA_dataset.csv` only.",
            "- Main data mode: `record_mode`.",
            "- Exact duplicate rows only are removed.",
            "- Residual-based outlier deletion is not used.",
            "",
            "Rows per task:",
            *[f"- {task}: {count}" for task, count in row_counts.items()],
            "",
            "Predeclared numerical thresholds:",
            *[f"- {name}: {value:.6g}" for name, value in thresholds.items()],
            "",
            "Sensitivity modes recorded as planned but not used for model training:",
            "- aggregate_mode",
            "- room_temp_mode",
            "- all_temp_with_feature_mode",
        ],
    )
    write_reviewer_reports()
    return {"row_counts": row_counts, "thresholds": thresholds}


def target_frame(base: pd.DataFrame, raw: pd.DataFrame, target: str) -> pd.DataFrame:
    low, high = PHYSICAL_FILTERS[target]
    out = base.copy()
    out["target_name"] = target
    out["target_value"] = pd.to_numeric(raw[TARGET_COLUMNS[target]], errors="coerce")
    out = out[out["parse_ok"] & out["target_value"].between(low, high, inclusive="both")].copy()
    out["row_id"] = [stable_row_id("performance", target, idx) for idx in out["source_row_id"]]
    out = out.drop_duplicates()
    return out.reset_index(drop=True)


def stable_row_id(prefix: str, task: str, idx: object) -> str:
    text = f"{prefix}|{task}|{idx}"
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]


def build_phase_releases() -> dict[str, Any]:
    ensure_output_dirs()
    rows: list[pd.DataFrame] = []
    mapping_rows: list[dict[str, Any]] = []
    source_counts: dict[str, int] = {}

    for source_name, builder in [
        ("2021-08-03-HEA_dataset (1).xlsx", phase_from_2021_xlsx),
        ("HEA Phase DataSet v1d.csv", phase_from_hea_phase_v1d),
        ("Training Data.csv", phase_from_training_data),
        ("MPEA_dataset.csv", phase_from_mpea),
    ]:
        frame = builder()
        source_counts[source_name] = len(frame)
        rows.append(frame)
        for label in PHASE_LABELS:
            mapping_rows.append(
                {
                    "source_file": source_name,
                    "standard_label": label,
                    "mapping_rule": "text evidence; unknown used where source evidence is insufficient",
                }
            )

    release = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
    release = release.drop_duplicates().reset_index(drop=True)
    release.to_csv(DATA / "releases" / "phase_risk_internal.csv", index=False)

    pd.DataFrame(mapping_rows).to_csv(REPORTS / "phase_label_mapping.csv", index=False)
    counts = []
    for label in PHASE_LABELS:
        series = pd.to_numeric(release[label], errors="coerce")
        counts.append(
            {
                "label": label,
                "positive": int((series == 1).sum()),
                "negative": int((series == 0).sum()),
                "unknown": int(series.isna().sum()),
            }
        )
    count_df = pd.DataFrame(counts)
    count_df.to_csv(REPORTS / "phase_class_counts.csv", index=False)
    write_markdown(
        REPORTS / "phase_release_summary.md",
        "Phase release summary",
        [
            "- Internal experimental phase release: `data/releases/phase_risk_internal.csv`.",
            "- Absence of B2/L12 text is not automatically treated as negative when no IM substructure field exists.",
            "",
            "Rows per source:",
            *[f"- {source}: {count}" for source, count in source_counts.items()],
            "",
            "Labels:",
            *[f"- {label}" for label in PHASE_LABELS],
        ],
    )
    write_markdown(
        REPORTS / "external_phase_source_report.md",
        "External phase source report",
        [
            "- No external Mendeley/Data in Brief source included: no enabled official URL or local file configured.",
            "- No COD'HEM source included: no official CSV/JSON export configured.",
            "- Dynamic webpages were not scraped.",
        ],
    )
    write_reviewer_reports()
    return {"source_counts": source_counts, "class_counts": counts, "external_included": False}


def phase_base(source_file: str, source_dataset: str, row_ids, formulas, parsed, text, has_im_field: bool):
    base = pd.DataFrame(
        {
            "source_file": source_file,
            "source_dataset": source_dataset,
            "source_row_id": list(row_ids),
            "formula": list(formulas),
            "phase_evidence_text": list(text),
        }
    )
    base = add_composition_metadata(base, parsed)
    label_df = pd.DataFrame([map_phase_labels(t, has_im_field) for t in base["phase_evidence_text"]])
    base = pd.concat([base, label_df], axis=1)
    base["row_id"] = [
        stable_row_id("phase", source_dataset, idx) for idx in base["source_row_id"].astype(str)
    ]
    return base[base["parse_ok"]].reset_index(drop=True)


def phase_from_mpea() -> pd.DataFrame:
    raw = read_table(MPEA)
    parsed = [parse_formula(value) for value in raw["FORMULA"]]
    text = [
        normalize_phase_text(row.get("PROPERTY: Microstructure"), row.get("PROPERTY: BCC/FCC/other"))
        for _, row in raw.iterrows()
    ]
    return phase_base(MPEA.name, "MPEA_dataset", raw.index, raw["FORMULA"], parsed, text, False)


def phase_from_hea_phase_v1d() -> pd.DataFrame:
    path = DATASET / "HEA Phase DataSet v1d.csv"
    raw = read_table(path)
    element_cols = [
        col
        for col in raw.columns
        if str(col) in {"Al", "Co", "Cr", "Fe", "Ni", "Cu", "Mn", "Ti", "V", "Nb", "Mo", "Zr", "Hf", "Ta", "W", "C", "Mg", "Zn", "Si", "Re", "N", "Sc", "Li", "Sn", "Be"}
    ]
    parsed = [parse_element_fraction_columns(row, element_cols) for _, row in raw.iterrows()]
    text = [
        normalize_phase_text(
            row.get("Microstructure_"),
            row.get("Multiphase"),
            row.get("IM_Structure"),
            row.get("Microstructure"),
            row.get("Phases"),
        )
        for _, row in raw.iterrows()
    ]
    formula_col = "Alloy " if "Alloy " in raw.columns else "Alloy"
    formulas = raw[formula_col] if formula_col in raw.columns else ["" for _ in range(len(raw))]
    return phase_base(path.name, "HEA_Phase_DataSet_v1d", raw.index, formulas, parsed, text, True)


def phase_from_training_data() -> pd.DataFrame:
    path = DATASET / "Training Data.csv"
    raw = read_table(path)
    parsed = [parse_numbered_element_columns(row, 8) for _, row in raw.iterrows()]
    formulas = ["" for _ in range(len(raw))]
    text = [
        normalize_phase_text(row.get("Microstructure"), row.get("IM Compound"))
        for _, row in raw.iterrows()
    ]
    return phase_base(path.name, "Training_Data", raw.index, formulas, parsed, text, True)


def phase_from_2021_xlsx() -> pd.DataFrame:
    path = DATASET / "2021-08-03-HEA_dataset (1).xlsx"
    raw = read_table(path)
    parsed = [parse_formula(value) for value in raw["Alloy"]]
    text = [normalize_phase_text(row.get("S_Phase"), row.get("Phase")) for _, row in raw.iterrows()]
    return phase_base(path.name, "HEA_2021_08_03", raw.index, raw["Alloy"], parsed, text, False)


def write_reviewer_reports() -> None:
    text = reviewer_guardrail_text().splitlines()
    write_markdown(REPORTS / "reviewer_data_card.md", "Reviewer data card", text)
    write_markdown(
        REPORTS / "duplicate_and_conflict_report.md",
        "Duplicate and conflict report",
        [
            *text,
            "",
            "- Exact duplicate rows are removed in release builders.",
            "- Conflicting labels are retained as record-level evidence for later benchmark governance, not resolved by model outcomes.",
        ],
    )
    write_markdown(REPORTS / "data_contract_report.md", "Data contract report", text)
