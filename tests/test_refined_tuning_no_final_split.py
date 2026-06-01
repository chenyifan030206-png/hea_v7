import pandas as pd

from hea_v7.contracts import REPORTS


def test_refined_tuning_uses_development_split_only():
    audit = pd.read_csv(REPORTS / "refined_tuning_pipeline_audit.csv")
    assert set(audit["development_split_used"]) == {"yes"}
    assert set(audit["locked_final_split_used"]) == {"no"}
    assert set(audit["raw_dataset_used"]) == {"no"}


def test_refined_tuning_has_no_feature_selection_or_resampling():
    audit = pd.read_csv(REPORTS / "refined_tuning_pipeline_audit.csv")
    assert set(audit["feature_selection_used"]) == {"no"}
    assert set(audit["resampling_used"]) == {"no"}
    assert set(audit["X_all_active_used"]) == {"yes"}
