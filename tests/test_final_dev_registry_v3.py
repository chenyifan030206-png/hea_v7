import pandas as pd

from hea_v7.contracts import REPORTS


def test_final_registry_v3_exists_and_covers_tasks():
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry_v3.csv")
    assert registry["task"].nunique() == 6
    assert set(registry["eligible_for_locked_final"]) <= {"yes", "no"}


def test_final_registry_v3_has_no_under_tuned_selected_configs():
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry_v3.csv")
    assert not registry["under_tuned_flag"].astype(str).str.lower().eq("true").any()


def test_final_registry_v3_notes_development_only():
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry_v3.csv")
    assert registry["note"].str.contains("development-only").all()
