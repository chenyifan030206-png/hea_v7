from __future__ import annotations

from pathlib import Path

import pandas as pd


MAIN_FIGURES = [
    "fig3a_track_a_locked_benchmark_performance",
    "fig3b_benchmark_informed_task_role_map",
]


def test_benchmark_formal_main_figures_exist() -> None:
    base = Path("figures/r3_r4_benchmark/formal")
    for stem in MAIN_FIGURES:
        for suffix in [".svg", ".pdf", ".png"]:
            path = base / f"{stem}{suffix}"
            assert path.exists(), path
            assert path.stat().st_size > 1000, path


def test_benchmark_supplementary_outputs_exist() -> None:
    base = Path("figures/r3_r4_benchmark/supplementary")
    for suffix in [".svg", ".pdf", ".png"]:
        path = base / f"supp_track_b_robustness_degradation{suffix}"
        assert path.exists(), path
        assert path.stat().st_size > 1000, path
    for table in [
        "benchmark_track_a_vs_track_b_full.csv",
        "benchmark_protocol_audit_table.csv",
        "benchmark_claim_boundary_table.csv",
        "benchmark_task_role_map.csv",
    ]:
        path = Path("reports/tables") / table
        assert path.exists(), path
        assert len(pd.read_csv(path)) > 0


def test_benchmark_formal_reports_exist() -> None:
    for path in [
        Path("reports/figures/benchmark_formal_source_values.csv"),
        Path("reports/figures/benchmark_formal_manifest.csv"),
        Path("reports/figures/benchmark_formal_caption_draft.md"),
        Path("reports/figures/benchmark_formal_methods_text.md"),
        Path("reports/figures/benchmark_formal_revision_notes.md"),
    ]:
        assert path.exists(), path
        assert path.stat().st_size > 100


def test_role_map_contains_expected_roles_and_no_extrapolation_claim() -> None:
    role_map = pd.read_csv("reports/tables/benchmark_task_role_map.csv")
    expected_roles = {
        "primary performance signal",
        "primary high-hardness gate",
        "secondary strength gate",
        "auxiliary strength signal",
        "ductility-safety gate only",
        "phase-risk penalty",
    }
    assert expected_roles.issubset(set(role_map["final_deployment_role"]))
    text = Path("reports/figures/benchmark_formal_caption_draft.md").read_text(encoding="utf-8").lower()
    assert "extrapolation proof" not in text
    assert "coating validation" in text


def test_benchmark_figures_use_sealed_metric_sources_only() -> None:
    values = pd.read_csv("reports/figures/benchmark_formal_source_values.csv")
    sources = set(values["source_file"])
    assert sources <= {
        "reports/final_benchmark_task_summary.csv",
        "reports/track_b_vs_track_a_comparison.csv",
    }


def test_no_rerun_or_model_artifact_terms_in_revision_notes() -> None:
    notes = Path("reports/figures/benchmark_formal_revision_notes.md").read_text(encoding="utf-8").lower()
    assert "rerun or modified" in notes
    assert "retraining" in notes
