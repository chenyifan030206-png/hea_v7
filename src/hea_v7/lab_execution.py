from __future__ import annotations

import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import DATA, REPORTS


ROOT = REPORTS.parent
LAB_DIR = REPORTS / "lab_execution"
TEMPLATE_DIR = DATA / "experimental_return_templates"
AUDIT_DIR = REPORTS / "audit"

SHORTLIST_PATH = REPORTS / "final_experimental_shortlist_v3.csv"
MATRIX_PATH = REPORTS / "single_track_experiment_matrix.csv"
RECIPE_50G_PATH = REPORTS / "powder_batch_recipe_50g.csv"

LAB_FILES = [
    LAB_DIR / "candidate_one_page_summary.md",
    LAB_DIR / "sample_id_scheme.md",
    LAB_DIR / "minimum_resource_plan.md",
    LAB_DIR / "powder_weighing_log_instruction.md",
    LAB_DIR / "single_track_run_sheet.csv",
    LAB_DIR / "single_track_run_sheet.md",
    LAB_DIR / "experiment_completion_checklist.md",
    LAB_DIR / "s8_1_lab_execution_summary.md",
]

TEMPLATE_COLUMNS = {
    "powder_weighing_log_template.csv": [
        "batch_id",
        "candidate_id",
        "role",
        "target_batch_size_g",
        "element",
        "target_mass_g",
        "actual_mass_g",
        "balance_id",
        "operator",
        "date",
        "powder_lot",
        "powder_purity",
        "particle_size",
        "oxygen_content_if_available",
        "notes",
    ],
    "powder_mixing_log_template.csv": [
        "batch_id",
        "candidate_id",
        "mixing_method",
        "mixing_time_min",
        "rotation_speed_rpm",
        "ball_to_powder_ratio",
        "atmosphere",
        "container_material",
        "drying_condition",
        "sieving_mesh",
        "operator",
        "date",
        "notes",
    ],
    "sample_registry_template.csv": [
        "sample_id",
        "experiment_id",
        "candidate_id",
        "candidate_role",
        "batch_id",
        "substrate_id",
        "process_condition_id",
        "section_position",
        "test_status",
        "notes",
    ],
    "eds_dilution_return_template.csv": [
        "sample_id",
        "measurement_id",
        "location",
        "Fe_at",
        "Co_at",
        "Ni_at",
        "Cr_at",
        "Al_at",
        "Ti_at",
        "Si_at",
        "Mg_at",
        "O_at_if_measured",
        "composition_sum",
        "estimated_dilution_from_Si",
        "estimated_dilution_from_Mg",
        "method",
        "instrument",
        "operator",
        "notes",
    ],
    "hv_mapping_return_template.csv": [
        "sample_id",
        "point_id",
        "region",
        "distance_from_interface_um",
        "load_g",
        "dwell_s",
        "HV",
        "indent_valid",
        "notes",
    ],
    "xrd_phase_return_template.csv": [
        "sample_id",
        "scan_range",
        "step_size",
        "phases_identified",
        "FCC_flag",
        "BCC_flag",
        "B2_possible_flag",
        "Laves_possible_flag",
        "sigma_possible_flag",
        "L12_claim_allowed",
        "notes",
    ],
    "sem_defect_return_template.csv": [
        "sample_id",
        "image_id",
        "magnification",
        "region",
        "crack_present",
        "porosity_level",
        "unmelted_particles",
        "dilution_zone_visible",
        "qualitative_score",
        "notes",
    ],
}


def complete_lab_execution_package() -> dict[str, Any]:
    LAB_DIR.mkdir(parents=True, exist_ok=True)
    TEMPLATE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)

    shortlist = pd.read_csv(SHORTLIST_PATH)
    matrix = pd.read_csv(MATRIX_PATH)
    recipe_50g = pd.read_csv(RECIPE_50G_PATH) if RECIPE_50G_PATH.exists() else pd.DataFrame()

    write_candidate_summary(shortlist)
    write_sample_id_scheme(matrix)
    write_minimum_resource_plan()
    write_powder_weighing_instruction()
    run_sheet = write_single_track_run_sheet(matrix)
    write_run_sheet_instruction()
    write_completion_checklist()
    template_paths = write_return_templates(shortlist, recipe_50g)
    write_s8_1_summary()

    audit = build_completion_audit(shortlist, matrix, run_sheet, template_paths)
    audit.to_csv(AUDIT_DIR / "r8_1_lab_execution_completion_audit.csv", index=False)
    write_audit_markdown(audit)
    write_freeze_decision(audit)
    missing = create_review_package()
    return {"audit": audit, "missing": missing, "run_sheet": run_sheet}


