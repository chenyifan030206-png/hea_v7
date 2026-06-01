from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_locked_final_pipeline_audit_uses_locked_splits_only():
    audit = pd.read_csv(ROOT / "reports" / "final_benchmark_pipeline_audit.csv")
    assert set(audit["locked_final_split_used"]) == {"yes"}
    assert set(audit["development_split_used"]) == {"no"}
    assert set(audit["raw_dataset_used"]) == {"no"}
    assert set(audit["X_all_active_used"]) == {"yes"}


def test_locked_final_warning_audit_no_dev_metrics():
    warning = pd.read_csv(ROOT / "reports" / "final_benchmark_warning_audit.csv")
    assert set(warning["development_split_used_for_metrics"]) == {"no"}
    assert set(warning["locked_final_split_used"]) == {"yes"}
