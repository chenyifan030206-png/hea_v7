from __future__ import annotations

from pathlib import Path

import pandas as pd


PANEL_STEMS = [
    "r1_panel_a_role_composition",
    "r1_panel_b_label_eligibility_matrix",
    "r1_panel_c_release_coverage",
    "r1_panel_d_hv_distribution",
    "r1_panel_e_ys_distribution",
    "r1_panel_f_uts_distribution",
    "r1_panel_g_el_distribution",
    "r1_panel_h_phase_landscape",
    "r1_panel_i_forbidden_audit",
    "r1_panel_j_bridge_sparsity",
    "r1_panel_k_nanoindent_scale",
    "r1_panel_l_prior_only_evidence",
    "r1_panel_m_near_duplicate_audit",
    "r1_panel_n_threshold_balance",
    "r1_panel_o_source_role_violation",
    "r1_panel_p_claim_boundary",
]


def test_r1_modular_panel_files_exist() -> None:
    base = Path("figures/r1_data_governance/panels")
    for stem in PANEL_STEMS:
        for suffix in [".svg", ".pdf", ".png"]:
            path = base / f"{stem}{suffix}"
            assert path.exists(), path
            assert path.stat().st_size > 1000, path


def test_r1_modular_reports_exist_and_have_rows() -> None:
    values = pd.read_csv("reports/figures/r1_modular_panels_source_values_v3.csv")
    manifest = pd.read_csv("reports/figures/r1_modular_panels_manifest_v3.csv")
    assert len(values) > 40
    assert {"panel_id", "variable", "value", "source_file", "fallback_used"}.issubset(values.columns)
    numeric_values = values[pd.to_numeric(values["value"], errors="coerce").notna()]
    assert not numeric_values["source_file"].isna().any()
    assert not (numeric_values["source_file"].astype(str).str.strip() == "").any()
    assert len(manifest) >= len(PANEL_STEMS) * 3
    assert Path("reports/figures/r1_modular_panels_caption_draft_v3.md").exists()
    assert Path("reports/figures/r1_modular_panels_design_notes_v3.md").exists()
    assert Path("reports/figures/r1_modular_panels_assembly_guide_v3.md").exists()


def test_r1_modular_svg_text_contains_required_phrases() -> None:
    base = Path("figures/r1_data_governance/panels")
    text = "\n".join((base / f"{stem}.svg").read_text(encoding="utf-8") for stem in PANEL_STEMS)
    for phrase in [
        "Evidence-role composition",
        "Label eligibility matrix",
        "Frozen release coverage",
        "HV label distribution",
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


def test_r1_modular_oqmd_absent_from_prior_panel() -> None:
    text = Path("figures/r1_data_governance/panels/r1_panel_l_prior_only_evidence.svg").read_text(
        encoding="utf-8"
    )
    assert "OQMD" not in text
