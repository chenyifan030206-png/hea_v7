from __future__ import annotations

from pathlib import Path

import pandas as pd


FIG_DIR = Path("figures/bulk_manuscript/final_v3")


def test_bulk_manuscript_final_v3_figures_exist() -> None:
    for stem in ["fig1_bulk_model_reliability_interpretation", "fig2_risk_gated_candidate_prioritization"]:
        for suffix in [".svg", ".pdf", ".png"]:
            path = FIG_DIR / f"{stem}{suffix}"
            assert path.exists(), path
            assert path.stat().st_size > 1000, path


def test_bulk_manuscript_final_v3_tables_exist() -> None:
    for table in [
        "bulk_table_task_role_policy_main_v3.csv",
        "bulk_table_final_experimental_priority_shortlist_v3.csv",
        "bulk_supp_track_b_robustness_full.csv",
        "bulk_table_physics_consistency_summary.csv",
        "bulk_table_claim_boundary.csv",
    ]:
        path = Path("reports/tables") / table
        assert path.exists(), path
        assert len(pd.read_csv(path)) > 0, path


def test_bulk_manuscript_final_v3_reports_exist() -> None:
    for path in [
        Path("reports/figures/bulk_manuscript_caption_draft_v3.md"),
        Path("reports/figures/bulk_manuscript_results_narrative_cn_v3.md"),
        Path("reports/figures/bulk_manuscript_assembly_recommendation_v3.md"),
        Path("reports/figures/bulk_manuscript_revision_notes_v3.md"),
        Path("reports/figures/bulk_manuscript_source_values_v3.csv"),
        Path("reports/figures/bulk_manuscript_manifest_v3.csv"),
    ]:
        assert path.exists(), path
        assert path.stat().st_size > 100, path


def test_figure_1_contains_parity_track_a_and_shap_panels() -> None:
    svg = (FIG_DIR / "fig1_bulk_model_reliability_interpretation.svg").read_text(encoding="utf-8")
    assert "HV regression OOF parity" in svg
    assert "Locked Track A metrics" in svg
    assert "Descriptor-group contribution" in svg
    assert "R²" in svg
    assert "PR-AUC" in svg
    assert "macro PR-AUC" in svg


def test_figure_2_contains_workflow_landscape_and_ordered_composition() -> None:
    svg = (FIG_DIR / "fig2_risk_gated_candidate_prioritization.svg").read_text(encoding="utf-8")
    assert "Screening workflow" in svg
    assert "Benefit-risk landscape" in svg
    assert "Final nominal composition" in svg
    assert "Dilution scenarios" in svg
    assert "0 pass" in svg


def test_caption_excludes_nonformal_sources_and_preserves_claim_boundaries() -> None:
    caption = Path("reports/figures/bulk_manuscript_caption_draft_v3.md").read_text(encoding="utf-8").lower()
    for forbidden in ["bridge", "nanoindent"]:
        assert forbidden not in caption
    for boundary in [
        "not coating validation",
        "not validated coatings",
        "optimum alloys",
        "alloy-family extrapolation proof",
        "l12 proof",
        "phase-fraction prediction",
    ]:
        assert boundary in caption


def test_figure_2_caption_distinguishes_dilution_expansion_and_marks_c2() -> None:
    caption = Path("reports/figures/bulk_manuscript_caption_draft_v3.md").read_text(encoding="utf-8")
    assert "Dilution-expanded scenarios are scenario expansion, not filtering" in caption
    assert "C2 is retained as a high-risk boundary candidate" in caption


def test_candidate_order_is_c0_c1_c3_r1_c2() -> None:
    table = pd.read_csv("reports/tables/bulk_table_final_experimental_priority_shortlist_v3.csv")
    assert table["Candidate"].tolist() == ["C0", "C1", "C3", "R1", "C2"]


def test_physics_consistency_is_table_only_not_final_v3_figure() -> None:
    assert Path("reports/tables/bulk_table_physics_consistency_summary.csv").exists()
    assert not (FIG_DIR / "fig3b_physics_consistency_summary.svg").exists()


def test_source_values_v3_use_sealed_outputs_and_no_nonformal_sources() -> None:
    values = pd.read_csv("reports/figures/bulk_manuscript_source_values_v3.csv")
    assert len(values) > 0
    sources = values["source_file"].astype(str)
    assert not sources.str.contains("bridge|NanoIndent", case=False, regex=True).any()
    assert any(sources.str.contains("outputs/final_benchmark/oof_predictions", regex=False))


def test_no_categorical_pass_fail_all_zero_final_v3_charts() -> None:
    stems = {path.stem.lower() for path in FIG_DIR.glob("*")}
    for forbidden in ["physics_consistency", "quality_audit", "pass_fail", "all_zero", "row_alignment"]:
        assert not any(forbidden in stem for stem in stems), forbidden
