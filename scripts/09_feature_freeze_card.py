from __future__ import annotations

import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import DATA, REPORTS
from hea_v7.feature_bank import SOURCE_RELEASE_FREEZE_NAME, TASK_RELEASES
from hea_v7.feature_qa import forbidden_columns, target_leakage_names
from hea_v7.io import write_markdown


FEATURE_RELEASE_NAME = "feature_release_v7_active_2026_pre_model"


def fail(message: str) -> None:
    raise SystemExit(f"[FEATURE FREEZE FAILED] {message}")


def verify_task(task: str, release_file: Path) -> dict[str, Any]:
    task_dir = DATA / "features" / task
    active_path = task_dir / "X_all_active.parquet"
    active_manifest_path = task_dir / "active_feature_manifest.json"
    activation_manifest_path = task_dir / "feature_activation_manifest.csv"

    for path in [active_path, active_manifest_path, activation_manifest_path]:
        if not path.exists():
            fail(f"Missing required active feature file for {task}: {path}")

    release = pd.read_csv(release_file)
    active = pd.read_parquet(active_path)
    activation = pd.read_csv(activation_manifest_path)
    active_manifest = json.loads(active_manifest_path.read_text(encoding="utf-8"))

    if "release_row_id" not in active.columns:
        fail(f"{task}: X_all_active is missing release_row_id")
    if len(active) != len(release):
        fail(f"{task}: active row count {len(active)} does not match release row count {len(release)}")

    feature_cols = [col for col in active.columns if col != "release_row_id"]
    all_nan_active = [col for col in feature_cols if active[col].isna().all()]
    forbidden_active = forbidden_columns(feature_cols)
    leakage_active = target_leakage_names(feature_cols)
    if all_nan_active:
        fail(f"{task}: all-NaN active columns found: {all_nan_active}")
    if forbidden_active:
        fail(f"{task}: forbidden active columns found: {forbidden_active}")
    if leakage_active:
        fail(f"{task}: leakage-like active columns found: {leakage_active}")

    deferred_cols = [
        "delta_h_mix_kj_mol",
        "delta_h_mix_kj_mol_strict",
        "delta_h_mix_partial_kj_mol",
        "omega_parameter",
        "omega_parameter_strict",
        "omega_partial_parameter",
    ]
    active_deferred = [col for col in deferred_cols if col in active.columns]
    if active_deferred:
        fail(f"{task}: delta_h_mix/omega columns should be inactive but are active: {active_deferred}")

    entropy_cols = [
        "ideal_configurational_entropy_R_units",
        "ideal_configurational_entropy_J_molK",
    ]
    inactive_entropy = [col for col in entropy_cols if col not in active.columns]
    if inactive_entropy:
        fail(f"{task}: ideal entropy columns should remain active: {inactive_entropy}")
    if active[entropy_cols].isna().any().any():
        fail(f"{task}: active ideal entropy columns contain NaN")

    group_counts = (
        activation[activation["active_for_modeling"].astype(str).str.lower().eq("true")]
        .groupby("feature_set")
        .size()
        .to_dict()
    )
    inactive_reasons = Counter(
        activation.loc[
            ~activation["active_for_modeling"].astype(str).str.lower().eq("true"),
            "inactive_reason",
        ].fillna("")
    )

    return {
        "task": task,
        "release_file": str(release_file.as_posix()),
        "X_all_active_path": str(active_path.as_posix()),
        "active_manifest_path": str(active_manifest_path.as_posix()),
        "activation_manifest_path": str(activation_manifest_path.as_posix()),
        "row_count": len(active),
        "active_feature_count": len(feature_cols),
        "inactive_feature_count": int(active_manifest["inactive_feature_count"]),
        "validation_status": "passed",
        "feature_group_counts": group_counts,
        "inactive_reasons": dict(inactive_reasons),
        "forbidden_active_count": len(forbidden_active),
        "leakage_active_count": len(leakage_active),
        "all_nan_active_count": len(all_nan_active),
        "thermo_deferred_active": bool(active_deferred),
        "ideal_entropy_active": all(col in active.columns for col in entropy_cols),
    }


def build_feature_freeze_card() -> dict[str, Any]:
    rows = [verify_task(task, release_file) for task, release_file in TASK_RELEASES.items()]
    index = pd.DataFrame(
        [
            {
                "task": row["task"],
                "release_file": row["release_file"],
                "X_all_active_path": row["X_all_active_path"],
                "active_manifest_path": row["active_manifest_path"],
                "activation_manifest_path": row["activation_manifest_path"],
                "row_count": row["row_count"],
                "active_feature_count": row["active_feature_count"],
                "inactive_feature_count": row["inactive_feature_count"],
                "validation_status": row["validation_status"],
            }
            for row in rows
        ]
    )
    index.to_csv(REPORTS / "feature_release_file_index.csv", index=False)
    write_freeze_card(rows)
    return {"rows": rows, "index": index}


def write_freeze_card(rows: list[dict[str, Any]]) -> None:
    raw_audit = REPORTS / "local_raw_descriptor_column_audit.csv"
    raw_audit_status = "present" if raw_audit.exists() else "missing"
    thermo_deferred = not any(row["thermo_deferred_active"] for row in rows)
    ideal_entropy_active = all(row["ideal_entropy_active"] for row in rows)

    lines = [
        f"- Feature release name: `{FEATURE_RELEASE_NAME}`",
        f"- Linked data release name: `{SOURCE_RELEASE_FREEZE_NAME}`",
        f"- Generation datetime: `{datetime.now().isoformat(timespec='seconds')}`",
        "",
        "Tasks:",
        *[f"- {row['task']}" for row in rows],
        "",
        "Row count and active feature count per task:",
        *[
            f"- {row['task']}: rows={row['row_count']}, active={row['active_feature_count']}, inactive={row['inactive_feature_count']}"
            for row in rows
        ],
        "",
        "Feature group counts:",
    ]
    for row in rows:
        group_text = ", ".join(
            f"{group}={count}" for group, count in sorted(row["feature_group_counts"].items())
        )
        lines.append(f"- {row['task']}: {group_text}")
    lines.extend(
        [
            "",
            f"- Thermo deferred status: delta_h_mix/omega inactive = {thermo_deferred}",
            f"- Ideal entropy active: {ideal_entropy_active}",
            f"- Local raw descriptor audit status: {raw_audit_status}",
            "",
            "Known limitations:",
            "- Binary mixing enthalpy and omega descriptors remain archived but inactive until a verified binary enthalpy table is supplied.",
            "- High-correlation features are reported in QA but not removed in S2.",
            "- Constant features may remain active unless forbidden, all-NaN, nonnumeric, infinite, or thermo-deferred.",
            "- Active feature views are deterministic pre-model descriptors only.",
            "",
            "This feature release contains deterministic pre-model descriptors only. No target-aware feature selection, model training, SHAP, LASSO, GA, RFECV, SFS, or permutation importance has been performed.",
        ]
    )
    write_markdown(REPORTS / "feature_freeze_card.md", "Feature freeze card", lines)


def main() -> None:
    result = build_feature_freeze_card()
    print(f"[OK] Feature freeze card written for {len(result['rows'])} tasks")
    for row in result["rows"]:
        print(
            f"[OK] {row['task']}: rows={row['row_count']}, "
            f"active={row['active_feature_count']}, inactive={row['inactive_feature_count']}"
        )


if __name__ == "__main__":
    main()
