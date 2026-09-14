"""Generate experiment, inventory, schema, and source-trace audit tables."""
from __future__ import annotations

import csv
import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

AUDIT_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(AUDIT_DIR))
from POWDER_RECIPE_CALCULATOR import POWDERS, calculate_recipe  # noqa: E402

COMPOSITIONS = {
    "VC-1": {"Fe": 25, "Co": 19, "Ni": 23, "Cr": 23, "Al": 4, "Ti": 6},
    "VC-4": {"Fe": 22, "Co": 21, "Ni": 32, "Cr": 16, "Al": 4, "Ti": 5},
    "VC-5": {"Fe": 24, "Co": 20, "Ni": 23, "Cr": 23, "Al": 4, "Ti": 6},
    "VC-6": {"Fe": 20, "Co": 16, "Ni": 34, "Cr": 24, "Al": 4, "Ti": 2},
}
VALID_VALUES = {
    "VC-4": [372.8, 388.6, 376.6, 380.5, 378.5, 369.0, 359.8, 382.5, 370.9, 388.5,
             370.9, 392.6, 384.5, 382.5, 384.5, 384.5, 386.5, 380.5, 367.9, 376.6],
    "VC-1": [476.5, 473.0, 475.7, 473.9, 467.6, 477.3, 470.5, 470.5, 470.5, 470.5],
}
EXCLUDED_VC1 = [380.5, 413.1, 475.7, 439.5, 430.0]
INITIAL_INVENTORY = {"FeCoNiCr_prealloy": 500.0, "Fe": 100.0, "Co": 100.0, "Ni": 100.0,
                     "Cr": 100.0, "Al": 100.0, "Ti": 100.0}
USER_EXPECTED_AFTER_FOUR = {"FeCoNiCr_prealloy": 208.09, "Fe": 79.64, "Co": 94.67, "Ni": 56.30,
                            "Cr": 85.78, "Al": 92.13, "Ti": 83.41}
