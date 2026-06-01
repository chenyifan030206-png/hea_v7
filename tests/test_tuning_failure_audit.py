import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.tuning_failure_audit import run_failure_audit


def test_tuning_failure_audit_writes_required_reports():
    result = run_failure_audit()
    assert not result["diagnosis"].empty
    assert (REPORTS / "dev_tuning_failure_audit.md").exists()
    assert (REPORTS / "dev_tuning_model_family_status.csv").exists()
    assert (REPORTS / "dev_tuning_clean_best_configs.csv").exists()
    assert (REPORTS / "dev_tuning_stability_summary.csv").exists()


def test_catboost_and_hist_gradient_are_disabled_after_systematic_failures():
    run_failure_audit()
    status = pd.read_csv(REPORTS / "dev_tuning_model_family_status.csv")
    disabled = status[status["eligible_for_s4_1b_refined_tuning"] == "no"]
    assert "catboost" in set(disabled["model_family"])
    assert "hist_gradient_boosting" in set(disabled["model_family"])


def test_clean_best_configs_exclude_disabled_families():
    run_failure_audit()
    clean = pd.read_csv(REPORTS / "dev_tuning_clean_best_configs.csv")
    assert not clean.empty
    assert not clean["top_model"].str.contains("catboost|hist_gradient_boosting", regex=True).any()
