import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.smoke_modeling import run_smoke_modeling


def test_smoke_modeling_runs_and_writes_reports():
    result = run_smoke_modeling()
    assert not result["metrics"].empty
    assert (REPORTS / "smoke_test_metrics.csv").exists()
    assert (REPORTS / "smoke_test_summary.md").exists()
    failures = pd.read_csv(REPORTS / "smoke_test_failures.csv")
    assert set(failures.columns) == {"task", "model", "fold_id", "error_type", "error_message"}


def test_smoke_metrics_are_marked_smoke_only_in_audit():
    run_smoke_modeling()
    audit = pd.read_csv(REPORTS / "smoke_test_pipeline_audit.csv")
    assert set(audit["smoke_only"]) == {"yes"}
    assert set(audit["X_all_active_used"]) == {"yes"}
    assert set(audit["raw_dataset_used"]) == {"no"}
