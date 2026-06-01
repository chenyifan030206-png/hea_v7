from __future__ import annotations

import pandas as pd


def test_dilution_grid_shape_and_sums() -> None:
    candidates = pd.read_csv("reports/candidate_grid.csv")
    dilution = pd.read_csv("reports/candidate_dilution_grid.csv")

    expected_levels = {0.0, 0.03, 0.05, 0.08, 0.10, 0.15, 0.20}
    assert set(dilution["dilution_level"].round(2)) == expected_levels
    assert len(dilution) == len(candidates) * len(expected_levels)
    assert dilution["dilution_valid"].astype(bool).all()
    assert ((dilution["composition_sum"] - 100.0).abs() < 1e-6).all()
    assert {"Fe", "Co", "Ni", "Cr", "Al", "Ti", "Si", "Mg"}.issubset(dilution.columns)

