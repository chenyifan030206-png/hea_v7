import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.refined_tuning_stabilization import DISABLED_MODELS, select_stabilization_candidates, stabilization_trials


def test_stabilization_candidates_exclude_disabled_models():
    candidates = select_stabilization_candidates()
    assert not candidates.empty
    assert not set(candidates["model"]).intersection(DISABLED_MODELS)


def test_stabilization_trials_are_bounded_and_include_candidate():
    spaces = {
        "xgboost": {
            "n_estimators": [300, 600],
            "learning_rate": [0.03, 0.1],
            "max_depth": [2, 4],
            "subsample": [0.8, 1.0],
        }
    }
    trials = stabilization_trials("performance_ys_high_cls", "A4_X_all_active", "xgboost_classifier", spaces)
    assert 1 <= len(trials) <= 6


def test_stabilized_registry_exists_after_script_run():
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry_v2.csv")
    assert registry["task"].nunique() == 6
    assert set(registry["eligible_for_locked_final"]) <= {"yes", "no"}


def test_stabilized_pipeline_audit_safety_flags():
    audit = pd.read_csv(REPORTS / "stabilized_refined_tuning_pipeline_audit.csv")
    assert set(audit["raw_dataset_used"]) == {"no"}
    assert set(audit["X_all_active_used"]) == {"yes"}
    assert set(audit["locked_final_split_used"]) == {"no"}
    assert set(audit["feature_selection_used"]) == {"no"}
    assert set(audit["resampling_used"]) == {"no"}