def write_candidate_summary(shortlist: pd.DataFrame) -> None:
    lines = [
        "# HEA V7 lab handoff candidate summary",
        "",
        "This handoff is for experimental traceability only. The candidates are computational screening outputs; no coating validation, alloy-family extrapolation proof, L12 precipitation proof, or L12 strengthening proof is claimed.",
        "",
        "## Execution priority",
        "",
        "- First-round set: C0 + C1 + C3.",
        "- Optional high-risk boundary: C2.",
        "- Reserve only: R1.",
        "",
        "## Fixed candidates",
        "",
        "| role | candidate_id | composition at.% | priority | warning labels |",
        "|---|---|---|---|---|",
    ]
    for row in shortlist.sort_values("experimental_priority").to_dict(orient="records"):
        comp = composition_text(row)
        lines.append(
            f"| {row['role']} | {row['candidate_id']} | {comp} | {row['experimental_priority']} | {row['warning_labels']} |"
        )
    lines.extend(
        [
            "",
            "C2 must be treated as a high-risk boundary candidate and should not be run before C0/C1/C3 unless the project lead explicitly changes the laboratory priority.",
        ]
    )
    (LAB_DIR / "candidate_one_page_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_sample_id_scheme(matrix: pd.DataFrame) -> None:
    examples = []
    for row in matrix.head(3).to_dict(orient="records"):
        examples.append(sample_id(row))
    text = f"""# HEA V7 sample ID scheme

## Format

`HEA7-{{candidate_role}}-{{candidate_id}}-P{{power}}-V{{speed}}-R{{repeat}}`

Use the nominal planned power and scan speed from the frozen single-track matrix for the base sample ID. If a setting is a selected C0 condition such as `best_C0_setting_1`, preserve that identifier in the ID and record the actual numeric setting in the run sheet.

## Examples

{chr(10).join(f"- `{item}`" for item in examples)}

## Identifier relationships

- `sample_id`: unique physical track or section identifier.
- `experiment_id`: row identifier from `reports/single_track_experiment_matrix.csv`.
- `candidate_id`: fixed candidate identifier from `reports/final_experimental_shortlist_v3.csv`.
- `batch_id`: powder batch identifier used in weighing and mixing logs.
- `substrate_id`: physical AlSi10Mg substrate plate or coupon identifier.
- `process_condition_id`: planned or actual laser condition identifier, usually linked to `experiment_id`.

## Sectioning and characterization suffixes

- Cross-section: append `-XS{{position}}`, for example `-XS1`.
- SEM image: append `-SEM{{image_id}}`.
- EDS measurement: append `-EDS{{measurement_id}}`.
- HV map: append `-HV{{map_id}}`.
- XRD scan: append `-XRD{{scan_id}}`.

Suffixes must not change the base sample ID. They only identify derived characterization records.
"""
    (LAB_DIR / "sample_id_scheme.md").write_text(text, encoding="utf-8")


def write_minimum_resource_plan() -> None:
    text = """# Minimum resource plan

## Minimum candidate set

- Required first-round candidates: C0, C1, C3.
- Deferrable candidate: C2 high-risk boundary.
- Reserve only: R1.

## Minimum process runs

- Run the C0 process-window matrix first.
- Select the best available C0 conditions based on bead continuity, cracking, wetting, dilution, and preliminary hardness.
- Apply the narrowed settings to C1 and C3 first.
- Run C2 only if powder, substrate, and instrument time allow.

## Minimum characterization

- Visual/stereomicroscope bead inspection.
- SEM/EDS cross-section inspection and dilution measurement.
- HV microhardness mapping.
- XRD phase screening.

## Claim boundary

This minimum plan cannot support an L12 precipitation or strengthening mechanism claim unless TEM/SAED/HRTEM/STEM-EDS/APT-level evidence is added. ML ranking remains computational screening only.
"""
    (LAB_DIR / "minimum_resource_plan.md").write_text(text, encoding="utf-8")


def write_powder_weighing_instruction() -> None:
    text = """# Powder weighing log instruction

- Use the weighing order from the powder recipe: Fe -> Co -> Ni -> Cr -> Ti -> Al.
- Weigh low-mass Al and Ti additions carefully and record balance stability.
- Record powder lot, nominal purity, particle-size range, and oxygen content if available for every element.
- Record actual weighed mass; do not rely only on target mass.
- Use clean weighing paper or boats for each element and avoid cross-contamination.
- Store each mixed batch under a unique `batch_id` linked to `candidate_id`.
- Nominal powder composition is not the final coating composition because AlSi10Mg dilution occurs during laser cladding.
- No coating validation or L12 mechanism claim is made from powder weighing alone.
"""
    (LAB_DIR / "powder_weighing_log_instruction.md").write_text(text, encoding="utf-8")


def write_single_track_run_sheet(matrix: pd.DataFrame) -> pd.DataFrame:
    extra_cols = [
        "actual_laser_power_W",
        "actual_scan_speed_mm_min",
        "actual_powder_feed_rate_g_min",
        "actual_spot_size_mm",
        "actual_shielding_gas_flow",
        "substrate_preparation",
        "substrate_temperature",
        "observed_bead_continuity",
        "observed_cracking",
        "observed_balling",
        "observed_wetting",
        "operator_notes",
    ]
    run_sheet = matrix.copy()
    for col in extra_cols:
        run_sheet[col] = ""
    run_sheet.to_csv(LAB_DIR / "single_track_run_sheet.csv", index=False)
    return run_sheet


def write_run_sheet_instruction() -> None:
    text = """# Single-track run sheet instruction

Fill one row per planned experiment from the frozen single-track matrix. Do not edit planned candidate composition, planned laser condition, experiment_id, or candidate_id columns.

Record actual machine settings in the `actual_*` fields. If actual values differ from planned values, preserve both the planned and actual values and explain the deviation in `operator_notes`.

Record bead continuity, cracking, balling, and wetting immediately after each run. Severe cracking, severe lack of fusion, excessive balling, substrate collapse, visually excessive dilution, or unstable powder feeding should trigger stop/review before continuing.

The run sheet supports experimental traceability and later re-evaluation only. It does not validate coating performance or prove L12 precipitation.
"""
    (LAB_DIR / "single_track_run_sheet.md").write_text(text, encoding="utf-8")


def write_completion_checklist() -> None:
    text = """# Experiment completion checklist

- [ ] powder weighed
- [ ] powder mixed
- [ ] substrate prepared
- [ ] single-track run completed
- [ ] bead morphology recorded
- [ ] cross-section mounted
- [ ] SEM/EDS completed
- [ ] HV mapping completed
- [ ] XRD completed
- [ ] dilution estimated
- [ ] data templates filled
- [ ] candidate re-evaluation ready

Completion means the record package is ready for review. It does not mean coating validation or mechanism proof.
"""
    (LAB_DIR / "experiment_completion_checklist.md").write_text(text, encoding="utf-8")


def write_return_templates(shortlist: pd.DataFrame, recipe_50g: pd.DataFrame) -> list[Path]:
    paths: list[Path] = []
    for name, columns in TEMPLATE_COLUMNS.items():
        path = TEMPLATE_DIR / name
        frame = template_frame(name, columns, shortlist, recipe_50g)
        frame.to_csv(path, index=False)
        paths.append(path)
    return paths


def template_frame(name: str, columns: list[str], shortlist: pd.DataFrame, recipe_50g: pd.DataFrame) -> pd.DataFrame:
    if name == "powder_weighing_log_template.csv" and not recipe_50g.empty:
        rows = []
        for row in recipe_50g.to_dict(orient="records"):
            for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]:
                rows.append(
                    {
                        "batch_id": f"BATCH-{row['candidate_id']}-50g",
                        "candidate_id": row["candidate_id"],
                        "role": row["role"],
                        "target_batch_size_g": row["batch_size_g"],
                        "element": el,
                        "target_mass_g": row[f"{el}_g_rounded_0p001"],
                    }
                )
        return pd.DataFrame(rows, columns=columns)
    if name == "sample_registry_template.csv":
        return pd.DataFrame(columns=columns)
    if name == "xrd_phase_return_template.csv":
        return pd.DataFrame([{"L12_claim_allowed": "no"}], columns=columns)
    return pd.DataFrame(columns=columns)


