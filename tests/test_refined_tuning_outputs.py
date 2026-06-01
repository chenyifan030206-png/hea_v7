import pandas as pd

from hea_v7.contracts import REPORTS


def test_refined_best_configs_and_registry_exist():
    best = pd.read_csv(REPORTS / "refined_tuning_best_configs.csv")
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry.csv")
    assert best["task"].nunique() == 6
    assert registry["task"].nunique() == 6
    assert set(registry["eligible_for_locked_final"]) == {"yes"}


def test_refined_outputs_do_not_select_disabled_models():
    best = pd.read_csv(REPORTS / "refined_tuning_best_configs.csv")
    assert not best["model"].str.contains("catboost|hist_gradient_boosting", regex=True).any()


def test_refined_summary_states_development_only():
    text = (REPORTS / "refined_tuning_summary.md").read_text(encoding="utf-8")
    assert "development-only" in text
    assert "Locked RCV-LB-2026 final evaluation has not been run" in text
