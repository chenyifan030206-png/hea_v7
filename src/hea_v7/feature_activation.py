from __future__ import annotations

import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from hea_v7.contracts import DATA, DATASET, REPORTS, assign_role, load_yaml
from hea_v7.feature_bank import FEATURE_SETS, SOURCE_RELEASE_FREEZE_NAME, TASK_RELEASES
from hea_v7.feature_qa import ALLOWED_SCORE_COLUMNS, FORBIDDEN_EXACT, FORBIDDEN_SUBSTRINGS
from hea_v7.io import write_markdown


THERMO_DEFERRED_TOKENS = ("delta_h_mix", "omega")
DESCRIPTOR_KEYWORDS = [
    "hmix",
    "h_mix",
    "delta_h",
    "deltah",
    "enthalpy",
    "mixing enthalpy",
    "omega",
    "Ω",
    "delta",
    "atomic size",
    "vec",
    "entropy",
    "smix",
    "s_mix",
]


def build_active_feature_views() -> dict[str, Any]:
    summaries: list[dict[str, Any]] = []
    for task in TASK_RELEASES:
        summaries.append(build_task_active_view(task))
    summary_df = pd.DataFrame(summaries)
    summary_df.to_csv(REPORTS / "feature_activation_summary.csv", index=False)
    write_activation_summary(summary_df)
    raw_audit = audit_local_raw_descriptor_columns()
    write_thermo_deferred_gate(summary_df)
    return {"summary": summary_df, "raw_descriptor_audit": raw_audit}


