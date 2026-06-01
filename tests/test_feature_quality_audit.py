from hea_v7.contracts import REPORTS
from hea_v7.feature_bank import build_all_feature_banks
from hea_v7.feature_qa import run_feature_quality_audit


def test_feature_quality_audit_outputs_reports():
    build_all_feature_banks()
    result = run_feature_quality_audit()
    assert not result["qa"].empty
    assert len(result["forbidden"]) == 0
    assert (REPORTS / "feature_quality_audit.md").exists()
    assert (REPORTS / "feature_high_correlation_pairs.csv").exists()
