from __future__ import annotations

from pathlib import Path
from typing import Any

from hea_v7.contracts import CONFIGS, DATA, REPORTS, load_yaml
from hea_v7.io import write_markdown


PROTOCOL_NAME = "benchmark_protocol_v7_rcv_lb_2026"
DATA_RELEASE = "release_v7_data_2026_pre_model"
FEATURE_RELEASE = "feature_release_v7_active_2026_pre_model"


def load_benchmark_protocol() -> dict[str, Any]:
    return load_yaml(CONFIGS / "benchmark_protocol.yaml")


def validate_benchmark_protocol() -> dict[str, Any]:
    protocol = load_benchmark_protocol()
    meta = protocol["protocol"]
    errors: list[str] = []
    if meta["name"] != PROTOCOL_NAME:
        errors.append("protocol name mismatch")
    if meta["data_release"] != DATA_RELEASE:
        errors.append("data release mismatch")
    if meta["feature_release"] != FEATURE_RELEASE:
        errors.append("feature release mismatch")
    if meta["default_feature_input"] != "X_all_active.parquet":
        errors.append("default feature input must be X_all_active.parquet")
    if not meta.get("no_training_in_s4_0", False):
        errors.append("S4.0 no-training flag must be true")
    for task in protocol["tasks"]:
        active = DATA / "features" / task / "X_all_active.parquet"
        manifest = DATA / "features" / task / "active_feature_manifest.json"
        if not active.exists():
            errors.append(f"missing active features for {task}")
        if not manifest.exists():
            errors.append(f"missing active manifest for {task}")
    if errors:
        raise ValueError("; ".join(errors))
    return protocol


def write_benchmark_protocol_card(protocol: dict[str, Any]) -> None:
    track_a = protocol["validation_design"]["track_a_main"]
    lines = [
        f"- Protocol name: `{protocol['protocol']['name']}`",
        f"- Linked data release: `{protocol['protocol']['data_release']}`",
        f"- Linked feature release: `{protocol['protocol']['feature_release']}`",
        "- Default formal model input: `X_all_active.parquet`.",
        "",
        "Tasks:",
    ]
    for task, spec in protocol["tasks"].items():
        lines.append(
            f"- {task}: {spec['role']}; primary metrics={', '.join(spec['primary_metrics'])}"
        )
    lines.extend(
        [
            "",
            "Validation design:",
            f"- Track A: {track_a['name']}; interpretation={track_a['interpretation']}.",
            "- Track B: DOI GroupKFold, alloy-family GroupKFold, and phase source-held-out robustness stress tests only.",
            "- Track C: train on all trusted data after model selection for later candidate screening; no benchmark metrics.",
            "",
            "Policy:",
            "- No model was trained in S4.0.",
            "- Smoke test metrics are not formal performance.",
            "- RCV-LB-2026 Track A is an interpolation benchmark.",
            "- Track B is robustness stress test only.",
            "- All preprocessing, feature selection, and tuning must be inside CV.",
            "- No SHAP/LASSO/GA/RFECV/SFS/permutation importance has been run yet.",
            "- `dataset/` was not modified.",
        ]
    )
    write_markdown(REPORTS / "benchmark_protocol_card.md", "Benchmark protocol card", lines)
