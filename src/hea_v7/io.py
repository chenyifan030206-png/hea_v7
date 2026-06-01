from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd


SUPPORTED_TABLE_SUFFIXES = {".csv", ".xlsx", ".xls", ".json", ".jsonl"}


def read_table(path: Path, nrows: int | None = None) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        last_error: Exception | None = None
        for encoding in ("utf-8", "utf-8-sig", "latin1", "cp1252"):
            try:
                return pd.read_csv(path, nrows=nrows, encoding=encoding)
            except UnicodeDecodeError as exc:
                last_error = exc
        raise last_error or ValueError(f"Could not read CSV: {path}")
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path, nrows=nrows)
    if suffix == ".jsonl":
        rows: list[dict[str, Any]] = []
        with path.open("r", encoding="utf-8") as handle:
            for idx, line in enumerate(handle):
                if nrows is not None and idx >= nrows:
                    break
                rows.append(json.loads(line))
        return pd.DataFrame(rows)
    if suffix == ".json":
        return pd.read_json(path)
    raise ValueError(f"Unsupported tabular file suffix: {path.suffix}")


def table_shape_and_columns(path: Path) -> tuple[int | None, int | None, list[str], dict[str, float]]:
    try:
        df = read_table(path)
    except Exception:
        return None, None, [], {}
    missingness = {str(col): float(df[col].isna().mean()) for col in df.columns}
    return int(df.shape[0]), int(df.shape[1]), [str(col) for col in df.columns], missingness


def write_markdown(path: Path, title: str, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join([f"# {title}", "", *lines, ""]), encoding="utf-8")
