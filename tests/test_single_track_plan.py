from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_single_track_matrix_counts_and_placeholders() -> None:
    matrix = pd.read_csv("reports/single_track_experiment_matrix.csv")
    assert len(matrix) == 21
    assert int(matrix["stage"].eq("stage_1_C0_process_window").sum()) == 9
    assert int(matrix["stage"].eq("stage_2_candidate_confirmation").sum()) == 12
    assert "lab_default_required" in set(matrix["spot_size_mm"].astype(str))


def test_dilution_and_characterization_reports_exist_with_required_content() -> None:
    dilution = pd.read_csv("reports/expected_diluted_composition_ranges.csv")
    assert set(dilution["dilution_level"].round(2)) == {0.0, 0.03, 0.05, 0.10, 0.20}
    assert ((dilution["composition_sum"] - 100.0).abs() < 1e-8).all()

    plan = Path("reports/single_track_experiment_plan.md").read_text(encoding="utf-8")
    char = Path("reports/characterization_test_matrix.md").read_text(encoding="utf-8")
    risk = Path("reports/experimental_risk_register.md").read_text(encoding="utf-8")
    assert "Stop criteria" in plan
    assert "Success criteria" in plan
    assert "TEM/SAED/HRTEM/STEM-EDS/APT" in char
    assert "C2 high-risk boundary may fail formability" in risk

