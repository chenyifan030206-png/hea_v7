from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_track_b_required_outputs_exist():
    for rel_path in [
        "reports/track_b_split_summary.csv",
        "reports/track_b_doi_groupkfold_metrics.csv",
        "reports/track_b_family_groupkfold_metrics.csv",
        "reports/track_b_phase_source_heldout_metrics.csv",
        "reports/track_b_task_summary.csv",
        "reports/track_b_vs_track_a_comparison.csv",
        "reports/track_b_pipeline_audit.csv",
        "reports/track_b_warning_audit.csv",
        "reports/track_b_failures.csv",
        "reports/track_b_robustness_summary.md",
        "reports/track_b_paper_table.csv",
    ]:
        assert (ROOT / rel_path).exists(), f"Missing {rel_path}"


def test_track_b_task_summary_has_expected_tracks():
    summary = pd.read_csv(ROOT / "reports" / "track_b_task_summary.csv")
    assert len(summary) == 11
    assert set(summary["track"]) == {
        "B1_DOI_REFERENCE_HELDOUT",
        "B2_ALLOY_FAMILY_HELDOUT",
        "B3_PHASE_SOURCE_HELDOUT",
    }


def test_track_b_oof_outputs_exist():
    audit = pd.read_csv(ROOT / "reports" / "track_b_pipeline_audit.csv")
    for row in audit.to_dict(orient="records"):
        oof = (
            ROOT
            / "outputs"
            / "track_b_stress_tests"
            / "oof_predictions"
            / f"{row['track']}__{row['task']}__{row['panel']}__{row['model']}.csv"
        )
        assert oof.exists(), f"Missing OOF file: {oof}"