def build_task_active_view(task: str) -> dict[str, Any]:
    task_dir = DATA / "features" / task
    x_all = pd.read_parquet(task_dir / "X_all.parquet")
    manifest = json.loads((task_dir / "feature_manifest.json").read_text(encoding="utf-8"))
    set_map = feature_set_lookup(manifest)
    feature_cols = [col for col in x_all.columns if col != "release_row_id"]
    rows: list[dict[str, Any]] = []
    active_cols: list[str] = []
    inactive_cols: list[str] = []

    for col in feature_cols:
        series = x_all[col]
        flags = activation_flags(col, series)
        active = not (
            flags["all_nan_flag"]
            or flags["infinite_flag"]
            or flags["forbidden_name_flag"]
            or flags["leakage_name_flag"]
            or not flags["numeric_dtype_flag"]
            or flags["thermo_deferred_flag"]
        )
        reason = ""
        if not active:
            reason = inactive_reason(flags)
            inactive_cols.append(col)
        else:
            active_cols.append(col)
        rows.append(
            {
                "feature_name": col,
                "feature_set": set_map.get(col, "unknown"),
                "active_for_modeling": bool(active),
                "inactive_reason": reason,
                "all_nan_flag": flags["all_nan_flag"],
                "high_missingness_flag": flags["high_missingness_flag"],
                "constant_flag": flags["constant_flag"],
                "forbidden_name_flag": flags["forbidden_name_flag"],
                "leakage_name_flag": flags["leakage_name_flag"],
                "numeric_dtype_flag": flags["numeric_dtype_flag"],
                "nan_fraction": flags["nan_fraction"],
                "source_task": task,
            }
        )

    activation = pd.DataFrame(rows)
    activation.to_csv(task_dir / "feature_activation_manifest.csv", index=False)
    active_view = x_all[["release_row_id", *active_cols]].copy()
    active_view.to_parquet(task_dir / "X_all_active.parquet", index=False)
    reason_counts = Counter(reason for reason in activation["inactive_reason"] if reason)
    active_manifest = {
        "task": task,
        "original_feature_count": len(feature_cols),
        "active_feature_count": len(active_cols),
        "inactive_feature_count": len(inactive_cols),
        "inactive_reasons_summary": dict(sorted(reason_counts.items())),
        "active_feature_columns": active_cols,
        "inactive_feature_columns": inactive_cols,
        "generation_timestamp": datetime.now().isoformat(timespec="seconds"),
        "source_release_freeze_name": SOURCE_RELEASE_FREEZE_NAME,
    }
    (task_dir / "active_feature_manifest.json").write_text(
        json.dumps(active_manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return {
        "task": task,
        "original_feature_count": len(feature_cols),
        "active_feature_count": len(active_cols),
        "inactive_feature_count": len(inactive_cols),
        "inactive_all_nan_count": int(activation["all_nan_flag"].sum()),
        "inactive_thermo_deferred_count": int(activation["inactive_reason"].eq("inactive_until_verified_binary_enthalpy_table").sum()),
        "forbidden_inactive_count": int(activation["forbidden_name_flag"].sum()),
        "leakage_inactive_count": int(activation["leakage_name_flag"].sum()),
        "constant_feature_count": int(activation["constant_flag"].sum()),
        "x_all_active_path": str((task_dir / "X_all_active.parquet").as_posix()),
        "row_count_matches": len(active_view) == len(x_all),
        "all_nan_active_count": int(active_view.drop(columns=["release_row_id"]).isna().all().sum()),
    }


def feature_set_lookup(manifest: dict[str, Any]) -> dict[str, str]:
    lookup = {}
    for feature_set, cols in manifest["feature_columns"].items():
        for col in cols:
            lookup[col] = feature_set
    return lookup


def activation_flags(col: str, series: pd.Series) -> dict[str, Any]:
    numeric = pd.api.types.is_numeric_dtype(series)
    nan_fraction = float(series.isna().mean())
    forbidden = forbidden_name(col)
    leakage = leakage_name(col)
    inf = False
    if numeric:
        values = pd.to_numeric(series, errors="coerce")
        inf = bool(np.isinf(values).any())
    return {
        "all_nan_flag": bool(series.isna().all()),
        "high_missingness_flag": nan_fraction > 0.80,
        "constant_flag": bool(series.nunique(dropna=False) <= 1 and not series.isna().all()),
        "forbidden_name_flag": forbidden,
        "leakage_name_flag": leakage,
        "numeric_dtype_flag": bool(numeric),
        "nan_fraction": nan_fraction,
        "infinite_flag": inf,
        "thermo_deferred_flag": is_thermo_deferred(col, series),
    }


def forbidden_name(col: str) -> bool:
    lower = col.lower()
    if col in FORBIDDEN_EXACT:
        return True
    if "score" in lower and col not in ALLOWED_SCORE_COLUMNS:
        return True
    return any(token in lower for token in FORBIDDEN_SUBSTRINGS)


def leakage_name(col: str) -> bool:
    return forbidden_name(col)


def is_thermo_deferred(col: str, series: pd.Series) -> bool:
    lower = col.lower()
    if not any(token in lower for token in THERMO_DEFERRED_TOKENS):
        return False
    return bool(series.isna().all() or pd.to_numeric(series, errors="coerce").notna().mean() == 0.0)


def inactive_reason(flags: dict[str, Any]) -> str:
    if flags["thermo_deferred_flag"]:
        return "inactive_until_verified_binary_enthalpy_table"
    if flags["all_nan_flag"]:
        return "all_nan"
    if flags["infinite_flag"]:
        return "infinite_values"
    if flags["forbidden_name_flag"]:
        return "forbidden_name"
    if flags["leakage_name_flag"]:
        return "leakage_name"
    if not flags["numeric_dtype_flag"]:
        return "non_numeric"
    return "inactive"


def audit_local_raw_descriptor_columns() -> pd.DataFrame:
    rows: list[dict[str, str]] = []
    for path in sorted(DATASET.rglob("*")):
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix == ".csv":
            rows.extend(audit_csv_headers(path))
        elif suffix in {".xlsx", ".xls"}:
            rows.extend(audit_excel_headers(path))
    df = pd.DataFrame(
        rows,
        columns=["file", "sheet_if_excel", "column_name", "matched_keyword", "role_from_contract_if_available", "note"],
    )
    df.to_csv(REPORTS / "local_raw_descriptor_column_audit.csv", index=False)
    write_raw_descriptor_audit_md(df)
    return df


def audit_csv_headers(path: Path) -> list[dict[str, str]]:
    try:
        columns = list(pd.read_csv(path, nrows=0, encoding="utf-8").columns)
    except UnicodeDecodeError:
        columns = list(pd.read_csv(path, nrows=0, encoding="latin1").columns)
    return header_matches(path, "", columns)


def audit_excel_headers(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    try:
        xls = pd.ExcelFile(path)
    except Exception:
        return rows
    for sheet in xls.sheet_names:
        try:
            columns = list(pd.read_excel(path, sheet_name=sheet, nrows=0).columns)
        except Exception:
            continue
        rows.extend(header_matches(path, sheet, columns))
    return rows


def header_matches(path: Path, sheet: str, columns: list[object]) -> list[dict[str, str]]:
    rows = []
    role = assign_role(Path("dataset") / path.relative_to(DATASET))
    for col in columns:
        name = str(col)
        lower = name.lower()
        for keyword in DESCRIPTOR_KEYWORDS:
            if keyword.lower() in lower or keyword == "Ω" and "Ω" in name:
                rows.append(
                    {
                        "file": str(path.relative_to(DATASET.parent).as_posix()),
                        "sheet_if_excel": sheet,
                        "column_name": name,
                        "matched_keyword": keyword,
                        "role_from_contract_if_available": role,
                        "note": "Column-name audit only; not used as model feature.",
                    }
                )
                break
    return rows


def write_raw_descriptor_audit_md(df: pd.DataFrame) -> None:
    lines = [
        f"- Matched columns: {len(df)}",
        "- This is only a column-name audit.",
        "- Raw descriptor columns are not used as model features.",
        "- Raw descriptor columns are not merged into `data/features`.",
        "",
        "Matches by role:",
    ]
    if df.empty:
        lines.append("- none")
    else:
        counts = df.groupby("role_from_contract_if_available").size().to_dict()
        lines.extend(f"- {role}: {count}" for role, count in sorted(counts.items()))
    write_markdown(REPORTS / "local_raw_descriptor_column_audit.md", "Local raw descriptor column audit", lines)


def write_thermo_deferred_gate(summary: pd.DataFrame) -> None:
    thermo_cfg = load_yaml(Path("configs") / "thermo_binary_enthalpy.yaml")
    values = thermo_cfg.get("values") or {}
    coverage = pd.read_csv(REPORTS / "thermo_descriptor_coverage.csv")
    lines = [
        "- Binary mixing enthalpy YAML schema exists.",
        f"- Currently verified pair count: {len(values)}.",
        f"- Strict delta_h_mix coverage: {coverage['delta_h_mix_strict_coverage'].max():.3f}.",
        f"- Partial delta_h_mix coverage: {coverage['delta_h_mix_partial_coverage'].max():.3f}.",
        f"- Strict omega coverage: {coverage['omega_strict_coverage'].max():.3f}.",
        f"- Partial omega coverage: {coverage['omega_partial_coverage'].max():.3f}.",
        "- delta_h_mix/omega columns are archived but inactive for modeling.",
        "- Unknown pair enthalpies were not filled with zero.",
        "- Future activation requires a verified binary enthalpy table with source, unit, convention, and checksum/manual review.",
        "- Ideal configurational entropy remains active because it is composition-deterministic.",
        "- VEC, atomic size mismatch, and electronegativity mismatch remain active through X_phys_basic.",
    ]
    write_markdown(REPORTS / "thermo_descriptor_deferred_gate.md", "Thermo descriptor deferred gate", lines)


def write_activation_summary(summary: pd.DataFrame) -> None:
    lines = ["Feature activation by task:"]
    for row in summary.itertuples(index=False):
        lines.append(
            f"- {row.task}: original={row.original_feature_count}, active={row.active_feature_count}, inactive={row.inactive_feature_count}, thermo_deferred={row.inactive_thermo_deferred_count}, path=`{row.x_all_active_path}`"
        )
    lines.extend(
        [
            "",
            "- High-correlation features remain active.",
            "- Constant features remain active unless all-NaN, nonnumeric, forbidden, infinite, or thermo-deferred.",
            "- Archived feature banks are preserved.",
        ]
    )
    write_markdown(REPORTS / "feature_activation_summary.md", "Feature activation summary", lines)
