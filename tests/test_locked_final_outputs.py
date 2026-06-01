from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
TASKS = {
    "performance_hv_regression",
    "performance_hv_high_cls",
    "performance_ys_high_cls",
    "performance_uts_high_cls",
    "performance_elong_good_cls",
    "phase_risk_internal",
}


def test_locked_final_report_outputs_exist():
    for rel_path in [
        "reports/final_benchmark_metrics.csv",
        "reports/final_benchmark_repeat_summary.csv",
        "reports/final_benchmark_task_summary.csv",
        "reports/final_benchmark_fold_metrics.csv",
        "reports/final_benchmark_pipeline_audit.csv",
        "reports/final_benchmark_failures.csv",
        "reports/final_benchmark_warning_audit.csv",
        "reports/final_benchmark_summary.md",
        "reports/final_benchmark_model_cards.md",
        "reports/final_benchmark_paper_table.csv",
        "reports/final_benchmark_interpolation_caveat.md",
    ]:
        assert (ROOT / rel_path).exists(), f"Missing {rel_path}"


def test_locked_final_task_summary_and_oof_outputs():
    summary = pd.read_csv(ROOT / "reports" / "final_benchmark_task_summary.csv")
    assert set(summary["task"]) == TASKS
    registry = pd.read_csv(ROOT / "reports" / "final_candidate_config_registry_v3.csv")
    for row in registry.to_dict(orient="records"):
        oof = (
            ROOT
            / "outputs"
            / "final_benchmark"
            / "oof_predictions"
            / f"{row['task']}__{row['selected_panel']}__{row['selected_model']}.csv"
        )
        assert oof.exists(), f"Missing OOF file: {oof}"
