from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_all_required_data_pools_exist_and_have_source_files() -> None:
    pools = [
        "data_release_pool.csv",
        "feature_engineering_pool.csv",
        "benchmark_performance_pool.csv",
        "deployment_risk_pool.csv",
        "interpretability_pool.csv",
        "candidate_virtual_alloy_pool.csv",
        "experiment_execution_pool.csv",
        "dft_prior_pool.csv",
    ]
    for name in pools:
        path = Path("reports/final_review/data_pool") / name
        assert path.exists()
        frame = pd.read_csv(path)
        assert not frame.empty
        assert "source_file" in frame.columns
        assert "evidence_file" in frame.columns
        assert "caveat" in frame.columns


def test_claim_boundary_and_figure_plan() -> None:
    claim = pd.read_csv("reports/final_review/master_claim_boundary_table.csv")
    figure = pd.read_csv("reports/final_review/paper_figure_table_plan.csv")
    assert {"allowed", "forbidden", "requires future experiment", "allowed with caveat"}.intersection(set(claim["current_project_support"]))
    assert claim["claim_type"].str.contains("L12 precipitation").any()
    assert figure["title"].str.contains("DFT prior").any()
    assert figure["source_files"].notna().all()
