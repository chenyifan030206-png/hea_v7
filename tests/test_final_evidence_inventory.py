from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_master_source_manifest_and_stage_inventory() -> None:
    manifest = pd.read_csv("reports/final_review/data_pool/master_source_manifest.csv")
    stages = pd.read_csv("reports/final_review/r_stage_inventory.csv")
    assert len(manifest) > 100
    assert {"file_path", "sha256_checksum_if_practical", "source_file"}.isdisjoint(manifest.columns) is False or "file_path" in manifest.columns
    assert len(stages) == 12
    assert stages["stage"].str.contains("R8.2.1").any()
    assert stages["freeze_decision"].notna().all()


def test_missing_evidence_and_final_package_exist() -> None:
    assert Path("reports/final_review/missing_evidence_files.md").exists()
    assert Path("reports/final_review/final_report_data_pool_package.zip").exists()
    manifest_md = Path("reports/final_review/data_pool/master_source_manifest.md").read_text(encoding="utf-8")
    assert "files indexed" in manifest_md
