from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from hea_v7.composition import element_set_signature, parse_formula
from hea_v7.contracts import DATASET, REPORTS, ROOT


BRIDGE_DIR = DATASET / "bridge"
OUT_DIR = REPORTS / "bridge_transfer"
RELEASE_DIR = ROOT / "data" / "releases"
PRIMARY_PATH = BRIDGE_DIR / "bridge_primary_records_final.csv"
SUPPORT_PATH = BRIDGE_DIR / "bridge_support_records_final.csv"
PRIMARY_SUMMARY_PATH = BRIDGE_DIR / "bridge_primary_records_final_summary.json"
SUPPORT_TRACE_PATH = BRIDGE_DIR / "bridge_support_trace_final.jsonl"

LABEL_COLUMNS = ["hardness_hv", "ys_mpa", "uts_mpa", "elong_pct"]
TEXT_LABEL_COLUMNS = ["phase_text", "microstructure_text"]
PROCESS_COLUMNS = {
    "laser power": ["laser_power_raw"],
    "scan speed": ["scan_speed_raw"],
    "powder feed rate": ["powder_feed_raw"],
    "spot size": ["laser_spot_size_raw", "spot_size_raw"],
    "overlap ratio": ["overlap_ratio", "overlap_ratio_raw"],
    "shielding gas": ["shielding_gas", "shielding_gas_raw"],
    "heat treatment": ["heat_treatment_raw"],
    "substrate": ["substrate_raw", "substrate_norm"],
    "dilution": ["dilution", "dilution_raw", "dilution_pct"],
    "cladding layer thickness": ["cladding_layer_thickness", "layer_thickness_raw", "coating_thickness_raw"],
    "process family": ["process_family"],
    "laser_cladding vs DED indicator": ["process_family"],
}
FORMAL_TRAINING_FILES = [
    ROOT / "configs" / "data_contract.yaml",
    REPORTS / "audit" / "r1_release_source_role_audit.csv",
]


def run_bridge_transfer_audit() -> dict[str, Any]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    primary = read_csv(PRIMARY_PATH)
    support = read_csv(SUPPORT_PATH)

    inventory = build_inventory(primary, support)
    label_coverage = build_label_coverage(primary, support)
    label_semantics = build_label_semantics(primary)
    process_audit = build_process_descriptor_audit(primary, support)
    composition_audit = build_composition_domain_audit(primary, support)
    use_cases = build_use_case_decision_matrix(label_coverage, label_semantics, process_audit, composition_audit)

    inventory.to_csv(OUT_DIR / "bridge_inventory.csv", index=False)
    label_coverage.to_csv(OUT_DIR / "bridge_label_coverage.csv", index=False)
    label_semantics.to_csv(OUT_DIR / "bridge_label_semantics_audit.csv", index=False)
    process_audit.to_csv(OUT_DIR / "bridge_process_descriptor_audit.csv", index=False)
    composition_audit.to_csv(OUT_DIR / "bridge_composition_domain_audit.csv", index=False)
    use_cases.to_csv(OUT_DIR / "bridge_use_case_decision_matrix.csv", index=False)

    zero_shot = zero_shot_decision(label_semantics, composition_audit)
    write_report(inventory, label_coverage, label_semantics, process_audit, composition_audit, use_cases, zero_shot)
    return {
        "inventory": inventory,
        "label_coverage": label_coverage,
        "label_semantics": label_semantics,
        "process_audit": process_audit,
        "composition_audit": composition_audit,
        "use_cases": use_cases,
        "zero_shot": zero_shot,
    }


