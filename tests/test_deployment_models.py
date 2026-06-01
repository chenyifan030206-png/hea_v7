from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_deployment_model_registry_has_all_tasks_and_paths():
    registry = pd.read_csv(ROOT / "reports" / "deployment_model_registry.csv")
    assert set(registry["task"]) == {
        "performance_hv_regression",
        "performance_hv_high_cls",
        "performance_ys_high_cls",
        "performance_uts_high_cls",
        "performance_elong_good_cls",
        "phase_risk_internal",
    }
    for path in registry["model_path"]:
        assert (ROOT / path).exists(), f"Missing deployment model {path}"
    assert registry["ensemble_size"].min() >= 20


def test_deployment_pipeline_audit_no_tuning_or_selection():
    audit = pd.read_csv(ROOT / "reports" / "deployment_pipeline_audit.csv")
    assert set(audit["feature_selection_used"]) == {"no"}
    assert set(audit["hyperparameter_tuning_used"]) == {"no"}
    assert set(audit["raw_dataset_used"]) == {"no"}
    assert set(audit["X_all_active_used"]) == {"yes"}
    assert set(audit["frozen_params_used"]) == {"yes"}
    assert set(audit["resampling_used"]) == {"no"}
    assert set(audit["deployment_only"]) == {"yes"}
