from __future__ import annotations

from pathlib import Path

import pandas as pd


PAGE_STEMS = [
    "final_page2_performance_distributions",
    "final_page3_release_quality_audit",
]

PANEL_STEMS = [
    "panel_hv_distribution_final",
    "panel_ys_distribution_final",
    "panel_uts_distribution_final",
    "panel_elongation_distribution_final",
    "panel_threshold_balance_final",
    "panel_near_duplicate_audit_final",
]

FORBIDDEN_TERMS = ["bridge", "nanoindent", "dft", "disma", "calphad"]
FORBIDDEN_CLAIMS = ["coating validation proven", "alloy-family extrapolation proven", "l12 precipitation proven"]


def test_final_release_figure_files_exist() -> None:
    base = Path("figures/final_release_figures")
    for stem in PAGE_STEMS:
        for suffix in [".svg", ".pdf", ".png"]:
            path = base / f"{stem}{suffix}"
            assert path.exists(), path
            assert path.stat().st_size > 1000, path
    panel_base = base / "panels"
    for stem in PANEL_STEMS:
        for suffix in [".svg", ".pdf", ".png"]:
            path = panel_base / f"{stem}{suffix}"
            assert path.exists(), path
            assert path.stat().st_size > 1000, path


def test_final_release_reports_exist() -> None:
    manifest = pd.read_csv("reports/figures/final_release_figures_manifest.csv")
    values = pd.read_csv("reports/figures/final_release_figures_source_values.csv")
    assert len(manifest) == (len(PAGE_STEMS) + len(PANEL_STEMS)) * 3
    assert len(values) > 50
    assert {"figure_id", "panel_id", "variable", "value", "source_file", "rounding_for_plot"}.issubset(
        values.columns
    )
    assert Path("reports/figures/final_release_figures_caption_draft.md").exists()
    assert Path("reports/figures/final_release_figures_revision_notes.md").exists()


def test_final_release_reports_exclude_nonformal_terms() -> None:
    text = (
        Path("reports/figures/final_release_figures_caption_draft.md").read_text(encoding="utf-8")
        + "\n"
        + Path("reports/figures/final_release_figures_revision_notes.md").read_text(encoding="utf-8")
    ).lower()
    for term in FORBIDDEN_TERMS:
        assert term not in text


def test_final_release_figures_use_formal_sources_only() -> None:
    values = pd.read_csv("reports/figures/final_release_figures_source_values.csv")
    allowed_prefixes = (
        "data/releases/",
        "reports/classification_threshold_qa.csv",
        "reports/performance_release_qa.csv",
    )
    assert values["source_file"].astype(str).map(lambda p: p.startswith(allowed_prefixes)).all()


def test_final_release_svg_text_and_claims() -> None:
    base = Path("figures/final_release_figures")
    svg_text = "\n".join((base / f"{stem}.svg").read_text(encoding="utf-8") for stem in PAGE_STEMS)
    svg_text += "\n" + "\n".join(
        (base / "panels" / f"{stem}.svg").read_text(encoding="utf-8") for stem in PANEL_STEMS
    )
    assert "<text" in svg_text
    lower = svg_text.lower()
    for claim in FORBIDDEN_CLAIMS:
        assert claim not in lower


def test_no_dataset_mutation_marker_in_final_figure_sources() -> None:
    values = pd.read_csv("reports/figures/final_release_figures_source_values.csv")
    assert not values["source_file"].astype(str).str.startswith("dataset/").any()
