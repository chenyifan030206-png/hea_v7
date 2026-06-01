from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

import pandas as pd


def test_dft_prior_limitations_forbid_overclaims() -> None:
    text = Path("reports/dft_prior/dft_prior_limitations.md").read_text(encoding="utf-8").lower()
    assert "does not prove l12 precipitation" in text
    assert "not performance labels" in text
    assert "not coating validation" in text
    assert "laser cladding is non-equilibrium" in text


def test_r8_2_audit_and_freeze_decision() -> None:
    audit = pd.read_csv("reports/audit/r8_2_dft_prior_audit.csv")
    assert audit["pass_flag"].astype(bool).all()
    freeze = Path("reports/audit/r8_2_freeze_decision.md").read_text(encoding="utf-8")
    assert "blocking_issues: none" in freeze
    assert "freeze_decision:" in freeze


def test_r8_2_review_package_contains_required_files() -> None:
    with ZipFile("reports/audit/r8_2_review_package.zip") as zf:
        names = set(zf.namelist())
    assert "reports/audit/r8_2_freeze_decision.md" in names
    assert "reports/dft_prior/dft_prior_query_manifest.csv" in names
    assert "reports/dft_prior/dft_prior_candidate_risk_matrix.csv" in names
    assert "reports/dft_prior/dft_prior_limitations.md" in names
