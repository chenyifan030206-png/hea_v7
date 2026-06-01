from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from hea_v7.contracts import CONFIGS, DATA, REPORTS


DFT_DATA = DATA / "dft_prior"
DFT_CACHE = DFT_DATA / "cache"
DFT_REPORTS = REPORTS / "dft_prior"
AUDIT_DIR = REPORTS / "audit"


def ensure_dft_prior_dirs() -> None:
    for path in [DFT_DATA, DFT_CACHE, DFT_CACHE / "oqmd", DFT_CACHE / "mp", DFT_CACHE / "aflow", DFT_REPORTS, AUDIT_DIR]:
        path.mkdir(parents=True, exist_ok=True)


def load_source_config() -> dict[str, Any]:
    return yaml.safe_load((CONFIGS / "dft_prior_sources.yaml").read_text(encoding="utf-8"))


def load_query_plan() -> dict[str, Any]:
    return yaml.safe_load((CONFIGS / "dft_prior_query_plan.yaml").read_text(encoding="utf-8"))


def source_status_path(source: str) -> Path:
    return DFT_REPORTS / f"{source.lower().replace(' ', '_')}_unavailable.md"
