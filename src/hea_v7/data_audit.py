from __future__ import annotations

from collections import Counter
from pathlib import Path

import pandas as pd

from hea_v7.contracts import DATA, DATASET, REPORTS, assign_role, ensure_output_dirs, load_data_contract
from hea_v7.io import SUPPORTED_TABLE_SUFFIXES, table_shape_and_columns, write_markdown


def audit_dataset(dataset_root: Path = DATASET) -> dict[str, object]:
    ensure_output_dirs()
    contract = load_data_contract()
    inventory_rows: list[dict[str, object]] = []
    role_rows: list[dict[str, object]] = []
    column_rows: list[dict[str, object]] = []
    forbidden_rows: list[dict[str, object]] = []

    files = sorted(path for path in dataset_root.rglob("*") if path.is_file())
    for path in files:
        rel = path.relative_to(dataset_root.parent).as_posix()
        role = assign_role(Path(rel), contract)
        rows = cols = None
        columns: list[str] = []
        missingness: dict[str, float] = {}
        if path.suffix.lower() in SUPPORTED_TABLE_SUFFIXES:
            rows, cols, columns, missingness = table_shape_and_columns(path)

        inventory_rows.append(
            {
                "file_name": path.name,
                "path": rel,
                "extension": path.suffix.lower(),
                "size_bytes": path.stat().st_size,
                "row_count": rows,
                "column_count": cols,
                "columns": "|".join(columns),
            }
        )
        role_rows.append({"file_name": path.name, "path": rel, "role": role})
        for col in columns:
            column_rows.append(
                {
                    "file_name": path.name,
                    "path": rel,
                    "role": role,
                    "column": col,
                    "missing_fraction": missingness.get(col),
                }
            )
        forbidden_rows.append(
            {
                "file_name": path.name,
                "path": rel,
                "role": role,
                "performance_training_allowed": role == "performance_training",
                "phase_training_allowed": role
                in {"phase_training_experimental", "external_phase_training_experimental"},
                "candidate_scoring_allowed": role not in {"excluded_from_training", "nanoindent_auxiliary"},
                "guardrail_note": guardrail_note(role),
            }
        )

    inventory = pd.DataFrame(inventory_rows)
    role_audit = pd.DataFrame(role_rows)
    column_audit = pd.DataFrame(column_rows)
    forbidden = pd.DataFrame(forbidden_rows)

    inventory.to_csv(DATA / "audit" / "dataset_inventory.csv", index=False)
    role_audit.to_csv(DATA / "audit" / "dataset_role_audit.csv", index=False)
    column_audit.to_csv(DATA / "audit" / "dataset_column_audit.csv", index=False)
    forbidden.to_csv(DATA / "audit" / "forbidden_usage_audit.csv", index=False)

    role_counts = Counter(role_audit["role"]) if not role_audit.empty else Counter()
    write_markdown(
        REPORTS / "data_audit.md",
        "Data audit",
        [
            f"- Files scanned: {len(files)}",
            "- Role counts:",
            *[f"  - {role}: {count}" for role, count in sorted(role_counts.items())],
            "",
            "Guardrails:",
            "- MPEA is the only performance label source.",
            "- Experimental phase datasets are used for phase-risk classification.",
            "- DFT/DISMA/CALPHAD are prior/OOD/filter only, not labels.",
            "- Bridge data are excluded from training and scoring.",
            "- NanoIndent is not mixed with bulk Vickers HV.",
            "- RCV-LB-2026 is an interpolation benchmark, not alloy-family extrapolation or coating validation.",
        ],
    )
    return {"files_scanned": len(files), "role_counts": dict(role_counts)}


def guardrail_note(role: str) -> str:
    if role == "prior_only":
        return "Prior/OOD/filter only; never experimental labels."
    if role == "excluded_from_training":
        return "Excluded from training and scoring."
    if role == "nanoindent_auxiliary":
        return "Auxiliary nanoindentation only; not bulk Vickers HV."
    return ""
