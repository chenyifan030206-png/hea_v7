from __future__ import annotations

import pandas as pd


def test_candidate_grid_constraints_and_baselines() -> None:
    grid = pd.read_csv("reports/candidate_grid.csv")

    assert len(grid) > 0
    assert {"Fe", "Co", "Ni", "Cr", "Al", "Ti"}.issubset(grid.columns)
    assert "C0_FeCoNiCr_equiatomic" in set(grid["candidate_id"])
    assert "C0_FeCoNiCrAlTi_low_AlTi" in set(grid["candidate_id"])
    assert "C0_FeCoNiCrAlTi_balanced" in set(grid["candidate_id"])
    assert int(grid["baseline_flag"].sum()) == 3

    non_baseline = grid[~grid["baseline_flag"].astype(bool)]
    assert non_baseline["constraint_pass"].astype(bool).all()
    assert (grid[["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].sum(axis=1) == 100).all()

