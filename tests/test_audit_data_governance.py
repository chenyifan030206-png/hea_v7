from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_r1_audit_reports_exist_and_do_not_rewrite_old_reports() -> None:
    audit_dir = Path("reports/audit")
    expected = [
        "r1_data_governance_audit.md",
        "r1_data_governance_audit.csv",
        "r1_label_threshold_audit.csv",
        "r1_release_source_role_audit.csv",
        "r1_phase_label_audit.csv",
        "r1_forbidden_source_use_audit.csv",
        "r1_reviewer_risk_register.md",
        "r1_freeze_decision.md",
    ]
    for name in expected:
        assert (audit_dir / name).exists()


def test_r1_performance_thresholds_and_sources_pass() -> None:
    perf = pd.read_csv("reports/audit/r1_label_threshold_audit.csv")
    cls = perf[perf["task"].isin([
        "performance_hv_high_cls",
        "performance_ys_high_cls",
        "performance_uts_high_cls",
        "performance_elong_good_cls",
    ])]
    assert cls["threshold_predeclared_flag"].astype(bool).all()
    assert not perf["nanoindent_included_flag"].astype(bool).any()
    assert not perf["bridge_included_flag"].astype(bool).any()
    assert not perf["forbidden_source_flag"].astype(bool).any()
    assert perf["audit_status"].eq("pass").all()


def test_r1_phase_and_forbidden_source_audits_pass() -> None:
    phase = pd.read_csv("reports/audit/r1_phase_label_audit.csv")
    forbidden = pd.read_csv("reports/audit/r1_forbidden_source_use_audit.csv")
    assert phase["audit_status"].eq("pass").all()
    assert phase["forbidden_phase_source_flag"].astype(str).str.lower().eq("false").all()
    assert phase["phase_label_as_performance_feature_flag"].astype(str).str.lower().eq("false").all()
    assert not forbidden["found_flag"].astype(bool).any()


def test_r1_freeze_decision_allows_freeze() -> None:
    text = Path("reports/audit/r1_freeze_decision.md").read_text(encoding="utf-8")
    assert "overall_grade: A" in text
    assert "freeze_decision: freeze" in text
    assert "blocking_issues: none" in text
    assert "RCV-LB-2026 is a literature interpolation benchmark" in text

