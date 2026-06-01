from __future__ import annotations

from pathlib import Path

import pandas as pd


PANEL_STEMS = [
    "01_r2_active_feature_count_by_task",
    "02_r2_feature_group_composition",
    "03_r2_descriptor_family_composition",
    "04_r2_feature_row_alignment",
    "05_r2_feature_quality_audit",
    "06_r2_active_vs_inactive_feature_status",
    "07_r2_thermo_descriptor_status",
]


def test_r2_feature_figure_files_exist() -> None:
    base = Path("figures/r2_feature_engineering/data_only_panels")
    for stem in PANEL_STEMS:
        for suffix in [".svg", ".pdf", ".png"]:
            path = base / f"{stem}{suffix}"
            assert path.exists(), path
            assert path.stat().st_size > 1000, path
    contact = base / "08_r2_feature_release_overview_contact_sheet.png"
    assert contact.exists()
    assert contact.stat().st_size > 1000


def test_r2_feature_reports_exist_and_have_rows() -> None:
    values = pd.read_csv("reports/figures/r2_feature_engineering_source_values.csv")
    manifest = pd.read_csv("reports/figures/r2_feature_engineering_manifest.csv")
    assert len(values) > 30
    assert {"panel_id", "variable", "value", "source_file", "fallback_used"}.issubset(values.columns)
    assert len(manifest) == len(PANEL_STEMS) * 3 + 1
    assert Path("reports/figures/r2_feature_engineering_caption_draft.md").exists()
    assert Path("reports/figures/r2_feature_engineering_assembly_recommendation.md").exists()
    assert Path("reports/figures/r2_feature_engineering_revision_notes.md").exists()


def test_r2_caption_excludes_nonformal_source_terms() -> None:
    text = (
        Path("reports/figures/r2_feature_engineering_caption_draft.md").read_text(encoding="utf-8")
        + "\n"
        + Path("reports/figures/r2_feature_engineering_revision_notes.md").read_text(encoding="utf-8")
    ).lower()
    for term in ["bridge", "nanoindent"]:
        assert term not in text


def test_r2_figures_do_not_show_unrelated_outputs() -> None:
    base = Path("figures/r2_feature_engineering/data_only_panels")
    svg_text = "\n".join((base / f"{stem}.svg").read_text(encoding="utf-8").lower() for stem in PANEL_STEMS)
    for term in ["candidate", "experimental result", "benchmark r2", "pr_auc", "shap"]:
        assert term not in svg_text


def test_r2_source_values_use_formal_feature_and_audit_sources() -> None:
    values = pd.read_csv("reports/figures/r2_feature_engineering_source_values.csv")
    sources = values["source_file"].astype(str)
    allowed = (
        sources.str.startswith("data/features/")
        | sources.str.startswith("reports/audit/r2_")
        | sources.str.startswith("reports/performance_release_qa.csv")
        | sources.str.startswith("reports/audit/r1_phase_label_audit.csv")
        | sources.str.startswith("data/releases/")
    )
    assert allowed.all()
    assert not sources.str.startswith("dataset/").any()
