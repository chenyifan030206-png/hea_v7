from __future__ import annotations

import pandas as pd


def test_candidate_ranking_and_gate_transparency() -> None:
    grid = pd.read_csv("reports/candidate_grid.csv")
    ranking = pd.read_csv("reports/candidate_ranking_full.csv")
    gate = pd.read_csv("reports/candidate_gate_audit.csv")
    selected = pd.read_csv("reports/final_recommended_candidates.csv")

    assert len(ranking) == len(grid)
    assert len(gate) == len(grid)
    assert {"gate_pass", "caveat_flags", "OOD_level_worst"}.issubset(gate.columns)
    assert "C0_baseline" in set(selected["role_assignment"])

    nonbaseline_pass = ranking[
        ranking["gate_pass"].astype(bool) & ~ranking["candidate_id"].str.startswith("C0_")
    ]
    if nonbaseline_pass.empty:
        assert not {"C1_low_risk_balanced", "C2_high_hardness_boundary", "C3_dilution_robust_fallback"} & set(
            selected["role_assignment"]
        )

