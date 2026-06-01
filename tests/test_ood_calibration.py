from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_ood_reference_reports_and_artifacts_exist():
    summary = pd.read_csv(ROOT / "reports" / "deployment_ood_reference_summary.csv")
    thresholds = pd.read_csv(ROOT / "reports" / "deployment_ood_thresholds.csv")
    assert len(summary) == 6
    assert len(thresholds) == 6
    for task in summary["task"]:
        assert (ROOT / "outputs" / "deployment" / "ood" / f"{task}_ood_reference.joblib").exists()


def test_ood_threshold_columns_present():
    thresholds = pd.read_csv(ROOT / "reports" / "deployment_ood_thresholds.csv")
    for col in [
        "knn_distance_q90",
        "knn_distance_q95",
        "knn_distance_q99",
        "pca_mahalanobis_q90",
        "pca_mahalanobis_q95",
        "pca_mahalanobis_q99",
    ]:
        assert col in thresholds.columns
