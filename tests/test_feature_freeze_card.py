import importlib.util
from pathlib import Path

import pandas as pd

from hea_v7.contracts import REPORTS


def test_feature_freeze_card_script_outputs_reports():
    script = Path(__file__).resolve().parents[1] / "scripts" / "09_feature_freeze_card.py"
    spec = importlib.util.spec_from_file_location("feature_freeze_card_script", script)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    result = module.build_feature_freeze_card()
    assert len(result["rows"]) == 6
    assert (REPORTS / "feature_freeze_card.md").exists()
    assert (REPORTS / "feature_release_file_index.csv").exists()


def test_feature_freeze_active_views_have_no_deferred_thermo_columns():
    index = pd.read_csv(REPORTS / "feature_release_file_index.csv")
    for row in index.itertuples(index=False):
        active = pd.read_parquet(Path(row.X_all_active_path))
        cols = set(active.columns)
        assert "release_row_id" in cols
        assert "ideal_configurational_entropy_R_units" in cols
        assert "ideal_configurational_entropy_J_molK" in cols
        assert "delta_h_mix_kj_mol_strict" not in cols
        assert "omega_parameter_strict" not in cols
