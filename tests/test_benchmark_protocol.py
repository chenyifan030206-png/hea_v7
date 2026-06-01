from hea_v7.benchmark_protocol import (
    DATA_RELEASE,
    FEATURE_RELEASE,
    PROTOCOL_NAME,
    validate_benchmark_protocol,
)


def test_benchmark_protocol_links_frozen_releases():
    protocol = validate_benchmark_protocol()
    assert protocol["protocol"]["name"] == PROTOCOL_NAME
    assert protocol["protocol"]["data_release"] == DATA_RELEASE
    assert protocol["protocol"]["feature_release"] == FEATURE_RELEASE
    assert protocol["protocol"]["default_feature_input"] == "X_all_active.parquet"


def test_benchmark_protocol_tracks_are_declared():
    protocol = validate_benchmark_protocol()
    assert protocol["validation_design"]["track_a_main"]["interpretation"] == "interpolation benchmark"
    assert protocol["validation_design"]["track_c_deployment"]["benchmark_metrics_allowed"] is False
