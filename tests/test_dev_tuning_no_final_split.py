import pandas as pd

from hea_v7.contracts import REPORTS


def test_dev_tuning_does_not_mark_locked_final_split_used():
    audit = pd.read_csv(REPORTS / "dev_tuning_pipeline_audit.csv")
    assert set(audit["development_split_used"]) == {"yes"}
    assert set(audit["locked_final_split_used"]) == {"no"}
    assert (REPORTS / "dev_tuning_summary.md").exists()


def test_dev_tuning_outputs_are_development_only():
    metrics = pd.read_csv(REPORTS / "dev_tuning_metrics.csv")
    assert not metrics.empty
    assert set(metrics["development_only"]) == {"yes"}
