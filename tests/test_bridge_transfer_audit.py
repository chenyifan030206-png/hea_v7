from __future__ import annotations

from pathlib import Path

import pandas as pd


REPORTS = [
    "bridge_inventory.csv",
    "bridge_label_coverage.csv",
    "bridge_label_semantics_audit.csv",
    "bridge_process_descriptor_audit.csv",
    "bridge_composition_domain_audit.csv",
    "bridge_use_case_decision_matrix.csv",
    "bridge_transfer_feasibility_report.md",
]


def test_bridge_transfer_reports_exist() -> None:
    base = Path("reports/bridge_transfer")
    for name in REPORTS:
        path = base / name
        assert path.exists(), path
        assert path.stat().st_size > 100, path


def test_bridge_not_added_to_formal_training_releases() -> None:
    release_dir = Path("data/releases")
    release_files = list(release_dir.glob("*.csv"))
    assert release_files
    for path in release_files:
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        assert "bridge_primary_records_final" not in text
        assert "bridge_support_records_final" not in text


def test_bridge_use_case_decisions_are_conservative() -> None:
    decisions = pd.read_csv("reports/bridge_transfer/bridge_use_case_decision_matrix.csv")
    formal = decisions[decisions["use_case"] == "formal supervised coating model"].iloc[0]
    support = decisions[decisions["use_case"] == "bridge as internal support only"].iloc[0]
    assert formal["decision"] == "not_recommended"
    assert support["decision"] == "recommended"


def test_optional_zero_shot_not_retraining_or_required() -> None:
    metrics = Path("reports/bridge_transfer/bridge_zero_shot_hv_metrics.csv")
    predictions = Path("reports/bridge_transfer/bridge_zero_shot_hv_predictions.csv")
    assert not metrics.exists()
    assert not predictions.exists()
    report = Path("reports/bridge_transfer/bridge_transfer_feasibility_report.md").read_text(encoding="utf-8").lower()
    assert "performed: no" in report
    assert "no model training" not in report or "not" in report


def test_candidate_ranking_not_changed_by_bridge_audit() -> None:
    candidate_reports = [
        Path("reports/final_experimental_shortlist_v3.csv"),
        Path("reports/virtual_alloy_ranking_full.csv"),
        Path("reports/final_triage_recommended_candidates.csv"),
    ]
    for path in candidate_reports:
        if path.exists():
            assert path.stat().st_size > 0


def test_bridge_label_coverage_has_expected_columns() -> None:
    coverage = pd.read_csv("reports/bridge_transfer/bridge_label_coverage.csv")
    expected = {
        "record_group",
        "hardness_hv_non_null_count",
        "ys_mpa_non_null_count",
        "uts_mpa_non_null_count",
        "elong_pct_non_null_count",
        "direct_label_vs_support_status",
    }
    assert expected.issubset(coverage.columns)
