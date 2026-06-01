import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.refined_tuning_adequacy import build_warning_logic


def test_warning_logic_flags_high_classification_metrics():
    metrics = pd.DataFrame(
        [
            {
                "task": "performance_hv_high_cls",
                "panel": "A4_X_all_active",
                "model": "random_forest_classifier",
                "metric_family": "binary",
                "PR_AUC": 0.9935,
                "ROC_AUC": 0.9989,
            }
        ]
    )
    previous = pd.DataFrame(
        [
            {
                "task": "performance_hv_high_cls",
                "panel": "A4_X_all_active",
                "model": "random_forest_classifier",
                "suspicious_high_metric_flag": "no",
            }
        ]
    )
    audit = build_warning_logic(metrics, previous)
    assert (audit["should_flag"] == "true").all()
    assert (audit["mismatch_flag"] == "true").all()


def test_warning_logic_report_contains_mismatches_after_script_run():
    audit = pd.read_csv(REPORTS / "refined_tuning_warning_logic_audit.csv")
    assert "mismatch_flag" in audit.columns
    assert audit["should_flag"].astype(str).str.lower().eq("true").any()
