from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DISABLED = {
    "catboost_classifier",
    "catboost_regressor",
    "hist_gradient_boosting_classifier",
    "hist_gradient_boosting_regressor",
}


def test_locked_final_registry_is_eligible_and_uses_frozen_params():
    registry = pd.read_csv(ROOT / "reports" / "final_candidate_config_registry_v3.csv")
    assert set(registry["eligible_for_locked_final"].astype(str).str.lower()) == {"yes"}
    assert not set(registry["selected_model"]).intersection(DISABLED)
    for param_path in registry["selected_best_params_path"]:
        assert (ROOT / param_path).exists(), f"Missing frozen params: {param_path}"


def test_locked_final_selected_task_set():
    registry = pd.read_csv(ROOT / "reports" / "final_candidate_config_registry_v3.csv")
    assert set(registry["task"]) == {
        "performance_hv_regression",
        "performance_hv_high_cls",
        "performance_ys_high_cls",
        "performance_uts_high_cls",
        "performance_elong_good_cls",
        "phase_risk_internal",
    }
