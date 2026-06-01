from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_gate_failure_diagnostics_preserve_strict_failure() -> None:
    breakdown = pd.read_csv("reports/candidate_gate_failure_breakdown.csv")
    matrix = pd.read_csv("reports/candidate_gate_intersection_matrix.csv")
    near_miss = pd.read_csv("reports/candidate_near_miss_pool.csv")
    summary = Path("reports/candidate_gate_failure_summary.md").read_text(encoding="utf-8")

    assert "Strict gate-pass candidates = 0" in summary
    assert "Strict-gate failure is preserved" in summary
    assert {"category", "failure", "count", "percentage"}.issubset(breakdown.columns)
    assert "extreme_ood" in set(breakdown["failure"])
    assert len(matrix) >= 4
    assert 0 < len(near_miss) <= 500
    assert "failed_gate_count" in near_miss.columns

