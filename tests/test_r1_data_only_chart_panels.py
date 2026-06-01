from __future__ import annotations

from pathlib import Path

import pandas as pd


DATA_ONLY_STEMS = [
    "01_r1_evidence_role_composition",
    "02_r1_frozen_release_coverage",
    "03a_r1_performance_distribution_overview_v1style",
    "03b_r1_performance_distribution_histogram_grid",
    "03c_r1_hv_distribution",
    "03d_r1_ys_distribution",
    "03e_r1_uts_distribution",
    "03f_r1_el_distribution",
    "04_r1_phase_risk_label_counts",
    "05_r1_raw_source_size_by_role",
    "06_r1_bridge_data_sparsity",
    "07_r1_threshold_balance",
    "08_r1_near_duplicate_audit",
    "09_r1_prior_only_source_counts",
    "10_r1_nanoindent_vs_formal_label_counts",
]


def test_r1_data_only_panel_files_exist() -> None:
    base = Path("figures/r1_data_governance/data_only_panels")
    for stem in DATA_ONLY_STEMS:
        for suffix in [".svg", ".pdf", ".png"]:
            path = base / f"{stem}{suffix}"
            assert path.exists(), path
            assert path.stat().st_size > 1000, path
    for stem in ["contact_sheet_r1_main_candidates", "contact_sheet_r1_supplement_candidates"]:
        path = base / f"{stem}.png"
        assert path.exists(), path
        assert path.stat().st_size > 1000, path


def test_r1_data_only_reports_exist_and_have_rows() -> None:
    values = pd.read_csv("reports/figures/r1_data_only_source_values_v4.csv")
    manifest = pd.read_csv("reports/figures/r1_data_only_manifest_v4.csv")
    assert len(values) > 50
    assert {"panel_id", "variable", "value", "source_file", "fallback_used"}.issubset(values.columns)
    numeric_values = values[pd.to_numeric(values["value"], errors="coerce").notna()]
    assert not numeric_values["source_file"].isna().any()
    assert not (numeric_values["source_file"].astype(str).str.strip() == "").any()
    assert len(manifest) == len(DATA_ONLY_STEMS) * 3 + 2
    assert Path("reports/figures/r1_data_only_caption_draft_v4.md").exists()
    assert Path("reports/figures/r1_data_only_assembly_recommendation_v4.md").exists()
    assert Path("reports/figures/r1_data_only_revision_notes_v4.md").exists()


def test_r1_data_only_svg_has_editable_text_and_no_overclaims() -> None:
    base = Path("figures/r1_data_governance/data_only_panels")
    svg_text = "\n".join((base / f"{stem}.svg").read_text(encoding="utf-8") for stem in DATA_ONLY_STEMS)
    assert "<text" in svg_text
    for forbidden in [
        "coating validation proven",
        "alloy-family extrapolation proven",
        "L12 precipitation proven",
        "DFT labels",
    ]:
        assert forbidden not in svg_text


def test_r1_data_only_oqmd_absent_from_raw_and_prior_panels() -> None:
    base = Path("figures/r1_data_governance/data_only_panels")
    for stem in ["05_r1_raw_source_size_by_role", "09_r1_prior_only_source_counts"]:
        text = (base / f"{stem}.svg").read_text(encoding="utf-8")
        assert "OQMD" not in text


def test_r1_data_only_does_not_overwrite_v3_files() -> None:
    assert not Path("figures/r1_data_governance/panels/01_r1_evidence_role_composition.svg").exists()
    assert Path("figures/r1_data_governance/panels/r1_panel_a_role_composition.svg").exists()
