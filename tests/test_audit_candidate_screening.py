from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

import pandas as pd


def test_r7_audit_reports_exist() -> None:
    audit_dir = Path("reports/audit")
    expected = [
        "r7_candidate_screening_audit.md",
        "r7_candidate_screening_audit.csv",
        "r7_strict_gate_and_triage_audit.csv",
        "r7_abnormal_ratio_control_audit.csv",
        "r7_virtual_alloy_constraint_audit.csv",
        "r7_candidate_shortlist_audit.csv",
        "r7_dilution_risk_audit.csv",
        "r7_candidate_claim_boundary_audit.csv",
        "r7_reviewer_risk_register.md",
        "r7_freeze_decision.md",
        "r7_review_package.zip",
    ]
    for name in expected:
        assert (audit_dir / name).exists()


def test_r7_strict_gate_and_triage_pass() -> None:
    audit = pd.read_csv("reports/audit/r7_strict_gate_and_triage_audit.csv")
    assert audit["pass_flag"].astype(bool).all()
    assert audit["audit_item"].str.contains("strict gate-pass zero").any()
    assert audit["audit_item"].str.contains("triage warning labels").any()


def test_r7_abnormal_ratio_control() -> None:
    audit = pd.read_csv("reports/audit/r7_abnormal_ratio_control_audit.csv")
    s8_c1c3 = audit[audit["candidate_source"].eq("S8") & audit["role"].str.contains("C1|C3|R1", regex=True)]
    assert not s8_c1c3.empty
    assert s8_c1c3["abnormal_ratio_control_status"].eq("controlled").all()
    c2 = audit[audit["candidate_source"].eq("S8") & audit["role"].eq("C2_high_hardness_boundary")].iloc[0]
    assert c2["boundary_candidate_flag"] == "yes"
    assert c2["abnormal_ratio_control_status"] == "boundary_allowed"


def test_r7_constraints_shortlist_and_dilution_pass() -> None:
    constraints = pd.read_csv("reports/audit/r7_virtual_alloy_constraint_audit.csv")
    shortlist = pd.read_csv("reports/audit/r7_candidate_shortlist_audit.csv")
    dilution = pd.read_csv("reports/audit/r7_dilution_risk_audit.csv")
    assert constraints["pass_flag"].astype(bool).all()
    assert "delta_h_mix/omega deferred" in set(constraints["constraint_item"])
    assert shortlist["audit_status"].eq("pass").all()
    assert dilution["pass_flag"].astype(bool).all()


def test_r7_claim_boundary_and_freeze_package() -> None:
    claims = pd.read_csv("reports/audit/r7_candidate_claim_boundary_audit.csv")
    assert claims["audit_status"].eq("pass").all()
    assert claims["coating_validation_overclaim_flag"].eq("no").all()
    assert claims["model_certified_optimum_overclaim_flag"].eq("no").all()
    text = Path("reports/audit/r7_freeze_decision.md").read_text(encoding="utf-8")
    assert "overall_grade: A-" in text
    assert "freeze_decision: freeze_with_caveat" in text
    assert "blocking_issues: none" in text
    with ZipFile("reports/audit/r7_review_package.zip") as zf:
        names = set(zf.namelist())
    assert "reports/audit/r7_freeze_decision.md" in names
    assert "reports/candidate_gate_failure_summary.md" in names
