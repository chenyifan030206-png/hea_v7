from __future__ import annotations

from pathlib import Path

import pandas as pd


FORMAL_FIGURES = [
    "fig2a_descriptor_family_composition",
    "fig2b_feature_group_composition",
]

FORMAL_TABLES = [
    "r2_active_feature_count_by_task.csv",
    "r2_feature_row_alignment_summary.csv",
    "r2_feature_quality_audit_summary.csv",
    "r2_thermo_descriptor_status_summary.csv",
]


def test_r2_formal_required_figures_exist() -> None:
    base = Path("figures/r2_feature_engineering/formal")
    for stem in FORMAL_FIGURES:
        for suffix in [".svg", ".pdf", ".png"]:
            path = base / f"{stem}{suffix}"
            assert path.exists(), path
            assert path.stat().st_size > 1000, path
    combined = base / "fig2_feature_architecture_combined.svg"
    assert combined.exists()
    assert combined.stat().st_size > 1000


def test_r2_formal_no_audit_or_alignment_figures() -> None:
    base = Path("figures/r2_feature_engineering/formal")
    forbidden_stems = [
        "feature_quality_audit",
        "feature_row_alignment",
        "active_vs_inactive",
        "thermo_descriptor_status",
    ]
    names = [p.name for p in base.iterdir() if p.is_file()]
    for forbidden in forbidden_stems:
        assert not any(forbidden in name for name in names)


def test_r2_formal_tables_exist_and_have_rows() -> None:
    base = Path("reports/tables")
    for name in FORMAL_TABLES:
        path = base / name
        assert path.exists(), path
        frame = pd.read_csv(path)
        assert len(frame) > 0
    qa = pd.read_csv(base / "r2_feature_quality_audit_summary.csv")
    assert {
        "target leakage active features found",
        "forbidden active columns found",
        "all-NaN active columns found",
        "nonnumeric active columns found",
        "row-count mismatches",
    }.issubset(set(qa["metric"]))
    align = pd.read_csv(base / "r2_feature_row_alignment_summary.csv")
    assert {"task", "release_rows", "active_feature_rows", "difference"}.issubset(align.columns)
    thermo = pd.read_csv(base / "r2_thermo_descriptor_status_summary.csv")
    assert {"ideal entropy active", "delta_h_mix status", "omega status"}.issubset(set(thermo["item"]))


def test_r2_formal_text_outputs_exist_and_exclude_nonformal_terms() -> None:
    paths = [
        Path("reports/figures/r2_formal_caption_draft.md"),
        Path("reports/figures/r2_formal_methods_text.md"),
        Path("reports/figures/r2_formal_revision_notes.md"),
    ]
    for path in paths:
        assert path.exists()
        assert path.stat().st_size > 100
    text = "\n".join(path.read_text(encoding="utf-8") for path in paths).lower()
    for term in ["bridge", "nanoindent"]:
        assert term not in text


def test_r2_formal_sources_are_feature_or_audit_only() -> None:
    values = pd.read_csv("reports/figures/r2_formal_source_values.csv")
    assert len(values) > 0
    sources = values["source_file"].astype(str)
    assert (
        sources.str.startswith("data/features/")
        | sources.str.startswith("reports/audit/r2_")
        | sources.str.contains(";")
    ).all()
    assert not sources.str.startswith("dataset/").any()
