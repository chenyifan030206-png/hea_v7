import json

import pandas as pd

from hea_v7.contracts import DATA, REPORTS
from hea_v7.feature_activation import build_active_feature_views


def test_active_feature_views_preserve_rows_and_drop_deferred_thermo():
    build_active_feature_views()
    task_dir = DATA / "features" / "performance_hv_regression"
    x_all = pd.read_parquet(task_dir / "X_all.parquet")
    active = pd.read_parquet(task_dir / "X_all_active.parquet")
    assert len(active) == len(x_all)
    assert active["release_row_id"].tolist() == x_all["release_row_id"].tolist()
    assert "ideal_configurational_entropy_R_units" in active.columns
    assert "delta_h_mix_kj_mol_strict" not in active.columns
    assert "omega_parameter_strict" not in active.columns


def test_activation_manifest_reports_inactive_reasons():
    build_active_feature_views()
    task_dir = DATA / "features" / "performance_hv_regression"
    manifest = pd.read_csv(task_dir / "feature_activation_manifest.csv")
    assert "inactive_until_verified_binary_enthalpy_table" in set(manifest["inactive_reason"].dropna())
    assert not manifest[manifest["active_for_modeling"]]["all_nan_flag"].any()
    active_manifest = json.loads((task_dir / "active_feature_manifest.json").read_text(encoding="utf-8"))
    assert active_manifest["source_release_freeze_name"] == "release_v7_data_2026_pre_model"


def test_raw_descriptor_column_audit_reports_are_written():
    build_active_feature_views()
    assert (REPORTS / "local_raw_descriptor_column_audit.csv").exists()
    assert (REPORTS / "thermo_descriptor_deferred_gate.md").exists()
