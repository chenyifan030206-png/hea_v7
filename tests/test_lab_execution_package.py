from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

import pandas as pd


LAB = Path("reports/lab_execution")
TEMPLATES = Path("data/experimental_return_templates")
AUDIT = Path("reports/audit")


def test_lab_handoff_files_exist() -> None:
    expected = [
        LAB / "candidate_one_page_summary.md",
        LAB / "sample_id_scheme.md",
        LAB / "minimum_resource_plan.md",
        LAB / "powder_weighing_log_instruction.md",
        LAB / "single_track_run_sheet.csv",
        LAB / "single_track_run_sheet.md",
        LAB / "experiment_completion_checklist.md",
        LAB / "s8_1_lab_execution_summary.md",
    ]
    for path in expected:
        assert path.exists()


def test_return_templates_exist_and_have_required_columns() -> None:
    required = {
        "powder_weighing_log_template.csv": ["batch_id", "candidate_id", "element", "actual_mass_g"],
        "powder_mixing_log_template.csv": ["batch_id", "candidate_id", "mixing_method"],
        "sample_registry_template.csv": ["sample_id", "experiment_id", "candidate_id", "process_condition_id"],
        "eds_dilution_return_template.csv": ["sample_id", "Fe_at", "Si_at", "estimated_dilution_from_Si"],
        "hv_mapping_return_template.csv": ["sample_id", "point_id", "HV", "indent_valid"],
        "xrd_phase_return_template.csv": ["sample_id", "phases_identified", "L12_claim_allowed"],
        "sem_defect_return_template.csv": ["sample_id", "image_id", "crack_present"],
    }
    for name, columns in required.items():
        path = TEMPLATES / name
        assert path.exists()
        header = list(pd.read_csv(path, nrows=0).columns)
        for col in columns:
            assert col in header


def test_single_track_run_sheet_preserves_matrix_and_adds_blank_fields() -> None:
    matrix = pd.read_csv("reports/single_track_experiment_matrix.csv")
    run_sheet = pd.read_csv(LAB / "single_track_run_sheet.csv", keep_default_na=False)
    assert len(run_sheet) == len(matrix)
    assert run_sheet[list(matrix.columns)].astype(str).equals(matrix.astype(str))
    for col in [
        "actual_laser_power_W",
        "actual_scan_speed_mm_min",
        "actual_powder_feed_rate_g_min",
        "observed_cracking",
        "operator_notes",
    ]:
        assert col in run_sheet.columns
        assert run_sheet[col].eq("").all()


def test_claim_boundaries_and_xrd_default() -> None:
    xrd = pd.read_csv(TEMPLATES / "xrd_phase_return_template.csv", keep_default_na=False)
    assert not xrd.empty
    assert xrd["L12_claim_allowed"].str.lower().eq("no").all()
    combined = "\n".join(
        (LAB / name).read_text(encoding="utf-8")
        for name in [
            "candidate_one_page_summary.md",
            "minimum_resource_plan.md",
            "s8_1_lab_execution_summary.md",
        ]
    ).lower()
    assert "no coating validation" in combined
    assert "no validation claim" in combined or "no coating validation" in combined
    assert "no l12" in combined or "cannot support an l12" in combined


def test_r8_1_audit_and_review_package() -> None:
    audit = pd.read_csv(AUDIT / "r8_1_lab_execution_completion_audit.csv")
    assert audit["pass_flag"].astype(bool).all()
    text = (AUDIT / "r8_1_freeze_decision.md").read_text(encoding="utf-8")
    assert "overall_grade: A" in text
    assert "freeze_decision: freeze" in text
    assert "blocking_issues: none" in text
    with ZipFile(AUDIT / "r8_1_review_package.zip") as zf:
        names = set(zf.namelist())
    assert "reports/audit/r8_1_freeze_decision.md" in names
    assert "reports/lab_execution/candidate_one_page_summary.md" in names
    assert "data/experimental_return_templates/xrd_phase_return_template.csv" in names
