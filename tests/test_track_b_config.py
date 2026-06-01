from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_track_b_uses_final_registry_configs():
    registry = pd.read_csv(ROOT / "reports" / "final_candidate_config_registry_v3.csv")
    pipeline = pd.read_csv(ROOT / "reports" / "track_b_pipeline_audit.csv")
    assert set(pipeline["task"]).issubset(set(registry["task"]))
    for row in pipeline.to_dict(orient="records"):
        reg = registry[registry["task"].eq(row["task"])].iloc[0]
        assert row["panel"] == reg["selected_panel"]
        assert row["model"] == reg["selected_model"]


def test_track_b_split_reports_exist():
    split_summary = pd.read_csv(ROOT / "reports" / "track_b_split_summary.csv")
    assert {"B1_DOI_REFERENCE_HELDOUT", "B2_ALLOY_FAMILY_HELDOUT", "B3_PHASE_SOURCE_HELDOUT"}.issubset(
        set(split_summary["track"])
    )
