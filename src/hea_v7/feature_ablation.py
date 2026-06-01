from __future__ import annotations

import json
from typing import Any

from hea_v7.contracts import CONFIGS, DATA, REPORTS, load_yaml
from hea_v7.io import write_markdown


def load_feature_ablation() -> dict[str, Any]:
    return load_yaml(CONFIGS / "feature_ablation.yaml")


def validate_feature_ablation() -> dict[str, Any]:
    cfg = load_feature_ablation()
    if cfg["default_formal_model_input"] != "X_all_active.parquet":
        raise ValueError("default formal model input must be X_all_active.parquet")
    if not cfg["inactive_feature_policy"]["inactive_thermo_descriptors_excluded"]:
        raise ValueError("inactive thermo descriptors must remain excluded")
    panels = cfg["panels"]
    required = [
        "A0_X_comp",
        "A1_X_comp_plus_phys",
        "A2_X_comp_plus_phys_plus_thermo_active",
        "A3_X_comp_plus_phys_plus_feconicralti",
        "A4_X_all_active",
        "A5_X_all_active_without_processing_context",
    ]
    missing = [panel for panel in required if panel not in panels]
    if missing:
        raise ValueError(f"missing feature ablation panels: {missing}")
    for task_dir in (DATA / "features").iterdir():
        manifest_path = task_dir / "active_feature_manifest.json"
        if manifest_path.exists():
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            inactive = set(manifest["inactive_feature_columns"])
            if any("delta_h_mix" in col or "omega" in col for col in inactive):
                continue
            raise ValueError(f"{task_dir.name}: expected inactive thermo descriptors in active manifest")
    return cfg


def write_feature_ablation_card(cfg: dict[str, Any]) -> None:
    lines = [
        "No model was trained in S4.0.",
        "Smoke test metrics are not formal performance.",
        "RCV-LB-2026 Track A is interpolation benchmark.",
        "Track B is robustness stress test only.",
        "All preprocessing/feature selection/tuning must be inside CV.",
        "No SHAP/LASSO/GA/RFECV/SFS/permutation importance has been run yet.",
        "`dataset/` was not modified.",
        "",
        f"- Default formal model input: `{cfg['default_formal_model_input']}`.",
        "- Panels are constructed from active feature manifests only.",
        "- Inactive thermo descriptors remain excluded.",
        "- `release_row_id` is non-feature.",
        "",
        "Panels:",
    ]
    for name, panel in cfg["panels"].items():
        lines.append(f"- {name}: include={', '.join(panel['include_feature_sets'])}")
    write_markdown(REPORTS / "feature_ablation_card.md", "Feature ablation card", lines)
