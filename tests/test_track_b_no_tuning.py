from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_track_b_pipeline_audit_no_tuning_or_selection():
    audit = pd.read_csv(ROOT / "reports" / "track_b_pipeline_audit.csv")
    assert set(audit["hyperparameter_tuning_used"]) == {"no"}
    assert set(audit["feature_selection_used"]) == {"no"}
    assert set(audit["frozen_params_used"]) == {"yes"}
    assert set(audit["resampling_used"]) == {"no"}
    assert set(audit["track_b"]) == {"yes"}
