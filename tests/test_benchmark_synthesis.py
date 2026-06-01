from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_integrated_track_a_track_b_table_exists_and_has_tasks():
    path = ROOT / "reports" / "track_a_track_b_integrated_table.csv"
    assert path.exists()
    table = pd.read_csv(path)
    assert set(table["task"]) == {
        "performance_hv_regression",
        "performance_hv_high_cls",
        "performance_ys_high_cls",
        "performance_uts_high_cls",
        "performance_elong_good_cls",
        "phase_risk_internal",
    }
    assert table["Track_A_metric_mean"].notna().all()
    assert table["worst_Track_B_metric"].notna().all()


def test_benchmark_synthesis_reports_exist():
    for rel_path in [
        "reports/benchmark_synthesis_card.md",
        "reports/task_deployment_role_policy.csv",
        "reports/deployment_score_policy.md",
        "reports/reviewer_benchmark_response.md",
        "reports/benchmark_freeze_card.md",
    ]:
        assert (ROOT / rel_path).exists(), f"Missing {rel_path}"


def test_benchmark_freeze_card_blocks_more_model_selection():
    text = (ROOT / "reports" / "benchmark_freeze_card.md").read_text(encoding="utf-8")
    assert "No more model selection should occur before deployment model training." in text
    assert "Track C deployment model must use frozen configs" in text
