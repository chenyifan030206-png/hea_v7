from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_r4_audit_reports_exist() -> None:
    audit_dir = Path("reports/audit")
    expected = [
        "r4_performance_audit.md",
        "r4_performance_audit.csv",
        "r4_track_a_result_readiness.csv",
        "r4_track_b_robustness_interpretation.csv",
        "r4_track_a_b_drop_audit.csv",
        "r4_literature_norm_comparison.md",
        "r4_main_vs_supplementary_results.csv",
        "r4_paper_wording_recommendations.md",
        "r4_reviewer_risk_register.md",
        "r4_freeze_decision.md",
    ]
    for name in expected:
        assert (audit_dir / name).exists()


def test_r4_track_a_readiness_passes() -> None:
    readiness = pd.read_csv("reports/audit/r4_track_a_result_readiness.csv")
    assert readiness["audit_status"].eq("pass").all()
    assert "performance_hv_regression" in set(readiness["task"])
    hv = readiness[readiness["task"].eq("performance_hv_regression")].iloc[0]
    assert hv["metric_strength_level"] == "strong"
    hv_high = readiness[readiness["task"].eq("performance_hv_high_cls")].iloc[0]
    assert hv_high["metric_strength_level"] == "excellent"
    assert readiness["forbidden_claim"].str.contains("coating validation|phase fraction", regex=True).all()


def test_r4_track_b_drops_are_transparent() -> None:
    drops = pd.read_csv("reports/audit/r4_track_a_b_drop_audit.csv")
    assert {"severe_drop_flag", "moderate_drop_flag", "stable_flag"} <= set(drops.columns)
    assert drops["severe_drop_flag"].eq("yes").any()
    assert drops["moderate_drop_flag"].eq("yes").any()
    assert not drops["stable_flag"].eq("yes").any()
    assert drops["recommended_wording"].str.contains("Do not claim extrapolation").all()


def test_r4_literature_comparison_avoids_superiority_claim() -> None:
    text = Path("reports/audit/r4_literature_norm_comparison.md").read_text(encoding="utf-8")
    assert "No exact external literature metrics are introduced" in text
    assert "not raw metric superiority" in text
    assert "locked repeated-CV Track A" in text


def test_r4_freeze_decision_is_freeze_with_caveat() -> None:
    text = Path("reports/audit/r4_freeze_decision.md").read_text(encoding="utf-8")
    assert "overall_grade: A-" in text
    assert "freeze_decision: freeze_with_caveat" in text
    assert "blocking_issues: none" in text