def build_inventory(primary: pd.DataFrame, support: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for name, path, frame, source_type in [
        ("primary", PRIMARY_PATH, primary, "direct_extracted_primary"),
        ("support", SUPPORT_PATH, support, "support_only_secondary_or_context"),
    ]:
        process_counts = value_counts_text(frame, "process_family")
        substrate_col = first_existing(frame, ["substrate_norm", "substrate_raw"])
        substrate_counts = value_counts_text(frame, substrate_col) if substrate_col else {}
        doi_col = first_existing(frame, ["doi", "provenance_ref", "source_pdf", "source_file"])
        source_counts = value_counts_text(frame, doi_col) if doi_col else {}
        duplicate_count = int(frame.duplicated().sum()) if not frame.empty else 0
        grouping_cols = [col for col in ["doi", "paper_id", "source_pdf", "source_file", "batch_id", "source_batch", "provenance_ref"] if col in frame.columns]
        rows.append(
            {
                "bridge_file": path.name,
                "record_group": name,
                "row_count": len(frame),
                "column_count": len(frame.columns),
                "source_type": source_type,
                "laser_cladding_count": int(process_counts.get("laser_cladding", 0)),
                "DED_count": int(process_counts.get("ded", 0)),
                "other_process_count": int(len(frame) - process_counts.get("laser_cladding", 0) - process_counts.get("ded", 0)),
                "substrate_counts": json.dumps(substrate_counts, ensure_ascii=False, sort_keys=True),
                "source_or_DOI_count": len(source_counts),
                "duplicate_count": duplicate_count,
                "source_batch_grouping_available": bool(grouping_cols),
                "available_grouping_columns": ";".join(grouping_cols),
            }
        )
    if PRIMARY_SUMMARY_PATH.exists():
        summary = json.loads(PRIMARY_SUMMARY_PATH.read_text(encoding="utf-8"))
        rows.append(
            {
                "bridge_file": PRIMARY_SUMMARY_PATH.name,
                "record_group": "primary_summary",
                "row_count": int(summary.get("total_rows", 0)),
                "column_count": len(summary),
                "source_type": "summary_json",
                "laser_cladding_count": int(summary.get("process_counts", {}).get("laser_cladding", 0)),
                "DED_count": int(summary.get("process_counts", {}).get("ded", 0)),
                "other_process_count": 0,
                "substrate_counts": "",
                "source_or_DOI_count": "",
                "duplicate_count": "",
                "source_batch_grouping_available": "",
                "available_grouping_columns": "",
            }
        )
    return pd.DataFrame(rows)


def build_label_coverage(primary: pd.DataFrame, support: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for name, path, frame, status in [
        ("primary", PRIMARY_PATH, primary, "direct_label_candidate"),
        ("support", SUPPORT_PATH, support, "support_only"),
    ]:
        row = {
            "record_group": name,
            "source_file": rel(path),
            "row_count": len(frame),
            "direct_label_vs_support_status": status,
        }
        for col in LABEL_COLUMNS + TEXT_LABEL_COLUMNS:
            row[f"{col}_non_null_count"] = non_null_count(frame, col)
        row["corrosion_or_wear_label_non_null_count"] = count_matching_non_null(frame, ["corrosion", "wear"])
        rows.append(row)
    return pd.DataFrame(rows)


def build_label_semantics(primary: pd.DataFrame) -> pd.DataFrame:
    rows = []
    if primary.empty:
        return pd.DataFrame(rows)
    hv = pd.to_numeric(primary.get("hardness_hv", pd.Series(dtype=float)), errors="coerce")
    hv_rows = primary[hv.notna()].copy()
    hv_rows["_hardness_hv_numeric"] = hv[hv.notna()].to_numpy()
    for idx, row in hv_rows.iterrows():
        quote = str(row.get("quote_text", ""))
        lower = quote.lower()
        method = classify_hardness_method(lower)
        location = classify_hardness_location(lower)
        load_available = any(token in lower for token in ["hv0.", "hv 0.", "load", "gf", "kgf", "n load"])
        in_range = 20 <= float(row["_hardness_hv_numeric"]) <= 2000
        unit_ok = bool(row.get("unit_norm_ok", True))
        semantic_valid = bool(in_range and unit_ok and method == "vickers_or_microhardness" and location != "unspecified" and load_available)
        rows.append(
            {
                "row_index": idx,
                "paper_id": row.get("paper_id", ""),
                "doi": row.get("doi", ""),
                "hardness_hv": float(row["_hardness_hv_numeric"]),
                "unit_consistency": "normalized_HV" if unit_ok else "unit_warning",
                "hardness_method_class": method,
                "coating_location_class": location,
                "load_or_test_method_available": load_available,
                "outside_20_2000_HV_flag": not in_range,
                "source_group": first_nonempty(row, ["doi", "paper_id", "source_file", "batch_id"]),
                "semantically_valid_for_zero_shot": semantic_valid,
                "reason": semantic_reason(method, location, load_available, in_range, unit_ok),
            }
        )
    frame = pd.DataFrame(rows)
    if not frame.empty and "source_group" in frame.columns:
        stats = frame.groupby("source_group")["hardness_hv"].agg(["count", "mean", "std"]).reset_index()
        stats = stats.rename(columns={"count": "source_hv_count", "mean": "source_hv_mean", "std": "source_hv_std"})
        frame = frame.merge(stats, on="source_group", how="left")
    return frame


def build_process_descriptor_audit(primary: pd.DataFrame, support: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for group, path, frame in [("primary", PRIMARY_PATH, primary), ("support", SUPPORT_PATH, support)]:
        for descriptor, cols in PROCESS_COLUMNS.items():
            existing = [col for col in cols if col in frame.columns]
            if existing:
                present_mask = pd.Series(False, index=frame.index)
                for col in existing:
                    present_mask = present_mask | frame[col].notna() & frame[col].astype(str).str.strip().ne("")
                non_null = int(present_mask.sum())
            else:
                non_null = 0
            missing = len(frame) - non_null
            rows.append(
                {
                    "record_group": group,
                    "source_file": rel(path),
                    "descriptor": descriptor,
                    "columns_found": ";".join(existing),
                    "row_count": len(frame),
                    "non_null_count": non_null,
                    "missing_count": missing,
                    "missing_fraction": round(missing / len(frame), 6) if len(frame) else 1.0,
                    "usable_for_transfer": non_null >= max(25, int(0.6 * len(frame))) if descriptor in {"laser power", "scan speed", "process family", "substrate"} else non_null >= max(20, int(0.5 * len(frame))),
                }
            )
    return pd.DataFrame(rows)


def build_composition_domain_audit(primary: pd.DataFrame, support: pd.DataFrame) -> pd.DataFrame:
    formal_sets = formal_element_sets()
    rows = []
    candidate_elements = {"Fe", "Co", "Ni", "Cr", "Al", "Ti"}
    for group, path, frame in [("primary", PRIMARY_PATH, primary), ("support", SUPPORT_PATH, support)]:
        formula_col = first_existing(frame, ["alloy_formula_norm", "alloy_formula_raw", "alloy_formula"])
        for idx, row in frame.iterrows():
            formula = row.get(formula_col, "") if formula_col else ""
            parsed = parse_formula(formula)
            elements = set(parsed.fractions)
            signature = element_set_signature(parsed.fractions) if parsed.parse_ok else ""
            rows.append(
                {
                    "record_group": group,
                    "source_file": rel(path),
                    "row_index": idx,
                    "formula_column": formula_col or "",
                    "formula": formula,
                    "parse_ok": parsed.parse_ok,
                    "n_elements": len(elements),
                    "composition_sum": parsed.composition_sum,
                    "composition_sum_valid": bool(parsed.parse_ok and abs(parsed.composition_sum - 1.0) < 1e-6),
                    "contains_Fe": "Fe" in elements,
                    "contains_Co": "Co" in elements,
                    "contains_Ni": "Ni" in elements,
                    "contains_Cr": "Cr" in elements,
                    "contains_Al": "Al" in elements,
                    "contains_Ti": "Ti" in elements,
                    "other_elements": ";".join(sorted(elements - candidate_elements)),
                    "within_FeCoNiCrAlTi_element_set": bool(elements and elements <= candidate_elements),
                    "exact_element_set_overlap_with_formal_release": signature in formal_sets,
                    "OOD_distance_against_formal_active_domain": "not_computed",
                    "OOD_distance_note": "Formal active feature domain distance was not computed because this audit does not regenerate active features or call models.",
                }
            )
    return pd.DataFrame(rows)


def build_use_case_decision_matrix(
    label_coverage: pd.DataFrame,
    semantics: pd.DataFrame,
    process_audit: pd.DataFrame,
    composition_audit: pd.DataFrame,
) -> pd.DataFrame:
    primary = label_coverage[label_coverage["record_group"] == "primary"].iloc[0]
    hv_count = int(primary["hardness_hv_non_null_count"])
    ys_count = int(primary["ys_mpa_non_null_count"])
    uts_count = int(primary["uts_mpa_non_null_count"])
    el_count = int(primary["elong_pct_non_null_count"])
    semantic_valid_hv = int(semantics["semantically_valid_for_zero_shot"].sum()) if not semantics.empty else 0
    parse_ok = int(composition_audit[(composition_audit["record_group"] == "primary") & (composition_audit["parse_ok"] == True)].shape[0])
    process_core = process_audit[(process_audit["record_group"] == "primary") & (process_audit["descriptor"].isin(["laser power", "scan speed", "powder feed rate", "substrate", "process family"]))]
    usable_core = int(process_core["usable_for_transfer"].sum()) if not process_core.empty else 0
    source_groups = bridge_source_group_count()

    rows = [
        use_case_row(
            "formal supervised coating model",
            "not_recommended",
            f"Only {hv_count} HV, {ys_count} YS, {uts_count} UTS, and {el_count} elongation direct primary labels with heterogeneous processes; source-level validation would be underpowered.",
            "Do not merge with formal training; require controlled coating dataset with consistent labels and process metadata.",
            100,
            "Prospective source-held-out or experiment-held-out validation before formal modeling.",
        ),
        use_case_row(
            "bridge-HV zero-shot external test",
            "not_recommended" if semantic_valid_hv < 25 or parse_ok < 25 else "possible_with_caveat",
            f"{hv_count} numeric HV records exist, but only {semantic_valid_hv} meet strict semantic criteria requiring HV method, coating location, and load/test availability.",
            "Use only as audit branch; no tuning; report semantic exclusions; avoid candidate validation claims.",
            25,
            "Frozen deployment prediction only; report MAE/RMSE/R2/Spearman and bias if semantic criteria are met.",
        ),
        use_case_row(
            "bridge-HV residual calibration",
            "not_recommended" if semantic_valid_hv < 40 or source_groups < 4 else "possible_with_caveat",
            f"Residual calibration needs more semantically consistent HV labels and source groups; current strict-valid HV count is {semantic_valid_hv}, source groups ~{source_groups}.",
            "LOOCV or leave-source-out only; calibration branch must remain separate from sealed main models.",
            40,
            "Affine or Bayesian residual calibration with LOOCV and leave-source-out where groups permit.",
        ),
        use_case_row(
            "bridge-process model",
            "not_recommended" if usable_core < 4 else "possible_with_caveat",
            f"Only {usable_core}/5 core process descriptors meet minimal usability in primary records.",
            "Require structured process fields and consistent units before supervised process modeling.",
            80,
            "Leave-source-out process-property modeling after process descriptors are normalized.",
        ),
        use_case_row(
            "bridge-phase model",
            "not_recommended",
            f"Primary phase text count is {int(primary['phase_text_non_null_count'])}; support text is contextual and not direct labels.",
            "Do not treat narrative phase/microstructure text as formal phase labels without manual curation.",
            80,
            "Manual label curation with experimental phase evidence and source-held-out validation.",
        ),
        use_case_row(
            "bridge as internal support only",
            "recommended",
            "Bridge records are useful target-domain context for processability, substrate/process vocabulary, and motivation, but not formal calibration.",
            "Keep separate from formal training; cite as audited support evidence only.",
            0,
            "Internal evidence audit and future prospective experiment planning.",
        ),
    ]
    return pd.DataFrame(rows)


def zero_shot_decision(semantics: pd.DataFrame, composition_audit: pd.DataFrame) -> dict[str, Any]:
    valid_hv = int(semantics["semantically_valid_for_zero_shot"].sum()) if not semantics.empty else 0
    parse_ok = int(composition_audit[(composition_audit["record_group"] == "primary") & (composition_audit["parse_ok"] == True)].shape[0])
    interface_available = (ROOT / "outputs" / "deployment" / "prediction_interface" / "deployment_manifest.json").exists()
    if valid_hv >= 25 and parse_ok >= 25 and interface_available:
        return {
            "performed": False,
            "reason": "criteria appear close, but this audit does not have a verified bridge-to-active-feature conversion path without generating new modeling inputs; zero-shot intentionally not run.",
        }
    return {
        "performed": False,
        "reason": f"strict criteria not met: semantically_valid_hv={valid_hv}, composition_parse_ok_primary={parse_ok}, deployment_interface_available={interface_available}.",
    }


def write_report(
    inventory: pd.DataFrame,
    label_coverage: pd.DataFrame,
    semantics: pd.DataFrame,
    process_audit: pd.DataFrame,
    composition_audit: pd.DataFrame,
    use_cases: pd.DataFrame,
    zero_shot: dict[str, Any],
) -> None:
    primary_cov = label_coverage[label_coverage["record_group"] == "primary"].iloc[0]
    support_cov = label_coverage[label_coverage["record_group"] == "support"].iloc[0]
    valid_hv = int(semantics["semantically_valid_for_zero_shot"].sum()) if not semantics.empty else 0
    hv_count = int(primary_cov["hardness_hv_non_null_count"])
    process_primary = process_audit[process_audit["record_group"] == "primary"].copy()
    parse_ok_primary = int(composition_audit[(composition_audit["record_group"] == "primary") & (composition_audit["parse_ok"] == True)].shape[0])
    feconicralti_overlap = int(composition_audit[(composition_audit["record_group"] == "primary") & (composition_audit["within_FeCoNiCrAlTi_element_set"] == True)].shape[0])
    text = f"""# Bridge Transfer Feasibility Audit

## Scope

This is a branch-only audit. The sealed main ML workflow remains unchanged. Bridge records are not added to formal performance training, deployment models, benchmark artifacts, candidate ranking, or experiment plans.

## Inventory summary

- Primary bridge records: {int(inventory[inventory['record_group'] == 'primary']['row_count'].iloc[0])}
- Support-only bridge records: {int(inventory[inventory['record_group'] == 'support']['row_count'].iloc[0])}
- Primary process split: laser cladding = {int(inventory[inventory['record_group'] == 'primary']['laser_cladding_count'].iloc[0])}, DED = {int(inventory[inventory['record_group'] == 'primary']['DED_count'].iloc[0])}

## Label coverage

- Primary hardness HV labels: {hv_count}
- Primary YS labels: {int(primary_cov['ys_mpa_non_null_count'])}
- Primary UTS labels: {int(primary_cov['uts_mpa_non_null_count'])}
- Primary elongation labels: {int(primary_cov['elong_pct_non_null_count'])}
- Support records remain support-only; support direct numeric labels are not promoted.

## Label semantics

Numeric HV coverage is not equivalent to transfer-ready label semantics. Strict semantic validity requiring normalized HV, plausible value range, identifiable Vickers/microhardness method, coating location, and load/test availability yields {valid_hv} HV records. This is insufficient for zero-shot validation or residual calibration under the current safeguards.

## Process descriptor usability

Core process fields remain sparse or heterogeneous. Primary descriptor usability counts are summarized in `bridge_process_descriptor_audit.csv`; structured process calibration would require normalized laser power, scan speed, powder feed rate, spot size, substrate, dilution, and heat-treatment metadata.

## Composition/domain overlap

- Primary compositions parsed: {parse_ok_primary}
- Primary records within Fe-Co-Ni-Cr-Al-Ti element set: {feconicralti_overlap}
- Formal active-domain OOD distance was not computed because this audit does not regenerate active features or call models.

## Use-case decision

See `bridge_use_case_decision_matrix.csv`. The recommended current use is internal target-domain support evidence. Bridge-HV zero-shot validation and residual calibration are not recommended until label semantics and process descriptors are strengthened.

## Optional zero-shot HV test

- Performed: {yes_no(zero_shot['performed'])}
- Reason: {zero_shot['reason']}

## Final decision language

Bridge data are audited target-domain evidence, not formal performance training. They may motivate a future branch for domain-shift quantification or residual calibration after semantic/manual curation, but they do not validate final FeCoNiCrAlTi/AlSi10Mg coating candidates. Target laser-cladding experiments remain mandatory.
"""
    (OUT_DIR / "bridge_transfer_feasibility_report.md").write_text(text, encoding="utf-8")


def formal_element_sets() -> set[str]:
    signatures: set[str] = set()
    release = RELEASE_DIR / "performance_hv_regression.csv"
    if release.exists():
        frame = pd.read_csv(release)
        if "element_set_signature" in frame.columns:
            signatures |= set(frame["element_set_signature"].dropna().astype(str))
        elif "formula" in frame.columns:
            signatures |= {element_set_signature(parse_formula(v).fractions) for v in frame["formula"]}
    return signatures


def bridge_source_group_count() -> int:
    primary = read_csv(PRIMARY_PATH)
    col = first_existing(primary, ["doi", "paper_id", "source_file", "batch_id"])
    if not col:
        return 0
    return int(primary[col].dropna().astype(str).nunique())


def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path) if path.exists() else pd.DataFrame()


def value_counts_text(frame: pd.DataFrame, col: str | None) -> dict[str, int]:
    if not col or col not in frame.columns:
        return {}
    return {str(k).strip().lower(): int(v) for k, v in frame[col].fillna("missing").value_counts().to_dict().items()}


def non_null_count(frame: pd.DataFrame, col: str) -> int:
    if col not in frame.columns:
        return 0
    return int(frame[col].notna().sum())


def count_matching_non_null(frame: pd.DataFrame, terms: list[str]) -> int:
    cols = [col for col in frame.columns if any(term in col.lower() for term in terms)]
    if not cols:
        return 0
    mask = pd.Series(False, index=frame.index)
    for col in cols:
        mask = mask | frame[col].notna()
    return int(mask.sum())


def first_existing(frame: pd.DataFrame, cols: list[str]) -> str | None:
    for col in cols:
        if col in frame.columns:
            return col
    return None


def first_nonempty(row: pd.Series, cols: list[str]) -> str:
    for col in cols:
        if col in row.index and pd.notna(row.get(col)) and str(row.get(col)).strip():
            return str(row.get(col))
    return ""


def classify_hardness_method(text: str) -> str:
    if "nano" in text:
        return "nanoindentation"
    if "vickers" in text or " hv" in f" {text}" or "microhardness" in text or "hardness" in text:
        return "vickers_or_microhardness"
    return "unspecified"


def classify_hardness_location(text: str) -> str:
    if any(token in text for token in ["coating", "clad", "cladding", "surface", "cross-section", "cross section"]):
        return "coating_or_clad"
    if "substrate" in text:
        return "substrate_or_interface"
    return "unspecified"


def semantic_reason(method: str, location: str, load_available: bool, in_range: bool, unit_ok: bool) -> str:
    reasons = []
    if not unit_ok:
        reasons.append("unit normalization warning")
    if not in_range:
        reasons.append("outside 20-2000 HV")
    if method != "vickers_or_microhardness":
        reasons.append(f"method {method}")
    if location == "unspecified":
        reasons.append("coating location unspecified")
    if not load_available:
        reasons.append("load/test method unavailable")
    return "; ".join(reasons) if reasons else "strict semantic criteria met"


def use_case_row(
    use_case: str,
    decision: str,
    reason: str,
    safeguards: str,
    minimum_count: int,
    protocol: str,
) -> dict[str, Any]:
    return {
        "use_case": use_case,
        "decision": decision,
        "reason": reason,
        "required_safeguards": safeguards,
        "minimum_valid_sample_count": minimum_count,
        "suggested_validation_protocol": protocol,
    }


def yes_no(value: bool) -> str:
    return "yes" if bool(value) else "no"


def rel(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except Exception:
        return path.as_posix()
