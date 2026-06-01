from hea_v7.dev_tuning import PANELS, build_dev_splits
from hea_v7.tuning_utils import parameter_trials
from hea_v7.contracts import load_yaml, CONFIGS


def test_dev_tuning_panels_are_limited_to_s4_1a():
    assert PANELS == ["A0_X_comp", "A1_X_comp_plus_phys", "A4_X_all_active"]


def test_parameter_trials_are_bounded():
    spaces = load_yaml(CONFIGS / "tuning_spaces.yaml")["spaces"]
    assert parameter_trials("dummy_regressor_mean", spaces) == [{}]
    assert 1 <= len(parameter_trials("random_forest_regressor", spaces, 20)) <= 20


def test_dev_split_builder_writes_separate_directory():
    split_card = build_dev_splits()
    assert not split_card.empty
    assert split_card["path"].str.contains("dev_tuning_v7").all()
