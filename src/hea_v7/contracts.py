from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[2]
DATASET = ROOT / "dataset"
DATA = ROOT / "data"
REPORTS = ROOT / "reports"
CONFIGS = ROOT / "configs"


@dataclass(frozen=True)
class DataContract:
    raw: dict[str, Any]

    @property
    def performance_files(self) -> set[str]:
        return set(self.raw["roles"]["performance_training"]["files"])

    @property
    def phase_files(self) -> set[str]:
        return set(self.raw["roles"]["phase_training_experimental"]["files"])

    @property
    def excluded_files(self) -> set[str]:
        return set(self.raw["roles"]["excluded_from_training"].get("files", []))

    @property
    def nanoindent_files(self) -> set[str]:
        return set(self.raw["roles"]["nanoindent_auxiliary"].get("files", []))

    @property
    def metadata_files(self) -> set[str]:
        return set(self.raw["roles"]["metadata_only"].get("files", []))


def load_yaml(path: Path) -> dict[str, Any]:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def load_data_contract() -> DataContract:
    return DataContract(load_yaml(CONFIGS / "data_contract.yaml"))


def ensure_output_dirs() -> None:
    for path in [
        DATA / "audit",
        DATA / "releases",
        DATA / "splits" / "rcv_lb_2026" / "performance",
        DATA / "splits" / "rcv_lb_2026" / "phase",
        REPORTS,
    ]:
        path.mkdir(parents=True, exist_ok=True)


def assign_role(path: Path, contract: DataContract | None = None) -> str:
    contract = contract or load_data_contract()
    name = path.name
    rel = path.as_posix().lower()

    if name in contract.nanoindent_files:
        return "nanoindent_auxiliary"
    if name in contract.excluded_files or "/bridge/" in rel or rel.startswith("dataset/bridge/"):
        return "excluded_from_training"
    if name in contract.metadata_files:
        return "metadata_only"
    if "/dft/" in rel or "disma_research dataset" in rel.lower():
        return "prior_only"
    if name in contract.performance_files:
        return "performance_training"
    if name in contract.phase_files:
        return "phase_training_experimental"
    return "metadata_only"


def reviewer_guardrail_text() -> str:
    return "\n".join(
        [
            "- MPEA is the only performance label source.",
            "- Experimental phase datasets are used for phase-risk classification.",
            "- DFT/DISMA/CALPHAD are prior/OOD/filter only, not labels.",
            "- Bridge data are excluded from training and scoring.",
            "- NanoIndent is not mixed with bulk Vickers HV.",
            "- RCV-LB-2026 is an interpolation benchmark, not alloy-family extrapolation or coating validation.",
        ]
    )
