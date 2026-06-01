from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from hea_v7.contracts import DATA, REPORTS
from hea_v7.feature_bank import FEATURE_SETS, TASK_RELEASES
from hea_v7.io import write_markdown


FORBIDDEN_SUBSTRINGS = [
    "target",
    "label",
    "class",
    "y_true",
    "y_pred",
    "prediction",
    "metric",
    "hardness",
    "yield",
    "tensile",
    "phase",
    "source",
    "doi",
    "title",
    "formula",
    "split_role",
    "repeat",
    "fold",
]
FORBIDDEN_EXACT = {"HV", "YS", "UTS", "Elongation", "row_id", "reference_id"}
ALLOWED_SCORE_COLUMNS = {"equiatomicity_score"}


def run_feature_quality_audit() -> dict[str, Any]:
    feature_root = DATA / "features"
    qa_rows: list[dict[str, Any]] = []
    missing_rows: list[dict[str, Any]] = []
    constant_rows: list[dict[str, Any]] = []
    forbidden_rows: list[dict[str, Any]] = []
    corr_rows: list[dict[str, Any]] = []
    manifest_rows: list[dict[str, Any]] = []

    for task, release_path in TASK_RELEASES.items():
        release = pd.read_csv(release_path)
        task_dir = feature_root / task
        manifest = json.loads((task_dir / "feature_manifest.json").read_text(encoding="utf-8"))
        manifest_rows.append(
            {
                "task": task,
                "row_count": manifest["row_count"],
                "x_all_feature_count": len(manifest["x_all_feature_columns"]),
                "feature_sets": "|".join(manifest["feature_set_names"]),
                "source_release_freeze_name": manifest["source_release_freeze_name"],
            }
        )
        for feature_set in [*FEATURE_SETS, "X_all"]:
            path = task_dir / f"{feature_set}.parquet"
            frame = pd.read_parquet(path)
            release_match = len(frame) == len(release)
            id_unique = frame["release_row_id"].is_unique
            feature_cols = [col for col in frame.columns if col != "release_row_id"]
            all_nan = [col for col in feature_cols if frame[col].isna().all()]
            constants = [
                col
                for col in feature_cols
                if frame[col].nunique(dropna=False) <= 1 and not frame[col].isna().all()
            ]
            inf_count = int(np.isinf(frame[feature_cols].select_dtypes(include=[np.number])).sum().sum())
            duplicate_names = len(feature_cols) - len(set(feature_cols))
            numeric_ok = all(pd.api.types.is_numeric_dtype(frame[col]) for col in feature_cols)
            forbidden = forbidden_columns(feature_cols)
            target_leak = target_leakage_names(feature_cols)
            comp_sane = composition_fraction_sanity(frame) if feature_set in {"X_comp", "X_all"} else True

            qa_rows.append(
                {
                    "task": task,
                    "feature_set": feature_set,
                    "row_count": len(frame),
                    "feature_count": len(feature_cols),
                    "all_nan_columns": "|".join(all_nan),
                    "all_nan_column_count": len(all_nan),
                    "constant_column_count": len(constants),
                    "infinite_value_count": inf_count,
                    "duplicate_feature_name_count": duplicate_names,
                    "forbidden_column_count": len(forbidden),
                    "target_leakage_name_count": len(target_leak),
                    "numeric_dtype_check": bool(numeric_ok),
                    "composition_fraction_sanity_check": bool(comp_sane),
                    "release_row_id_unique": bool(id_unique),
                    "row_count_matches_release": bool(release_match),
                }
            )
            for col in feature_cols:
                nan_frac = float(frame[col].isna().mean())
                missing_rows.append(
                    {
                        "task": task,
                        "feature_set": feature_set,
                        "column": col,
                        "nan_fraction": nan_frac,
                        "high_missingness_gt_80pct": nan_frac > 0.80,
                    }
                )
            for col in constants:
                constant_rows.append({"task": task, "feature_set": feature_set, "column": col})
            for col in forbidden:
                forbidden_rows.append(
                    {
                        "task": task,
                        "feature_set": feature_set,
                        "column": col,
                        "reason": "forbidden or target-leakage-like name",
                    }
                )

        x_all = pd.read_parquet(task_dir / "X_all.parquet")
        corr_rows.extend(high_correlation_pairs(task, x_all))

    qa = pd.DataFrame(qa_rows)
    missing = pd.DataFrame(missing_rows)
    constants = pd.DataFrame(constant_rows)
    forbidden_df = pd.DataFrame(forbidden_rows, columns=["task", "feature_set", "column", "reason"])
    corr = pd.DataFrame(corr_rows, columns=["task", "feature_a", "feature_b", "abs_correlation"])
    manifests = pd.DataFrame(manifest_rows)

    qa.to_csv(REPORTS / "feature_quality_audit_table.csv", index=False)
    missing.to_csv(REPORTS / "feature_missingness_summary.csv", index=False)
    constants.to_csv(REPORTS / "feature_constant_columns.csv", index=False)
    forbidden_df.to_csv(REPORTS / "feature_forbidden_column_audit.csv", index=False)
    corr.to_csv(REPORTS / "feature_high_correlation_pairs.csv", index=False)
    manifests.to_csv(REPORTS / "feature_manifest_summary.csv", index=False)

    write_quality_report(qa, missing, forbidden_df, corr)
    return {
        "qa": qa,
        "missing": missing,
        "forbidden": forbidden_df,
        "correlations": corr,
        "manifests": manifests,
    }


