from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

import pandas as pd


def test_r5_audit_reports_exist() -> None:
    audit_dir = Path("reports/audit")
    expected = [
        "r5_deployment_audit.md",
        "r5_deployment_audit.csv",
        "r5_deployment_model_registry_audit.csv",
        "r5_uncertainty_audit.csv",
        "r5_probability_calibration_audit.csv",
        "r5_ood_reference_audit.csv",
        "r5_prediction_interface_audit.csv",
        "r5_risk_policy_audit.csv",
        "r5_candidate_policy_consistency_audit.csv",
        "r5_reviewer_risk_register.md",
        "r5_freeze_decision.md",
        "r5_review_package.zip",
    ]
    for name in expected:
        assert (audit_dir / name).exists()


def test_r5_deployment_models_use_frozen_configs() -> None:
    audit = pd.read_csv("reports/audit/r5_deployment_model_registry_audit.csv")
    task_rows = audit[audit["task"].ne("deployment_failures")]
    assert len(task_rows) == 6
    assert task_rows["audit_status"].eq("pass").all()
    assert task_rows["frozen_params_used"].eq("yes").all()
    assert task_rows["hyperparameter_tuning_used"].eq("no").all()
    assert task_rows["feature_selection_used"].eq("no").all()
    assert task_rows["training_score_reported_as_benchmark_flag"].eq("no").all()


def test_r5_uncertainty_calibration_and_ood_pass() -> None:
    uncertainty = pd.read_csv("reports/audit/r5_uncertainty_audit.csv")
    calibration = pd.read_csv("reports/audit/r5_probability_calibration_audit.csv")
    ood = pd.read_csv("reports/audit/r5_ood_reference_audit.csv")
    assert uncertainty["audit_status"].eq("pass").all()
    assert uncertainty["uncertainty_gate_defined"].eq("yes").all()
    assert calibration["audit_status"].eq("pass").all()
    assert calibration["OOF_based_flag"].eq("yes").all()
    assert ood["audit_status"].eq("pass").all()
    assert ood["candidate_fitted_threshold_flag"].eq("no").all()
    assert ood["OOD_gate_defined"].eq("yes").all()


def test_r5_interface_and_policy_pass() -> None:
    interface = pd.read_csv("reports/audit/r5_prediction_interface_audit.csv")
    risk = pd.read_csv("reports/audit/r5_risk_policy_audit.csv")
    candidate = pd.read_csv("reports/audit/r5_candidate_policy_consistency_audit.csv")
    assert interface["pass_flag"].astype(bool).all()
    assert risk["pass_flag"].astype(bool).all()
    assert {"ood_penalty", "uncertainty_penalty", "phase_risk_penalty", "dilution_instability_penalty"} <= set(
        risk["policy_item"]
    )
    assert candidate["audit_status"].eq("pass").all()
    assert candidate["overclaim_flag"].eq("no").all()


def test_r5_freeze_decision_and_review_package() -> None:
    text = Path("reports/audit/r5_freeze_decision.md").read_text(encoding="utf-8")
    assert "overall_grade: A-" in text
    assert "freeze_decision: freeze_with_caveat" in text
    assert "blocking_issues: none" in text
    with ZipFile("reports/audit/r5_review_package.zip") as zf:
        names = set(zf.namelist())
    assert "reports/audit/r5_freeze_decision.md" in names
    assert "reports/deployment_model_registry.csv" in names
    assert "reports/deployment_risk_policy.yaml" in names
