import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.refined_tuning_adequacy import expected_min_trials, run_adequacy_audit


def test_expected_min_trials_follow_project_thresholds():
    assert expected_min_trials("lightgbm_classifier") == 25
    assert expected_min_trials("xgboost_regressor") == 25
    assert expected_min_trials("extra_trees_regressor") == 20
    assert expected_min_trials("one_vs_rest_extra_trees") == 20
    assert expected_min_trials("logistic_regression") == 10


def test_adequacy_audit_writes_under_tuned_flags():
    result = run_adequacy_audit()
    adequacy = result["adequacy"]
    assert not adequacy.empty
    assert (REPORTS / "refined_tuning_adequacy_audit.md").exists()
    assert (adequacy["under_tuned_flag"] == "true").any()


def test_adequacy_pipeline_consistency_report_exists():
    audit = pd.read_csv(REPORTS / "refined_tuning_adequacy_audit.csv")
    assert {"actual_trial_count", "expected_min_trial_count", "under_tuned_flag"} <= set(audit.columns)
