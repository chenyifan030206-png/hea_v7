from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_dft_prior_outputs_exist() -> None:
    expected = [
        "reports/dft_prior/dft_prior_competing_phase_table.csv",
        "reports/dft_prior/dft_prior_candidate_risk_matrix.csv",
        "reports/dft_prior/dft_database_agreement_audit.csv",
        "reports/dft_prior/dft_prior_limitations.md",
        "reports/dft_prior/dft_prior_integration_recommendation.md",
        "reports/dft_prior/dft_prior_reviewer_risk_register.md",
        "reports/audit/r8_2_dft_prior_audit.csv",
        "reports/audit/r8_2_freeze_decision.md",
        "reports/audit/r8_2_review_package.zip",
    ]
    for item in expected:
        assert Path(item).exists()


def test_candidate_risk_matrix_roles_and_boundaries() -> None:
    matrix = pd.read_csv("reports/dft_prior/dft_prior_candidate_risk_matrix.csv")
    assert set(matrix["candidate_role"]) == {"C0", "C1", "C3", "C2", "R1"}
    c2 = matrix[matrix["candidate_role"].eq("C2")].iloc[0]
    assert c2["supports_C2_boundary_warning_flag"] in {"yes", "mixed"}
    assert matrix["caveat"].str.contains("DFT database prior only").all()
    assert matrix["caveat"].str.contains("not coating validation").all()


def test_integration_recommendation_is_non_mutating() -> None:
    text = Path("reports/dft_prior/dft_prior_integration_recommendation.md").read_text(encoding="utf-8").lower()
    assert "should dft prior be added to training labels?" in text
    assert "no. dft prior" in text
    assert "should dft prior alter existing track a/b benchmark?" in text
    assert "no. benchmark artifacts remain frozen" in text
    assert "no automatic change" in text
