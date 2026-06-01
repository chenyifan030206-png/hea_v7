import pandas as pd

from hea_v7.contracts import DATA
from hea_v7.feature_bank import build_all_feature_banks
from hea_v7.feature_qa import run_feature_quality_audit


def test_feature_tables_do_not_include_target_or_label_columns():
    build_all_feature_banks()
    run_feature_quality_audit()
    audit = pd.read_csv(DATA.parent / "reports" / "feature_forbidden_column_audit.csv")
    assert audit.empty


def test_phase_labels_not_in_x_all_features():
    build_all_feature_banks()
    x_all = pd.read_parquet(DATA / "features" / "phase_risk_internal" / "X_all.parquet")
    forbidden = [col for col in x_all.columns if col.endswith("_present") or col == "unknown_phase"]
    assert forbidden == []
