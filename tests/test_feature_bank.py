import pandas as pd

from hea_v7.contracts import DATA
from hea_v7.feature_bank import FEATURE_SETS, build_all_feature_banks


def test_feature_bank_builds_all_sets():
    result = build_all_feature_banks()
    assert "performance_hv_regression" in result["tasks"]
    task_dir = DATA / "features" / "performance_hv_regression"
    for feature_set in FEATURE_SETS:
        assert (task_dir / f"{feature_set}.parquet").exists()
    x_all = pd.read_parquet(task_dir / "X_all.parquet")
    assert "release_row_id" in x_all.columns
    assert "L12_readiness_heuristic" in x_all.columns
    assert "target_value" not in x_all.columns


def test_feature_row_order_matches_release():
    build_all_feature_banks()
    release = pd.read_csv(DATA / "releases" / "performance_hv_regression.csv")
    row_index = pd.read_csv(DATA / "features" / "performance_hv_regression" / "row_index.csv")
    assert row_index["release_row_id"].tolist() == release["row_id"].astype(str).tolist()
