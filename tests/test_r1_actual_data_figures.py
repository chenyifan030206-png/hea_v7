from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_r1_actual_data_figure_files_exist() -> None:
    base = Path("figures/r1_data_governance")
    required = [
        "fig1_r1_data_foundation_landscape.svg",
        "fig1_r1_data_foundation_landscape.pdf",
        "fig1_r1_data_foundation_landscape.png",
        "figs1_r1_auxiliary_evidence_landscape.svg",
        "figs1_r1_auxiliary_evidence_landscape.pdf",
        "figs1_r1_auxiliary_evidence_landscape.png",
        "figs2_r1_data_quality_audit.svg",
        "figs2_r1_data_quality_audit.pdf",
        "figs2_r1_data_quality_audit.png",
        "fig1_r1_data_foundation_landscape_v2.svg",
        "fig1_r1_data_foundation_landscape_v2.pdf",
        "fig1_r1_data_foundation_landscape_v2.png",
        "figs1_r1_auxiliary_evidence_landscape_v2.svg",
        "figs1_r1_auxiliary_evidence_landscape_v2.pdf",
        "figs1_r1_auxiliary_evidence_landscape_v2.png",
        "figs2_r1_data_quality_audit_v2.svg",
        "figs2_r1_data_quality_audit_v2.pdf",
        "figs2_r1_data_quality_audit_v2.png",
    ]
    for name in required:
        path = base / name
        assert path.exists()
        assert path.stat().st_size > 1000


def test_r1_actual_data_reports_exist_and_have_rows() -> None:
    values = pd.read_csv("reports/figures/r1_actual_data_source_values.csv")
    manifest = pd.read_csv("reports/figures/r1_actual_data_figure_manifest.csv")
    assert len(values) > 20
    assert {"figure_id", "panel_id", "variable", "value", "source_file", "fallback_used"}.issubset(values.columns)
    assert len(manifest) == 9
    assert Path("reports/figures/r1_actual_data_caption_draft.md").exists()
    assert Path("reports/figures/r1_actual_data_design_notes.md").exists()


def test_r1_actual_data_v2_reports_exist_and_have_sources() -> None:
    values = pd.read_csv("reports/figures/r1_actual_data_source_values_v2.csv")
    manifest = pd.read_csv("reports/figures/r1_actual_data_figure_manifest_v2.csv")
    assert len(values) > 20
    assert {"figure_id", "panel_id", "variable", "value", "source_file", "fallback_used"}.issubset(values.columns)
    numeric_values = values[pd.to_numeric(values["value"], errors="coerce").notna()]
    assert not numeric_values["source_file"].isna().any()
    assert not (numeric_values["source_file"].astype(str).str.strip() == "").any()
    assert len(manifest) == 9
    assert Path("reports/figures/r1_actual_data_caption_draft_v2.md").exists()
    assert Path("reports/figures/r1_actual_data_design_notes_v2.md").exists()
    assert Path("reports/figures/r1_actual_data_revision_notes_v2.md").exists()


def test_r1_svg_text_contains_required_phrases() -> None:
    text = "\n".join(
        [
            Path("figures/r1_data_governance/fig1_r1_data_foundation_landscape.svg").read_text(encoding="utf-8"),
            Path("figures/r1_data_governance/figs1_r1_auxiliary_evidence_landscape.svg").read_text(encoding="utf-8"),
            Path("figures/r1_data_governance/figs2_r1_data_quality_audit.svg").read_text(encoding="utf-8"),
        ]
    )
    for phrase in [
        "Evidence-role composition",
        "Performance release",
        "Phase-risk release",
        "HV regression",
        "NanoIndent not bulk HV",
        "DFT/DISMA/CALPHAD not labels",
    ]:
        assert phrase in text
    for forbidden in [
        "coating validation proven",
        "alloy-family extrapolation proven",
        "DFT labels",
        "L12 precipitation proven",
    ]:
        assert forbidden not in text


def test_r1_v2_svg_text_contains_required_phrases() -> None:
    text = "\n".join(
        [
            Path("figures/r1_data_governance/fig1_r1_data_foundation_landscape_v2.svg").read_text(
                encoding="utf-8"
            ),
            Path("figures/r1_data_governance/figs1_r1_auxiliary_evidence_landscape_v2.svg").read_text(
                encoding="utf-8"
            ),
            Path("figures/r1_data_governance/figs2_r1_data_quality_audit_v2.svg").read_text(encoding="utf-8"),
        ]
    )
    for phrase in [
        "Evidence-role composition and label eligibility",
        "Frozen release coverage",
        "Performance label distributions",
        "Phase-risk probabilities are not phase fractions",
        "NanoIndent not bulk HV",
        "DFT/DISMA/CALPHAD not labels",
    ]:
        assert phrase in text
    for forbidden in [
        "coating validation proven",
        "alloy-family extrapolation proven",
        "L12 precipitation proven",
    ]:
        assert forbidden not in text


def test_r1_v2_oqmd_not_used_as_r1_auxiliary_evidence() -> None:
    s1_text = Path("figures/r1_data_governance/figs1_r1_auxiliary_evidence_landscape_v2.svg").read_text(
        encoding="utf-8"
    )
    assert "OQMD" not in s1_text or "R8.2" in s1_text
    values = pd.read_csv("reports/figures/r1_actual_data_source_values_v2.csv")
    s1_values = values[values["figure_id"] == "figs1_v2"]
    assert not s1_values["variable"].astype(str).str.contains("OQMD", case=False, na=False).any()
