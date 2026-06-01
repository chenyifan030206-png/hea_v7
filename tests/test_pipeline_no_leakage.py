import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.pipeline_utils import binary_model_specs, phase_model_specs, regression_model_specs
from hea_v7.smoke_modeling import run_smoke_modeling


def test_pipeline_specs_have_imputer_inside_pipeline():
    specs = [*regression_model_specs(), *binary_model_specs(), *phase_model_specs()]
    for spec in specs:
        names = [name for name, _ in spec.pipeline.steps]
        assert "imputer" in names
        assert not any("select" in name.lower() for name in names)


def test_pipeline_audit_declares_no_tuning_or_feature_selection():
    run_smoke_modeling()
    audit = pd.read_csv(REPORTS / "smoke_test_pipeline_audit.csv")
    assert set(audit["feature_selection_used"]) == {"no"}
    assert set(audit["hyperparameter_tuning_used"]) == {"no"}
    assert set(audit["imputer_inside_pipeline"]) == {"yes"}
    linear = audit[audit["model"].str.contains("ridge|logistic", case=False, regex=True)]
    assert not linear.empty
    assert set(linear["scaler_inside_pipeline"]) == {"yes"}
