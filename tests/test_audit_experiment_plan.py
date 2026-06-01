from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

import pandas as pd


def test_r8_audit_reports_exist() -> None:
    audit_dir = Path("reports/audit")
    expected = [
        "r8_experiment_plan_audit.md",
        "r8_experiment_plan_audit.csv",
        "r8_powder_recipe_audit.csv",
        "r8_shortlist_execution_audit.csv",
        "r8_single_track_matrix_audit.csv",
        "r8_dilution_measurement_audit.csv",
        "r8_characterization_claim_audit.csv",
        "r8_lab_execution_template_audit.csv",
        "r8_experimental_risk_register_audit.csv",
        "r8_reviewer_risk_register.md",
        "r8_freeze_decision.md",
        "r8_review_package.zip",
    ]
    for name in expected:
        assert (audit_dir / name).exists()


def test_r8_shortlist_execution_and_priority() -> None:
    audit = pd.read_csv("reports/audit/r8_shortlist_execution_audit.csv")
    assert audit["audit_status"].eq("pass").all()
    must = audit[audit["role"].isin(["C0_baseline", "C1_mechanism_centered_balanced", "C3_dilution_robust_fallback"])]
    assert must["must_do_flag"].str.lower().eq("yes").all()
    c2 = audit[audit["role"].eq("C2_high_hardness_boundary")].iloc[0]
    assert c2["must_do_flag"] == "no"
    assert "high_risk_boundary_candidate" in c2["warning_labels"]
    r1 = audit[audit["role"].eq("R1_optional_reserve")].iloc[0]
    assert "reserve_candidate" in r1["warning_labels"]


def test_r8_powder_recipe_traceability() -> None:
    audit = pd.read_csv("reports/audit/r8_powder_recipe_audit.csv")
    assert audit["audit_status"].eq("pass").all()
    assert audit["wt_conversion_valid"].eq("yes").all()
    assert audit["recipe_50g_present"].eq("yes").all()
    assert audit["recipe_100g_present"].eq("yes").all()
    assert audit["nominal_equals_final_overclaim_flag"].eq("no").all()
    assert (audit["mass_sum_50g"].sub(50.0).abs() <= 1e-6).all()
    assert (audit["mass_sum_100g"].sub(100.0).abs() <= 1e-6).all()


def test_r8_single_track_and_dilution_audits_pass() -> None:
    single = pd.read_csv("reports/audit/r8_single_track_matrix_audit.csv")
    dilution = pd.read_csv("reports/audit/r8_dilution_measurement_audit.csv")
    assert single["pass_flag"].astype(bool).all()
    assert "total experiment count" in set(single["audit_item"])
    assert dilution["pass_flag"].astype(bool).all()
    assert "nominal powder not coating" in set(dilution["item"])


def test_r8_characterization_risk_freeze_and_package() -> None:
    char = pd.read_csv("reports/audit/r8_characterization_claim_audit.csv")
    risks = pd.read_csv("reports/audit/r8_experimental_risk_register_audit.csv")
    assert char["audit_status"].eq("pass").all()
    assert char["test_or_claim"].str.contains("TEM/SAED/HRTEM/STEM-EDS/APT", regex=False).any()
    assert risks["audit_status"].eq("pass").all()
    text = Path("reports/audit/r8_freeze_decision.md").read_text(encoding="utf-8")
    assert "blocking_issues: none" in text
    assert "freeze_decision: freeze_with_caveat" in text or "freeze_decision: freeze" in text
    with ZipFile("reports/audit/r8_review_package.zip") as zf:
        names = set(zf.namelist())
    assert "reports/audit/r8_freeze_decision.md" in names
    assert "reports/final_experimental_shortlist_v3.csv" in names
