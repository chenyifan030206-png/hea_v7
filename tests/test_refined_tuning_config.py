import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.refined_tuning import DISABLED_MODELS, refined_parameter_trials, select_refined_candidates


def test_refined_candidates_exclude_disabled_models():
    candidates = select_refined_candidates()
    assert not candidates.empty
    assert not set(candidates["model"]).intersection(DISABLED_MODELS)


def test_refined_candidates_cover_all_tasks_after_script_run():
    candidates = pd.read_csv(REPORTS / "refined_tuning_candidate_selection.csv")
    assert candidates["task"].nunique() == 6


def test_refined_trial_budget_is_bounded():
    spaces = {
        "lightgbm": {
            "n_estimators": [300, 600],
            "learning_rate": [0.03, 0.1],
            "num_leaves": [15, 31],
        }
    }
    assert 1 <= len(refined_parameter_trials("lightgbm_classifier", spaces)) <= 4