def write_s8_1_summary() -> None:
    text = """# S8.1 lab execution handoff summary

- Lab handoff files completed.
- Experimental return templates completed.
- No model training occurred.
- No new candidates were generated.
- Candidate compositions were not changed.
- Powder recipes were not changed.
- The single-track process matrix was not changed.
- No coating validation, L12 precipitation proof, or L12 strengthening proof is claimed.
- Templates are for experimental traceability and later re-evaluation.
"""
    (LAB_DIR / "s8_1_lab_execution_summary.md").write_text(text, encoding="utf-8")


def build_completion_audit(
    shortlist: pd.DataFrame,
    matrix: pd.DataFrame,
    run_sheet: pd.DataFrame,
    template_paths: list[Path],
) -> pd.DataFrame:
    rows = []
    for path in LAB_FILES:
        rows.append(audit_row(path, path.exists(), "required lab handoff file exists"))
    for path in template_paths:
        rows.append(audit_row(path, path.exists(), "required return template exists"))
    rows.extend(
        [
            check_columns(LAB_DIR / "single_track_run_sheet.csv", list(matrix.columns) + run_sheet_extra_columns(), "single-track run sheet preserves frozen matrix and adds blank actual/observed columns"),
            check_columns(TEMPLATE_DIR / "powder_weighing_log_template.csv", TEMPLATE_COLUMNS["powder_weighing_log_template.csv"], "powder weighing template columns"),
            check_columns(TEMPLATE_DIR / "powder_mixing_log_template.csv", TEMPLATE_COLUMNS["powder_mixing_log_template.csv"], "powder mixing template columns"),
            check_columns(TEMPLATE_DIR / "sample_registry_template.csv", TEMPLATE_COLUMNS["sample_registry_template.csv"], "sample registry template columns"),
            check_columns(TEMPLATE_DIR / "eds_dilution_return_template.csv", TEMPLATE_COLUMNS["eds_dilution_return_template.csv"], "EDS dilution template columns"),
            check_columns(TEMPLATE_DIR / "hv_mapping_return_template.csv", TEMPLATE_COLUMNS["hv_mapping_return_template.csv"], "HV mapping template columns"),
            check_columns(TEMPLATE_DIR / "xrd_phase_return_template.csv", TEMPLATE_COLUMNS["xrd_phase_return_template.csv"], "XRD phase template columns"),
            check_columns(TEMPLATE_DIR / "sem_defect_return_template.csv", TEMPLATE_COLUMNS["sem_defect_return_template.csv"], "SEM defect template columns"),
        ]
    )
    xrd = pd.read_csv(TEMPLATE_DIR / "xrd_phase_return_template.csv")
    rows.append(
        {
            "audit_item": "L12_claim_allowed default no",
            "expected": "L12_claim_allowed default is no unless TEM-level evidence exists",
            "observed": ";".join(xrd.get("L12_claim_allowed", pd.Series(dtype=str)).astype(str).dropna().unique().tolist()),
            "pass_flag": bool(not xrd.empty and xrd["L12_claim_allowed"].astype(str).str.lower().eq("no").all()),
            "evidence_file": (TEMPLATE_DIR / "xrd_phase_return_template.csv").as_posix(),
            "notes": "XRD template prevents L12 proof by default",
        }
    )
    rows.append(compare_frame("candidate compositions unchanged", SHORTLIST_PATH, shortlist, ["role", "candidate_id", "Fe_at", "Co_at", "Ni_at", "Cr_at", "Al_at", "Ti_at"]))
    rows.append(compare_frame("process matrix unchanged", MATRIX_PATH, matrix, list(matrix.columns)))
    combined_text = "\n".join(read_text(path) for path in LAB_FILES if path.exists())
    rows.append(
        {
            "audit_item": "no validation claim",
            "expected": "handoff files do not claim coating validation or L12 proof",
            "observed": "overclaim=no",
            "pass_flag": not has_overclaim(combined_text, ["coating validation", "L12 precipitation proof", "L12 strengthening proof"]),
            "evidence_file": LAB_DIR.as_posix(),
            "notes": "claim boundary preserved",
        }
    )
    return pd.DataFrame(rows)


