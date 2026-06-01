from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_r3_audit_reports_exist() -> None:
    audit_dir = Path("reports/audit")
    expected = [
        "r3_benchmark_protocol_audit.md",
        "r3_benchmark_protocol_audit.csv",
        "r3_split_separation_audit.csv",
        "r3_dev_tuning_audit.csv",
        "r3_locked_final_audit.csv",
        "r3_track_b_stress_test_audit.csv",
        "r3_pipeline_leakage_audit.csv",
        "r3_model_failure_handling_audit.csv",
        "r3_reviewer_risk_register.md",
        "r3_freeze_decision.md",
    ]
    for name in expected:
        assert (audit_dir / name).exists()


def test_r3_split_and_development_audits_pass() -> None:
    split = pd.read_csv("reports/audit/r3_split_separation_audit.csv")
    dev = pd.read_csv("reports/audit/r3_dev_tuning_audit.csv")
    assert split["pass_flag"].astype(bool).all()
    assert dev["audit_status"].eq("pass").all()
    assert dev["locked_final_split_used"].eq("no").all()
    assert dev["raw_dataset_used"].eq("no").all()
    assert dev["X_all_active_used"].eq("yes").all()
    assert dev["unresolved_under_tuned_warning"].eq("no").all()


def test_r3_locked_final_audit_passes_with_frozen_params() -> None:
    final = pd.read_csv("reports/audit/r3_locked_final_audit.csv")
    assert final["audit_status"].eq("pass").all()
    assert final["frozen_params_used"].eq("yes").all()
    assert final["hyperparameter_tuning_used"].eq("no").all()
    assert final["feature_selection_used"].eq("no").all()
    assert final["development_split_used"].eq("no").all()
    assert final["locked_final_split_used"].eq("yes").all()
    assert final["exact_row_leakage"].eq("no").all()


def test_r3_track_b_and_pipeline_audits_pass() -> None:
    track_b = pd.read_csv("reports/audit/r3_track_b_stress_test_audit.csv")
    pipeline = pd.read_csv("reports/audit/r3_pipeline_leakage_audit.csv")
    assert track_b["audit_status"].eq("pass").all()
    assert track_b["tuning_used"].eq("no").all()
    assert track_b["frozen_params_used"].eq("yes").all()
    assert track_b["group_overlap_failure"].eq("no").all()
    assert pipeline["audit_status"].eq("pass").all()
    assert pipeline["feature_selection_used"].eq("no").all()
    assert pipeline["raw_dataset_used"].eq("no").all()
    assert pipeline["resampling_used"].eq("no").all()


def test_r3_freeze_decision_is_freeze() -> None:
    text = Path("reports/audit/r3_freeze_decision.md").read_text(encoding="utf-8")
    assert "overall_grade: A" in text
    assert "freeze_decision: freeze" in text
    assert "blocking_issues: none" in text
