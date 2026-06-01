from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_regression_conformal_residuals_and_probability_calibration_exist():
    residual_path = (
        ROOT
        / "outputs"
        / "deployment"
        / "calibrators"
        / "performance_hv_regression_conformal_residuals.json"
    )
    assert residual_path.exists()
    uncertainty = pd.read_csv(ROOT / "reports" / "deployment_uncertainty_calibration.csv")
    assert {"q80", "q90", "q95"}.issubset(uncertainty.columns)
    probability = pd.read_csv(ROOT / "reports" / "deployment_probability_calibration.csv")
    assert {"performance_hv_high_cls", "phase_risk_internal"}.issubset(set(probability["task"]))


def test_binary_and_phase_calibrator_files_exist():
    cal_dir = ROOT / "outputs" / "deployment" / "calibrators"
    for task in [
        "performance_hv_high_cls",
        "performance_ys_high_cls",
        "performance_uts_high_cls",
        "performance_elong_good_cls",
    ]:
        assert (cal_dir / f"{task}_probability_calibrator.joblib").exists()
    assert (cal_dir / "phase_risk_internal_label_calibrators.joblib").exists()
