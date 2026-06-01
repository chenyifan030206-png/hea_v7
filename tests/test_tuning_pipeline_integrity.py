import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.pipeline_factory import LINEAR_OR_SVM, make_pipeline


def test_pipeline_factory_keeps_preprocessing_inside_pipeline():
    for model in ["ridge", "random_forest_regressor", "logistic_regression", "svc_rbf"]:
        spec = make_pipeline(model, "regression" if "regressor" in model or model == "ridge" else "binary_classification")
        names = [name for name, _ in spec.pipeline.steps]
        assert names[0] == "imputer"
        assert not any("select" in name.lower() for name in names)
        if model in LINEAR_OR_SVM:
            assert "scaler" in names


def test_dev_tuning_pipeline_audit_safety_flags():
    audit = pd.read_csv(REPORTS / "dev_tuning_pipeline_audit.csv")
    assert set(audit["feature_selection_used"]) == {"no"}
    assert set(audit["raw_dataset_used"]) == {"no"}
    assert set(audit["X_all_active_used"]) == {"yes"}
    assert set(audit["resampling_used"]) == {"no"}
