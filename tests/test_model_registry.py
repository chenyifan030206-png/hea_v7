from hea_v7.metric_registry import validate_metric_registry
from hea_v7.model_registry import validate_model_zoo


def test_model_registry_contains_required_models():
    models = validate_model_zoo()
    assert "ridge" in models["regression"]
    assert "lightgbm_regressor" in models["regression"]
    assert "logistic_regression" in models["binary_classification"]
    assert "one_vs_rest_logistic_regression" in models["phase_multilabel"]


def test_metric_registry_contains_primary_metrics():
    metrics = validate_metric_registry()
    assert "R2" in metrics["regression"]["primary"]
    assert "PR_AUC" in metrics["binary_classification"]["primary"]
    assert "macro_PR_AUC" in metrics["multilabel_classification"]["primary"]
