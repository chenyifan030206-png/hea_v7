from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_r2_audit_reports_exist() -> None:
    audit_dir = Path("reports/audit")
    expected = [
        "r2_feature_engineering_audit.md",
        "r2_feature_engineering_audit_summary.csv",
        "r2_active_feature_safety_audit.csv",
        "r2_descriptor_physics_audit.csv",
        "r2_thermo_deferred_audit.csv",
        "r2_mechanism_proxy_audit.csv",
        "r2_processing_context_audit.csv",
        "r2_interpretability_consistency_audit.csv",
        "r2_reviewer_risk_register.md",
        "r2_freeze_decision.md",
    ]
    for name in expected:
        assert (audit_dir / name).exists()


def test_r2_active_feature_safety_passes() -> None:
    audit = pd.read_csv("reports/audit/r2_active_feature_safety_audit.csv")
    assert audit["audit_status"].eq("pass").all()
    assert not audit["target_leakage_name_flag"].astype(bool).any()
    assert not audit["source_identifier_feature_flag"].astype(bool).any()
    assert not audit["phase_label_as_performance_feature_flag"].astype(bool).any()
    assert not audit["infinite_values_flag"].astype(bool).any()
    assert audit["all_nan_active_columns"].fillna("").eq("").all()


def test_r2_descriptor_and_thermo_audits_pass() -> None:
    descriptors = pd.read_csv("reports/audit/r2_descriptor_physics_audit.csv")
    thermo = pd.read_csv("reports/audit/r2_thermo_deferred_audit.csv")
    assert descriptors["audit_status"].eq("pass").all()
    assert {"VEC or valence electron statistics", "atomic_size_mismatch_delta", "ideal_configurational_entropy"} <= set(
        descriptors["descriptor_family"]
    )
    assert thermo["status"].eq("pass").all()
    assert "unknown enthalpies not zero-filled" in set(thermo["item"])


def test_r2_freeze_decision_is_freeze_with_caveat() -> None:
    text = Path("reports/audit/r2_freeze_decision.md").read_text(encoding="utf-8")
    assert "overall_grade: A-" in text
    assert "freeze_decision: freeze_with_caveat" in text
    assert "blocking_issues: none" in text
    assert "ΔH_mix and Ω are archived but inactive" in text

