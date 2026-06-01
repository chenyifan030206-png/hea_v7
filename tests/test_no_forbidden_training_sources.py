import pandas as pd

from hea_v7.contracts import DATA


def test_forbidden_sources_not_in_performance_releases_if_built():
    release = DATA / "releases" / "performance_hv_regression.csv"
    if not release.exists():
        return
    df = pd.read_csv(release)
    assert set(df["source_file"]) == {"MPEA_dataset.csv"}
    assert not df["source_file"].str.contains("NanoIndent", case=False, na=False).any()
    assert not df["source_file"].str.contains("bridge", case=False, na=False).any()
