import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.final_dev_stabilization import select_candidates


def test_final_dev_candidates_follow_v2_registry():
    candidates = select_candidates()
    assert candidates["task"].nunique() == 6
    assert not candidates["model"].str.contains("catboost|hist_gradient_boosting", regex=True).any()


def test_final_dev_pipeline_audit_is_development_only():
    audit = pd.read_csv(REPORTS / "final_dev_stabilization_pipeline_audit.csv")
    assert set(audit["raw_dataset_used"]) == {"no"}
    assert set(audit["X_all_active_used"]) == {"yes"}
    assert set(audit["locked_final_split_used"]) == {"no"}
    assert set(audit["feature_selection_used"]) == {"no"}
    assert set(audit["resampling_used"]) == {"no"}
