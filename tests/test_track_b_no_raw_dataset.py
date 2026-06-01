from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_track_b_audits_no_raw_dataset_use():
    pipeline = pd.read_csv(ROOT / "reports" / "track_b_pipeline_audit.csv")
    warning = pd.read_csv(ROOT / "reports" / "track_b_warning_audit.csv")
    assert set(pipeline["raw_dataset_used"]) == {"no"}
    assert set(warning["raw_dataset_used"]) == {"no"}
    assert set(warning["X_all_active_used"]) == {"yes"}
    assert set(warning["tuning_used"]) == {"no"}
