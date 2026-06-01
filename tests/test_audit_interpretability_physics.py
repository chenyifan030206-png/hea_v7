from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

import pandas as pd


def test_r6_audit_reports_exist() -> None:
    audit_dir = Path("reports/audit")
    expected = [
        "r6_interpretability_audit.md",
        "r6_interpretability_audit.csv",
        "r6_shap_global_consistency_audit.csv",
        "r6_shap_group_consistency_audit.csv",
        "r6_permutation_ablation_consistency_audit.csv",
        "r6_physics_rule_alignment_audit.csv",
        "r6_phase_risk_driver_audit.csv",
        "r6_mechanism_proxy_claim_audit.csv",
        "r6_candidate_explanation_audit.csv",
        "r6_reviewer_risk_register.md",
        "r6_freeze_decision.md",
        "r6_review_package.zip",
    ]
    for name in expected:
        assert (audit_dir / name).exists()


def test_r6_shap_global_has_no_leakage_top_features() -> None:
    audit = pd.read_csv("reports/audit/r6_shap_global_consistency_audit.csv")
    assert audit["audit_status"].eq("pass").all()
    assert audit["entries_present"].eq("yes").all()
    assert audit["leakage_like_top_feature_flag"].eq("no").all()
    assert audit["feature_selection_misuse_flag"].eq("no").all()


def test_r6_group_and_physics_caveats() -> None:
    group = pd.read_csv("reports/audit/r6_shap_group_consistency_audit.csv")
    physics = pd.read_csv("reports/audit/r6_physics_rule_alignment_audit.csv")
    assert group["audit_status"].eq("pass").all()
    assert set(group["top_feature_group"]) == {"X_phys_basic"}
    ys = group[group["task"].eq("performance_ys_high_cls")].iloc[0]
    assert ys["context_dominance_warning"] == "yes"
    assert physics["audit_status"].eq("pass").all()
    assert "mixed" in set(physics["observed_consistency_level"])


def test_r6_phase_and_mechanism_no_overclaim() -> None:
    phase = pd.read_csv("reports/audit/r6_phase_risk_driver_audit.csv")
    mechanism = pd.read_csv("reports/audit/r6_mechanism_proxy_claim_audit.csv")
    assert phase["audit_status"].eq("pass").all()
    assert phase["phase_fraction_overclaim_flag"].eq("no").all()
    assert phase["L12_proof_overclaim_flag"].eq("no").all()
    assert mechanism["audit_status"].eq("pass").all()
    assert mechanism["overclaim_flag"].eq("no").all()


def test_r6_candidate_explanations_are_caveated() -> None:
    candidate = pd.read_csv("reports/audit/r6_candidate_explanation_audit.csv")
    assert candidate["audit_status"].eq("pass").all()
    assert candidate["coating_validation_overclaim_flag"].eq("no").all()
    assert candidate["screening_only_language_present"].eq("yes").all()


def test_r6_freeze_and_review_package() -> None:
    text = Path("reports/audit/r6_freeze_decision.md").read_text(encoding="utf-8")
    assert "overall_grade: A-" in text
    assert "freeze_decision: freeze_with_caveat" in text
    assert "blocking_issues: none" in text
    with ZipFile("reports/audit/r6_review_package.zip") as zf:
        names = set(zf.namelist())
    assert "reports/audit/r6_freeze_decision.md" in names
    assert "reports/shap_global_importance.csv" in names
    assert "reports/mechanism_proxy_audit.md" in names