LOCKED_USER_RECIPES = {
    "VC-5": {"FeCoNiCr_prealloy": 82.59, "Fe": 4.09, "Co": 0.0, "Ni": 3.22, "Cr": 2.86, "Al": 1.98, "Ti": 5.26},
    "VC-6": {"FeCoNiCr_prealloy": 65.51, "Fe": 4.06, "Co": 0.0, "Ni": 19.18, "Cr": 7.55, "Al": 1.96, "Ti": 1.74},
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def write_measurements() -> None:
    rows = []
    for candidate, values in VALID_VALUES.items():
        for number, value in enumerate(values, start=1):
            rows.append({
                "measurement_id": f"{candidate}_HV02_VALID_{number:02d}",
                "candidate_id": candidate,
                "sample_alias": "A" if candidate == "VC-4" else "B",
                "measurement_type": "hardness_indent",
                "value": value,
                "unit": "HV0.2",
                "test_condition": "HV0.2",
                "valid_for_candidate_summary": True,
                "source": "user-provided experimental data; 2026-07-20 route registration",
                "independence_boundary": "repeat indent; not an independent alloy sample",
            })
    pd.DataFrame(rows).to_csv(AUDIT_DIR / "CURRENT_EXPERIMENTAL_DATA_V1.csv", index=False)
    excluded = [{
        "sample_id": f"VC-1_B_EDGE_{number:02d}", "candidate_id": "VC-1", "value": value,
        "test_condition": "HV0.2", "exclusion_reason": "user-reported edge-affected measurement",
        "source": "user-provided experimental data; 2026-07-20 route registration",
        "exclusion_boundary": "excluded by location/edge status, not because the value is low",
    } for number, value in enumerate(EXCLUDED_VC1, start=1)]
    pd.DataFrame(excluded).to_csv(AUDIT_DIR / "EXCLUDED_MEASUREMENTS_V1.csv", index=False)

    summaries = []
    for candidate, values in VALID_VALUES.items():
        array = np.asarray(values, dtype=float)
        comp = COMPOSITIONS[candidate]
        summaries.append({
            "candidate_id": candidate, **{f"nominal_{el}_at_pct": comp[el] for el in comp},
            "hardness_condition": "HV0.2", "HV0p2_mean": array.mean(), "HV0p2_sample_SD": array.std(ddof=1),
            "HV0p2_median": np.median(array), "HV0p2_min": array.min(), "HV0p2_max": array.max(),
            "HV0p2_CV_percent": 100.0 * array.std(ddof=1) / array.mean(), "HV0p2_n": len(array),
            "alloy_sample_count": 1, "source": "user-provided experimental data",
            "model_comparison_status": "RANK_TREND_ONLY_PENDING_ORIGINAL_HV_LOAD_METADATA",
        })
    pd.DataFrame(summaries).to_csv(AUDIT_DIR / "CANDIDATE_LEVEL_EXPERIMENTAL_SUMMARY_V1.csv", index=False)


def write_schema() -> None:
    measurement_fields = [
        ("measurement_id", "string", "unique measurement/scan/specimen/region ID"),
        ("candidate_id", "string", "nominal candidate ID"),
        ("measurement_type", "enum", "hardness_indent|tensile_specimen|EDS_region|XRD_scan|defect_measurement"),
        ("value", "number_or_text", "raw result"), ("unit", "string", "measurement unit"),
        ("test_condition", "string", "load/test/scan condition"),
        ("valid_for_candidate_summary", "boolean", "candidate-level aggregation inclusion"),
        ("exclusion_reason", "string", "required when excluded"), ("source", "string", "provenance"),
    ]
    candidate_fields = [
        *( (f"nominal_{el}_at_pct", "number", f"nominal {el} atomic percent") for el in COMPOSITIONS["VC-1"] ),
        *( (f"actual_center_{el}_at_pct_mean", "number", f"actual center {el} mean") for el in COMPOSITIONS["VC-1"] ),
        *( (f"actual_center_{el}_at_pct_SD", "number", f"actual center {el} sample SD") for el in COMPOSITIONS["VC-1"] ),
        ("powder_batch", "string", "powder batch/lot"), ("substrate_batch", "string", "substrate batch/lot"),
        ("laser_power", "number", "laser power"), ("scan_speed", "number", "scan speed"),
        ("powder_feed", "number", "powder feed"), ("spot_diameter", "number", "spot diameter"),
        ("overlap", "number", "track overlap"), ("layer_count", "integer", "layer count"),
        ("build_height", "number", "build height"), ("interlayer_strategy", "string", "interlayer strategy"),
        ("center_extraction_height", "number", "center extraction height"),
        ("HV0p2_mean", "number", "candidate-level HV0.2 mean"), ("HV0p2_SD", "number", "sample SD"),
        ("HV0p2_n", "integer", "valid indent count"),
        *( (f"{prop}_{stat}", "number", f"candidate-level {prop} {stat}") for prop in ["YS", "UTS", "EL"] for stat in ["mean", "SD", "n"] ),
        ("fracture_mode", "string", "fracture mode"), ("XRD_phase_labels", "string", "observed XRD labels"),
        ("SEM_BSE_second_phase_descriptors", "string", "descriptive observations"),
        ("crack_status", "string", "crack status"), ("LOF_status", "string", "lack-of-fusion status"),
        ("porosity_isolated_feature_status", "string", "porosity/isolated features"),
        ("manufacturing_feasibility_label", "string", "candidate-level manufacturing feasibility"),
        ("OOD_T5_status", "string", "frozen applicability status"), ("source_provenance", "string", "source/provenance"),
    ]
    rows = [{"table_level": "measurement", "field_name": a, "data_type": b, "definition": c, "required_when_available": True} for a,b,c in measurement_fields]
    rows += [{"table_level": "candidate", "field_name": a, "data_type": b, "definition": c, "required_when_available": True} for a,b,c in candidate_fields]
    pd.DataFrame(rows).to_csv(AUDIT_DIR / "EXPERIMENTAL_MEASUREMENT_SCHEMA.csv", index=False)
    columns = [field[0] for field in candidate_fields]
    pd.DataFrame(columns=["candidate_id", *columns]).to_csv(AUDIT_DIR / "CANDIDATE_LEVEL_DATA_ENTRY_TEMPLATE_V1.csv", index=False)


def write_powder_tables() -> None:
    exact_recipes = {candidate: calculate_recipe(comp).recipe_g for candidate, comp in COMPOSITIONS.items()}
    recipe_rows = []
    for candidate, recipe in exact_recipes.items():
        locked = LOCKED_USER_RECIPES.get(candidate, {})
        row = {"candidate_id": candidate, "batch_mass_g": 100.0, "status": "PROVISIONAL_EQUIATOMIC_PREALLOY",
               "limiting_powder": ";".join(calculate_recipe(COMPOSITIONS[candidate]).limiting_powders)}
        for powder in POWDERS:
            row[f"calculated_{powder}_g"] = recipe[powder]
            row[f"calculated_{powder}_g_rounded_0p01"] = round(recipe[powder], 2)
            row[f"user_locked_{powder}_g"] = locked.get(powder, np.nan)
            row[f"locked_minus_calculated_g"] = locked.get(powder, np.nan) - round(recipe[powder], 2) if powder in locked else np.nan
        row["calculated_total_g"] = sum(recipe.values())
        row["user_locked_total_g"] = sum(locked.values()) if locked else np.nan
        recipe_rows.append(row)
    pd.DataFrame(recipe_rows).to_csv(AUDIT_DIR / "POWDER_RECIPES_FIXED_QUEUE.csv", index=False)

    inventory = INITIAL_INVENTORY.copy()
    ledger = []
    for powder in POWDERS:
        ledger.append({"sequence": 0, "transaction": "INITIAL_PURCHASE", "powder": powder,
                       "change_g": inventory[powder], "remaining_g": inventory[powder],
                       "accounting_basis": "purchased mass", "status": "recorded"})
    for sequence, candidate in enumerate(["VC-1", "VC-4", "VC-5", "VC-6"], start=1):
        recipe = exact_recipes[candidate]
        for powder in POWDERS:
            inventory[powder] -= recipe[powder]
            ledger.append({"sequence": sequence, "transaction": f"CONSUME_{candidate}_100G", "powder": powder,
                           "change_g": -recipe[powder], "remaining_g": inventory[powder],
                           "accounting_basis": "unrounded theoretical recipe; complete mixed batch consumed",
                           "status": "PROVISIONAL_EQUIATOMIC_PREALLOY"})
    for powder in POWDERS:
        ledger.append({"sequence": 5, "transaction": "USER_EXPECTED_ROUNDED_SNAPSHOT", "powder": powder,
                       "change_g": np.nan, "remaining_g": USER_EXPECTED_AFTER_FOUR[powder],
                       "accounting_basis": "user-provided expected provisional inventory after rounded recipes",
                       "status": "verified_within_0p02g_rounding_tolerance" if abs(inventory[powder] - USER_EXPECTED_AFTER_FOUR[powder]) <= 0.021 else "mismatch"})
    pd.DataFrame(ledger).to_csv(AUDIT_DIR / "POWDER_INVENTORY_LEDGER.csv", index=False)


def write_queue() -> None:
    rows = [
        (1, "VC-1", "Fe25Co19Ni23Cr23Al4Ti6", "phase-safe validation anchor", "fixed", 100, "provisional recipe consumed", "fabricated", "HV0.2 complete", "pending", "pending", "pending", "pending", "fixed validation/calibration anchor"),
        (2, "VC-4", "Fe22Co21Ni32Cr16Al4Ti5", "ductility-safe/phase-compatible validation anchor", "fixed", 100, "provisional recipe consumed", "fabricated", "HV0.2 complete", "pending", "pending", "pending", "pending", "fixed validation/calibration anchor"),
        (3, "VC-5", "Fe24Co20Ni23Cr23Al4Ti6", "near-domain local perturbation", "fixed next", 100, "locked provisional", "not fabricated", "pending", "pending", "pending", "pending", "pending", "fixed validation/calibration anchor"),
        (4, "VC-6", "Fe20Co16Ni34Cr24Al4Ti2", "ductility-preserving validation", "fixed next", 100, "locked provisional", "not fabricated", "pending", "pending", "pending", "pending", "pending", "fixed validation/calibration anchor"),
        (5, "AL-CAL1", "pending", "adaptive calibration candidate", "adaptive after first four", 100, "pending dry-run/user review", "not fabricated", "pending", "pending", "pending", "pending", "pending", "adaptive information/calibration point"),
        (6, "AL-OPT1", "pending", "prospective balanced candidate", "after five complete candidates", 100, "withheld; readiness blocked", "not fabricated", "pending", "pending", "pending", "pending", "pending", "withheld prospective validation point"),
    ]
    columns = ["queue_order", "candidate_id", "nominal_composition", "candidate_role", "selection_stage", "batch_mass_g",
               "powder_recipe_status", "fabrication_status", "HV_status", "EDS_status", "XRD_status", "tensile_status",
               "fractography_status", "model_use"]
    queue = pd.DataFrame(rows, columns=columns)
    queue["notes"] = "Independent experimental-feedback route; original seven-VC mainline unchanged"
    queue.to_csv(AUDIT_DIR / "VALIDATION_QUEUE_V1.csv", index=False)


def write_source_trace() -> None:
    sources = [
        ("reports/candidate_grid.csv", "candidate source", "75,885-row grid and actual generation constraints"),
        ("configs/candidate_space.yaml", "config", "actual broad candidate-space constraints and 1 at.% step"),
        ("src/hea_v7/candidate_space.py", "script", "candidate generation implementation"),
        ("reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv", "frozen predictions", "nominal raw task responses and domain fields"),
        ("reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv", "frozen derived table", "T1--T5, Pareto rank, best profile, domain status"),
        ("reports/derived_rep_cand_v1/08_PARETO_FRONT_ASSIGNMENT.csv", "frozen Pareto", "protected Pareto source"),
        ("reports/derived_rep_cand_v1/09_REFERENCE_PROFILE_SCALARIZATION.csv", "frozen profiles", "protected profile source"),
        ("manuscript/workflow_audits/s4_4_validation_composition_lineage_audit_20260610/", "audit", "seven-VC lineage and candidate-ID mapping"),
        ("user attachment pasted-text.txt", "user record", "HV0.2 measurements, powder inventory, route requirements"),
    ]
    rows = []
    for path_text, source_type, use in sources:
        path = REPO_ROOT / path_text if not path_text.startswith("user attachment") else None
        rows.append({"source_path": path_text, "source_type": source_type, "used_for": use,
                     "exists": path.exists() if path else True, "sha256": sha256(path) if path and path.is_file() else "directory_or_user_record",
                     "modified": False, "notes": "read-only source"})
    pd.DataFrame(rows).to_csv(AUDIT_DIR / "SOURCE_TRACE_MAP.csv", index=False)


def main() -> None:
    write_measurements()
    write_schema()
    write_powder_tables()
    write_queue()
    write_source_trace()


if __name__ == "__main__":
    main()
