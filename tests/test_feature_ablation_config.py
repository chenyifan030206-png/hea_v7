from hea_v7.feature_ablation import validate_feature_ablation


def test_feature_ablation_panels_registered():
    cfg = validate_feature_ablation()
    assert cfg["default_formal_model_input"] == "X_all_active.parquet"
    assert "A4_X_all_active" in cfg["panels"]
    assert "A5_X_all_active_without_processing_context" in cfg["panels"]


def test_inactive_thermo_policy_is_enabled():
    cfg = validate_feature_ablation()
    assert cfg["inactive_feature_policy"]["inactive_thermo_descriptors_excluded"] is True
    assert cfg["inactive_feature_policy"]["panels_from_active_feature_manifests_only"] is True
