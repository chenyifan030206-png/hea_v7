from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_locked_final_pipeline_audit_no_tuning_or_selection():
    audit_path = ROOT / "reports" / "final_benchmark_pipeline_audit.csv"
    assert audit_path.exists()
    audit = pd.read_csv(audit_path)
    assert set(audit["hyperparameter_tuning_used"]) == {"no"}
    assert set(audit["feature_selection_used"]) == {"no"}
    assert set(audit["resampling_used"]) == {"no"}
    assert set(audit["frozen_params_used"]) == {"yes"}
