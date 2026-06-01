from __future__ import annotations

import pandas as pd


def test_candidate_scoring_outputs_include_policy_components() -> None:
    dilution = pd.read_csv("reports/candidate_dilution_grid.csv")
    predictions = pd.read_csv("reports/candidate_prediction_summary.csv")
    scores = pd.read_csv("reports/candidate_score_components.csv")
    failures = pd.read_csv("reports/candidate_failures.csv")

    assert len(predictions) == len(dilution)
    assert len(scores) == len(dilution)
    assert len(failures) == 0
    required = {
        "HV_pred",
        "hv_high_probability",
        "ys_high_probability",
        "uts_high_probability",
        "elong_good_probability",
        "phase_risk_penalty",
        "ood_penalty",
        "uncertainty_penalty",
        "dilution_instability_penalty",
        "total_score",
    }
    assert required.issubset(scores.columns)

