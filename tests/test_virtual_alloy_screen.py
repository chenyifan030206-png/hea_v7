from __future__ import annotations

import pandas as pd


def test_virtual_dilution_and_scoring_outputs() -> None:
    pool = pd.read_csv("reports/virtual_alloy_pool.csv")
    dilution = pd.read_csv("reports/virtual_alloy_dilution_grid.csv")
    predictions = pd.read_csv("reports/virtual_alloy_prediction_summary.csv")
    scores = pd.read_csv("reports/virtual_alloy_score_components.csv")

    levels = {0.0, 0.03, 0.05, 0.08, 0.10, 0.15, 0.20}
    assert len(dilution) == len(pool) * len(levels)
    assert set(dilution["dilution_level"].round(2)) == levels
    assert dilution["dilution_valid"].astype(bool).all()
    assert len(predictions) == len(dilution)
    assert len(scores) == len(dilution)
    assert {"HV_pred", "hv_high_probability", "phase_risk_penalty", "ood_penalty", "uncertainty_penalty", "dilution_instability_penalty"}.issubset(scores.columns)