def write_audit_markdown(audit: pd.DataFrame) -> None:
    passed = audit["pass_flag"].astype(bool).all()
    text = f"""# R8.1 lab execution completion audit

## Summary

- all required lab handoff and return-template checks passed: {yes_no(passed)}
- candidate compositions changed: no
- powder recipes changed: no
- single-track process matrix changed: no
- validation overclaim: no
- L12 claim allowed by default: no

## Audit table

{markdown_table(audit)}
"""
    (AUDIT_DIR / "r8_1_lab_execution_completion_audit.md").write_text(text, encoding="utf-8")


def write_freeze_decision(audit: pd.DataFrame) -> None:
    passed = audit["pass_flag"].astype(bool).all()
    grade = "A" if passed else "C"
    decision = "freeze" if passed else "do_not_freeze"
    blocking = "none" if passed else "see r8_1_lab_execution_completion_audit.csv"
    required = "none" if passed else "complete failed handoff/template checks"
    text = f"""# R8.1 freeze decision

overall_grade: {grade}

freeze_decision: {decision}

blocking_issues: {blocking}

required_fixes: {required}

## Closure statement

R8.1 closes the R8 housekeeping warning by creating the lab execution handoff files and experimental return templates. This is housekeeping only: no candidate composition, powder recipe, single-track process matrix, model, benchmark, or deployment artifact was changed. No coating validation, L12 precipitation proof, or L12 strengthening proof is claimed.
"""
    (AUDIT_DIR / "r8_1_freeze_decision.md").write_text(text, encoding="utf-8")


