from hea_v7.release_builders import build_performance_releases


def test_performance_release_builder_outputs_rows():
    result = build_performance_releases()
    assert result["row_counts"]["performance_hv_regression"] > 0
    assert result["row_counts"]["performance_hv_high_cls"] > 0
    assert "hv_high_cls" in result["thresholds"]