def forbidden_columns(feature_cols: list[str]) -> list[str]:
    hits = []
    for col in feature_cols:
        lower = col.lower()
        if col in FORBIDDEN_EXACT:
            hits.append(col)
            continue
        if "score" in lower and col not in ALLOWED_SCORE_COLUMNS:
            hits.append(col)
            continue
        if any(token in lower for token in FORBIDDEN_SUBSTRINGS):
            hits.append(col)
    return sorted(set(hits))


def target_leakage_names(feature_cols: list[str]) -> list[str]:
    return forbidden_columns(feature_cols)


def composition_fraction_sanity(frame: pd.DataFrame) -> bool:
    at_cols = [col for col in frame.columns if col.startswith("at_")]
    if not at_cols:
        return True
    sums = frame[at_cols].sum(axis=1)
    return bool(np.allclose(sums.to_numpy(), 1.0, atol=1e-6))


def high_correlation_pairs(task: str, frame: pd.DataFrame) -> list[dict[str, Any]]:
    feature_cols = [col for col in frame.columns if col != "release_row_id"]
    numeric = frame[feature_cols].select_dtypes(include=[np.number])
    numeric = numeric.dropna(axis=1, how="all")
    if numeric.shape[1] < 2:
        return []
    corr = numeric.corr().abs()
    rows = []
    cols = list(corr.columns)
    for i, left in enumerate(cols):
        for right in cols[i + 1 :]:
            value = corr.loc[left, right]
            if pd.notna(value) and value > 0.995:
                rows.append(
                    {
                        "task": task,
                        "feature_a": left,
                        "feature_b": right,
                        "abs_correlation": float(value),
                    }
                )
    return rows


def write_quality_report(
    qa: pd.DataFrame, missing: pd.DataFrame, forbidden: pd.DataFrame, corr: pd.DataFrame
) -> None:
    all_nan = int(qa["all_nan_column_count"].sum()) if not qa.empty else 0
    high_missing = missing[missing["high_missingness_gt_80pct"]] if not missing.empty else missing
    inf_values = int(qa["infinite_value_count"].sum()) if not qa.empty else 0
    write_markdown(
        REPORTS / "feature_quality_audit.md",
        "Feature quality audit",
        [
            f"- Feature tables audited: {len(qa)}",
            f"- Forbidden columns found: {len(forbidden)}",
            f"- Target leakage-like names found: {len(forbidden)}",
            f"- Infinite values found: {inf_values}",
            f"- All-NaN column occurrences: {all_nan}",
            f"- High-missingness column occurrences (>80%): {len(high_missing)}",
            f"- High absolute correlation pairs > 0.995: {len(corr)}",
            "- High-correlation features are reported but not removed.",
            "- No fitted imputation, scaling, feature selection, model fitting, or prediction generation is performed.",
        ],
    )