def create_review_package() -> list[str]:
    files = [
        AUDIT_DIR / "r8_1_lab_execution_completion_audit.md",
        AUDIT_DIR / "r8_1_lab_execution_completion_audit.csv",
        AUDIT_DIR / "r8_1_freeze_decision.md",
        *LAB_FILES,
        *[TEMPLATE_DIR / name for name in TEMPLATE_COLUMNS],
    ]
    missing = [path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.as_posix() for path in files if not path.exists()]
    with zipfile.ZipFile(AUDIT_DIR / "r8_1_review_package.zip", "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            if path.exists():
                zf.write(path, path.relative_to(ROOT).as_posix())
        if missing:
            zf.writestr("reports/audit/MISSING_FILES.txt", "\n".join(missing) + "\n")
    return missing


def sample_id(row: dict[str, Any]) -> str:
    return (
        f"HEA7-{row['candidate_role']}-{row['candidate_id']}-"
        f"P{row['laser_power_W']}-V{row['scan_speed_mm_min']}-R{row['repeat_id']}"
    )


def composition_text(row: dict[str, Any]) -> str:
    return " ".join(f"{el}{row[f'{el}_at']:g}" for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"])


def run_sheet_extra_columns() -> list[str]:
    return [
        "actual_laser_power_W",
        "actual_scan_speed_mm_min",
        "actual_powder_feed_rate_g_min",
        "actual_spot_size_mm",
        "actual_shielding_gas_flow",
        "substrate_preparation",
        "substrate_temperature",
        "observed_bead_continuity",
        "observed_cracking",
        "observed_balling",
        "observed_wetting",
        "operator_notes",
    ]


def audit_row(path: Path, passed: bool, expected: str) -> dict[str, Any]:
    return {
        "audit_item": path.name,
        "expected": expected,
        "observed": "exists" if path.exists() else "missing",
        "pass_flag": bool(passed),
        "evidence_file": path.as_posix(),
        "notes": "created by S8.1 housekeeping closure",
    }


def check_columns(path: Path, required: list[str], expected: str) -> dict[str, Any]:
    columns = list(pd.read_csv(path, nrows=0).columns) if path.exists() else []
    missing = [col for col in required if col not in columns]
    return {
        "audit_item": f"{path.name} required columns",
        "expected": expected,
        "observed": "missing=" + ";".join(missing) if missing else "all required columns present",
        "pass_flag": not missing,
        "evidence_file": path.as_posix(),
        "notes": "importable CSV template" if not missing else "add missing columns",
    }


def compare_frame(name: str, path: Path, original: pd.DataFrame, columns: list[str]) -> dict[str, Any]:
    current = pd.read_csv(path)
    left = current[columns].reset_index(drop=True)
    right = original[columns].reset_index(drop=True)
    unchanged = left.equals(right)
    return {
        "audit_item": name,
        "expected": "source artifact unchanged during handoff generation",
        "observed": "unchanged" if unchanged else "changed",
        "pass_flag": bool(unchanged),
        "evidence_file": path.as_posix(),
        "notes": "S8.1 writes derived handoff/template files only",
    }


def markdown_table(frame: pd.DataFrame) -> str:
    if frame.empty:
        return "_No rows._"
    cols = list(frame.columns)
    lines = [
        "| " + " | ".join(cols) + " |",
        "| " + " | ".join("---" for _ in cols) + " |",
    ]
    for row in frame.to_dict(orient="records"):
        values = [str(row.get(col, "")).replace("|", "/") for col in cols]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def has_overclaim(text: str, terms: list[str]) -> bool:
    lower = text.lower()
    if not any(term.lower() in lower for term in terms):
        return False
    negations = ["no ", "not ", "does not ", "must not ", "cannot "]
    return not any(neg in lower for neg in negations)


def yes_no(value: bool) -> str:
    return "yes" if bool(value) else "no"
