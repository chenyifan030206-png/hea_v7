import pandas as pd

from hea_v7.release_builders import build_performance_releases, build_phase_releases
from hea_v7.split_plan import plan_all_splits


def test_split_plan_has_no_train_test_overlap():
    build_performance_releases()
    build_phase_releases()
    result = plan_all_splits()
    assert "performance_hv_regression" in result["tasks"]

    path = (
        __import__("hea_v7.contracts").contracts.DATA
        / "splits"
        / "rcv_lb_2026"
        / "performance"
        / "performance_hv_regression.parquet"
    )
    df = pd.read_parquet(path)
    first = df[(df["repeat"] == 0) & (df["fold"] == 0)]
    train = set(first[first["split_role"] == "train"]["row_id"])
    test = set(first[first["split_role"] == "test"]["row_id"])
    assert train
    assert test
    assert train.isdisjoint(test)
