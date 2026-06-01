import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.release_qa import run_release_quality_audit


def test_release_quality_audit_outputs_reports():
    result = run_release_quality_audit()
    assert not result["performance"].empty
    assert result["splits"]["exact_row_leakage"] is False
    assert (REPORTS / "dataset_freeze_card.md").exists()
    assert (REPORTS / "phase_label_provenance.csv").exists()


def test_performance_release_qa_has_no_forbidden_sources():
    run_release_quality_audit()
    qa = pd.read_csv(REPORTS / "performance_release_qa.csv")
    assert not qa["has_forbidden_source"].any()
    assert not qa["target_leakage_columns_marked_as_features"].any()
    assert not qa["residual_outlier_deletion_performed"].any()
