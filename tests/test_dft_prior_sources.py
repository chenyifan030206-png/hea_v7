from __future__ import annotations

from pathlib import Path

import pandas as pd
import yaml


def test_dft_prior_source_config_boundaries() -> None:
    cfg = yaml.safe_load(Path("configs/dft_prior_sources.yaml").read_text(encoding="utf-8"))
    sources = cfg["sources"]
    assert "OQMD" in sources
    assert sources["OQMD"]["blocking_if_unavailable"] is False
    for source in sources.values():
        assert "training_label" in source["forbidden_use"]
        assert "experimental_phase_label" in source["forbidden_use"]
        assert "coating_validation" in source["forbidden_use"]


def test_dft_prior_query_manifest_exists_after_build() -> None:
    manifest = pd.read_csv("reports/dft_prior/dft_prior_query_manifest.csv")
    assert not manifest.empty
    required = {
        "query_id",
        "source",
        "category",
        "formula_or_system",
        "intended_risk_role",
        "query_string_or_url",
        "status",
        "records_returned",
        "failure_reason_if_any",
    }
    assert required.issubset(manifest.columns)
    assert {"OQMD", "Materials Project", "AFLOW"}.issubset(set(manifest["source"]))
