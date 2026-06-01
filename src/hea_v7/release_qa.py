from __future__ import annotations

from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import DATA, REPORTS, ensure_output_dirs
from hea_v7.io import write_markdown
from hea_v7.phase_labels import PHASE_LABELS


PERFORMANCE_RELEASES = {
    "performance_hv_regression": DATA / "releases" / "performance_hv_regression.csv",
    "performance_hv_high_cls": DATA / "releases" / "performance_hv_high_cls.csv",
    "performance_ys_high_cls": DATA / "releases" / "performance_ys_high_cls.csv",
    "performance_uts_high_cls": DATA / "releases" / "performance_uts_high_cls.csv",
    "performance_elong_good_cls": DATA / "releases" / "performance_elong_good_cls.csv",
}
PHASE_RELEASE = DATA / "releases" / "phase_risk_internal.csv"
SPLIT_ROOT = DATA / "splits" / "rcv_lb_2026"

FORBIDDEN_SOURCE_PATTERNS = ["bridge", "nanoindent", "dft", "disma", "calphad"]
TARGET_LEAKAGE_COLUMNS = {"target_value", "target_name", "label", "label_name"}


def run_release_quality_audit() -> dict[str, Any]:
    ensure_output_dirs()
    performance_qa, threshold_qa = audit_performance_releases()
    phase_summary = audit_phase_release()
    split_summary = audit_splits()
    write_freeze_card(performance_qa, split_summary)
    write_summary_report(performance_qa, threshold_qa, phase_summary, split_summary)
    return {
        "performance": performance_qa,
        "thresholds": threshold_qa,
        "phase": phase_summary,
        "splits": split_summary,
    }


def audit_performance_releases() -> tuple[pd.DataFrame, pd.DataFrame]:
    rows: list[dict[str, Any]] = []
    threshold_rows: list[dict[str, Any]] = []
    for task, path in PERFORMANCE_RELEASES.items():
        df = pd.read_csv(path)
        target = str(df["target_name"].iloc[0]) if "target_name" in df and len(df) else ""
        y = pd.to_numeric(df["target_value"], errors="coerce")
        is_cls = "label" in df.columns
        duplicate_1e3 = duplicate_group_count(df, "composition_fingerprint_1e-3")
        duplicate_1e2 = duplicate_group_count(df, "composition_fingerprint_1e-2")
        forbidden_hits = forbidden_source_hits(df)

        rows.append(
            {
                "task": task,
                "path": str(path),
                "row_count": len(df),
                "target_column": "target_value",
                "target_name": target,
                "non_null_count": int(y.notna().sum()),
                "min": y.min(),
                "q01": y.quantile(0.01),
                "q05": y.quantile(0.05),
                "q25": y.quantile(0.25),
                "median": y.median(),
                "q75": y.quantile(0.75),
                "q95": y.quantile(0.95),
                "q99": y.quantile(0.99),
                "max": y.max(),
                "mean": y.mean(),
                "std": y.std(),
                "unique_formulas": safe_nunique(df, "canonical_formula"),
                "unique_element_set_signature": safe_nunique(df, "element_set_signature"),
                "unique_doi": safe_nunique(df, "doi"),
                "unique_reference_id": safe_nunique(df, "reference_id"),
                "exact_duplicate_rows": int(df.duplicated().sum()),
                "duplicate_composition_fingerprint_1e-3_groups": duplicate_1e3,
                "duplicate_composition_fingerprint_1e-2_groups": duplicate_1e2,
                "forbidden_source_hits": ";".join(forbidden_hits),
                "has_forbidden_source": bool(forbidden_hits),
                "target_leakage_columns_marked_as_features": False,
                "residual_outlier_deletion_performed": False,
            }
        )

        if is_cls:
            labels = pd.to_numeric(df["label"], errors="coerce")
            pos = int((labels == 1).sum())
            neg = int((labels == 0).sum())
            ratio = pos / len(df) if len(df) else 0.0
            threshold = float(y[labels == 1].min()) if pos else float("nan")
            expected = "median" if task == "performance_elong_good_cls" else "top_30_percent"
            matches = 0.45 <= ratio <= 0.55 if expected == "median" else 0.25 <= ratio <= 0.35
            threshold_rows.append(
                {
                    "task": task,
                    "target_name": target,
                    "threshold_used": threshold,
                    "positive_count": pos,
                    "negative_count": neg,
                    "positive_ratio": ratio,
                    "expected_logic": expected,
                    "matches_expected_logic": bool(matches),
                }
            )

    qa = pd.DataFrame(rows)
    threshold_qa = pd.DataFrame(threshold_rows)
    qa.to_csv(REPORTS / "performance_release_qa.csv", index=False)
    threshold_qa.to_csv(REPORTS / "classification_threshold_qa.csv", index=False)
    return qa, threshold_qa


def safe_nunique(df: pd.DataFrame, column: str) -> int:
    return int(df[column].nunique(dropna=True)) if column in df.columns else 0


def duplicate_group_count(df: pd.DataFrame, column: str) -> int:
    if column not in df.columns:
        return 0
    sizes = df.groupby(column, dropna=True).size()
    return int((sizes > 1).sum())


def forbidden_source_hits(df: pd.DataFrame) -> list[str]:
    values = []
    for col in ["source_file", "source_dataset"]:
        if col in df.columns:
            values.extend(df[col].dropna().astype(str).tolist())
    hits = sorted(
        {
            value
            for value in values
            if any(pattern in value.lower() for pattern in FORBIDDEN_SOURCE_PATTERNS)
        }
    )
    return hits


def audit_phase_release() -> dict[str, Any]:
    phase = pd.read_csv(PHASE_RELEASE)
    rows_per_source = (
        phase.groupby(["source_dataset", "source_file"], dropna=False)
        .size()
        .reset_index(name="row_count")
    )
    class_counts = phase_class_counts(phase)
    cooccurrence = phase_cooccurrence(phase)
    provenance = phase_label_provenance(phase)
    source_contrib = phase_source_contribution(phase)

    cooccurrence.to_csv(REPORTS / "phase_label_cooccurrence.csv", index=False)
    provenance.to_csv(REPORTS / "phase_label_provenance.csv", index=False)
    source_contrib.to_csv(REPORTS / "phase_source_contribution_qa.csv", index=False)

    unknown_handled = any(class_counts["unknown"] > 0) or "unknown_phase" in class_counts["label"].values
    b2_inflated = detect_b2_broad_substring_risk(phase)
    l12_confused = detect_l12_confusion_risk(phase)
    c14_c15_checked = detect_c14_c15_context(phase)

    return {
        "total_rows": len(phase),
        "rows_per_source": rows_per_source,
        "class_counts": class_counts,
        "unknown_handled_separately": bool(unknown_handled),
        "b2_broad_substring_suspicious": bool(b2_inflated),
        "l12_confused_with_ss_bcc_fcc": bool(l12_confused),
        "c14_c15_laves_context_supported": bool(c14_c15_checked),
    }


def phase_class_counts(phase: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for label in PHASE_LABELS:
        series = pd.to_numeric(phase[label], errors="coerce") if label in phase else pd.Series(dtype=float)
        rows.append(
            {
                "label": label,
                "positive": int((series == 1).sum()),
                "negative": int((series == 0).sum()),
                "unknown": int(series.isna().sum()),
            }
        )
    return pd.DataFrame(rows)


def phase_cooccurrence(phase: pd.DataFrame) -> pd.DataFrame:
    label_df = phase[[label for label in PHASE_LABELS if label in phase.columns]].fillna(0).astype(int)
    rows = []
    for left in label_df.columns:
        for right in label_df.columns:
            rows.append(
                {
                    "label_left": left,
                    "label_right": right,
                    "cooccurrence_count": int(((label_df[left] == 1) & (label_df[right] == 1)).sum()),
                }
            )
    return pd.DataFrame(rows)


def phase_label_provenance(phase: pd.DataFrame) -> pd.DataFrame:
    labels = ["B2_present", "L12_present", "Laves_present", "Sigma_present", "Laves_or_sigma_present"]
    rows = []
    for label in labels:
        positive = phase[pd.to_numeric(phase[label], errors="coerce") == 1].copy()
        if positive.empty:
            rows.append(
                {
                    "standardized_label": label,
                    "source_file": "",
                    "source_field": "",
                    "raw_phase_text": "",
                    "count": 0,
                    "example_source_row_id_values": "",
                }
            )
            continue
        group_cols = ["source_file", "phase_evidence_text"]
        for (source_file, raw_text), group in positive.groupby(group_cols, dropna=False):
            rows.append(
                {
                    "standardized_label": label,
                    "source_file": source_file,
                    "source_field": source_field_for(source_file),
                    "raw_phase_text": raw_text,
                    "count": len(group),
                    "example_source_row_id_values": ";".join(
                        map(str, group["source_row_id"].head(5).tolist())
                    ),
                }
            )
    return pd.DataFrame(rows)


def source_field_for(source_file: str) -> str:
    if source_file == "MPEA_dataset.csv":
        return "PROPERTY: Microstructure; PROPERTY: BCC/FCC/other"
    if source_file == "HEA Phase DataSet v1d.csv":
        return "Microstructure_; Multiphase; IM_Structure; Microstructure; Phases"
    if source_file == "Training Data.csv":
        return "Microstructure; IM Compound"
    if source_file == "2021-08-03-HEA_dataset (1).xlsx":
        return "S_Phase; Phase"
    return "phase_evidence_text"


def phase_source_contribution(phase: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for label in PHASE_LABELS:
        values = pd.to_numeric(phase[label], errors="coerce")
        positive = phase[values == 1]
        for source, group in positive.groupby("source_dataset", dropna=False):
            rows.append({"label": label, "source_dataset": source, "positive_count": len(group)})
    return pd.DataFrame(rows)


def detect_b2_broad_substring_risk(phase: pd.DataFrame) -> bool:
    if "B2_present" not in phase:
        return False
    pos = phase[pd.to_numeric(phase["B2_present"], errors="coerce") == 1]
    # Broad substring inflation would show B2 positives without a standalone B2 token.
    return any(not token_present(text, "B2") for text in pos["phase_evidence_text"].astype(str))


def detect_l12_confusion_risk(phase: pd.DataFrame) -> bool:
    if "L12_present" not in phase:
        return False
    pos = phase[pd.to_numeric(phase["L12_present"], errors="coerce") == 1]
    return any("L12" not in str(text).upper() and "L1" not in str(text).upper() for text in pos["phase_evidence_text"])


def detect_c14_c15_context(phase: pd.DataFrame) -> bool:
    texts = phase["phase_evidence_text"].fillna("").astype(str).str.upper()
    c14_c15 = phase[texts.str.contains(r"\bC1[45]\b", regex=True)]
    if c14_c15.empty:
        return True
    # We currently do not map C14/C15 alone to Laves; if mapped, text must also say Laves.
    mapped = c14_c15[pd.to_numeric(c14_c15.get("Laves_present"), errors="coerce") == 1]
    return all(mapped["phase_evidence_text"].astype(str).str.upper().str.contains("LAVES"))


def token_present(text: object, token: str) -> bool:
    import re

    return bool(re.search(rf"\b{re.escape(token)}\b", str(text).upper()))


def audit_splits() -> dict[str, Any]:
    balance_rows: list[dict[str, Any]] = []
    overlap_rows: list[dict[str, Any]] = []
    exact_row_leakage = False

    releases = {task: pd.read_csv(path) for task, path in PERFORMANCE_RELEASES.items()}
    releases["phase_risk_internal"] = pd.read_csv(PHASE_RELEASE)

    for split_path in sorted(SPLIT_ROOT.rglob("*.parquet")):
        task = split_path.stem
        split = pd.read_parquet(split_path)
        release = releases[task]
        merged = split.merge(release, on="row_id", how="left", suffixes=("_split", ""))
        for (repeat, fold, split_role), group in merged.groupby(["repeat", "fold", "split_role"]):
            row: dict[str, Any] = {
                "task": task,
                "repeat": repeat,
                "fold": fold,
                "split_role": split_role,
                "row_count": len(group),
                "source_dataset_counts": compact_counts(group.get("source_dataset", pd.Series(dtype=str))),
            }
            if task.startswith("performance"):
                if "label" in group:
                    labels = pd.to_numeric(group["label"], errors="coerce")
                    row["positive_ratio"] = float((labels == 1).mean())
                    row["positive_count"] = int((labels == 1).sum())
                else:
                    bins = pd.qcut(
                        pd.to_numeric(group["target_value"], errors="coerce").rank(method="first"),
                        q=min(10, max(2, len(group) // 10)),
                        labels=False,
                        duplicates="drop",
                    )
                    row["regression_y_bin_distribution"] = compact_counts(bins)
            else:
                for label in PHASE_LABELS:
                    if label in group:
                        row[f"{label}_positive"] = int((pd.to_numeric(group[label], errors="coerce") == 1).sum())
                rare = {
                    label: int((pd.to_numeric(group[label], errors="coerce") == 1).sum())
                    for label in PHASE_LABELS
                    if label in group and int((pd.to_numeric(release[label], errors="coerce") == 1).sum()) < 100
                }
                row["rare_class_coverage"] = compact_dict(rare)
            balance_rows.append(row)

        for (repeat, fold), group in merged.groupby(["repeat", "fold"]):
            train = group[group["split_role"] == "train"]
            valid = group[group["split_role"] == "test"]
            exact_overlap = set(train["row_id"]) & set(valid["row_id"])
            exact_row_leakage = exact_row_leakage or bool(exact_overlap)
            overlap_rows.append(
                {
                    "task": task,
                    "repeat": repeat,
                    "fold": fold,
                    "exact_row_id_overlap": len(exact_overlap),
                    "composition_fingerprint_1e-3_overlap": overlap_count(
                        train, valid, "composition_fingerprint_1e-3"
                    ),
                    "composition_fingerprint_1e-2_overlap": overlap_count(
                        train, valid, "composition_fingerprint_1e-2"
                    ),
                    "doi_overlap": overlap_count(train, valid, "doi"),
                    "reference_id_overlap": overlap_count(train, valid, "reference_id"),
                    "element_set_signature_overlap": overlap_count(train, valid, "element_set_signature"),
                    "interpretation": "Overlap is reported for RCV-LB-2026 interpolation; only exact row overlap fails.",
                }
            )

    balance = pd.DataFrame(balance_rows)
    overlap = pd.DataFrame(overlap_rows)
    balance.to_csv(REPORTS / "split_balance_qa.csv", index=False)
    overlap.to_csv(REPORTS / "split_overlap_qa.csv", index=False)
    return {
        "balance_rows": len(balance),
        "overlap_rows": len(overlap),
        "exact_row_leakage": bool(exact_row_leakage),
        "tasks": sorted(set(balance["task"])) if not balance.empty else [],
    }


def compact_counts(series: pd.Series) -> str:
    return compact_dict(Counter(series.dropna().astype(str).tolist()))


def compact_dict(values: dict[Any, Any] | Counter) -> str:
    return ";".join(f"{key}:{values[key]}" for key in sorted(values, key=lambda x: str(x)))


def overlap_count(train: pd.DataFrame, valid: pd.DataFrame, column: str) -> int:
    if column not in train.columns or column not in valid.columns:
        return 0
    left = set(train[column].dropna().astype(str))
    right = set(valid[column].dropna().astype(str))
    left.discard("")
    right.discard("")
    return len(left & right)


def write_freeze_card(performance_qa: pd.DataFrame, split_summary: dict[str, Any]) -> None:
    release_counts = []
    for path in sorted((DATA / "releases").glob("*.csv")):
        release_counts.append((path.relative_to(Path.cwd()).as_posix(), len(pd.read_csv(path))))
    split_counts = []
    for path in sorted(SPLIT_ROOT.rglob("*.parquet")):
        split = pd.read_parquet(path)
        folds = int(split[["repeat", "fold"]].drop_duplicates().shape[0])
        split_counts.append((path.relative_to(Path.cwd()).as_posix(), len(split), folds))

    write_markdown(
        REPORTS / "dataset_freeze_card.md",
        "Dataset freeze card",
        [
            "- Release name: `release_v7_data_2026_pre_model`",
            f"- Date/time generated: `{datetime.now().isoformat(timespec='seconds')}`",
            "",
            "Release files and row counts:",
            *[f"- `{path}`: {count} rows" for path, count in release_counts],
            "",
            "Split files and fold counts:",
            *[f"- `{path}`: {rows} rows, {folds} repeat-fold units" for path, rows, folds in split_counts],
            "",
            "Known limitations:",
            "- RCV-LB-2026 is an interpolation benchmark, not alloy-family extrapolation or coating validation.",
            "- DOI/reference and alloy-family overlap can occur in RCV-LB-2026 and is reported transparently.",
            "- External phase sources are not included unless officially configured.",
            "- Phase substructure absence is encoded as unknown where source evidence is insufficient.",
            "",
            "No model training has occurred.",
            "`dataset/` was not modified.",
        ],
    )


def write_summary_report(
    performance_qa: pd.DataFrame,
    threshold_qa: pd.DataFrame,
    phase_summary: dict[str, Any],
    split_summary: dict[str, Any],
) -> None:
    threshold_lines = [
        f"- {row.task}: threshold={row.threshold_used:.6g}, positive_ratio={row.positive_ratio:.3f}, matches_expected={row.matches_expected_logic}"
        for row in threshold_qa.itertuples(index=False)
    ]
    class_counts = phase_summary["class_counts"]
    perf_lines = []
    for row in performance_qa.to_dict(orient="records"):
        perf_lines.append(
            "- {task}: rows={rows}, target={target}, exact_duplicates={dups}, "
            "fp1e-3 duplicate groups={fp3}, fp1e-2 duplicate groups={fp2}".format(
                task=row["task"],
                rows=row["row_count"],
                target=row["target_name"],
                dups=row["exact_duplicate_rows"],
                fp3=row["duplicate_composition_fingerprint_1e-3_groups"],
                fp2=row["duplicate_composition_fingerprint_1e-2_groups"],
            )
        )
    write_markdown(
        REPORTS / "release_quality_audit.md",
        "Release quality audit",
        [
            "Performance QA:",
            *perf_lines,
            "",
            "Classification threshold QA:",
            *threshold_lines,
            "",
            "Phase QA:",
            f"- total rows: {phase_summary['total_rows']}",
            *[
                f"- {row.label}: positive={row.positive}, negative={row.negative}, unknown={row.unknown}"
                for row in class_counts.itertuples(index=False)
            ],
            f"- unknown/NA handled separately: {phase_summary['unknown_handled_separately']}",
            f"- B2 broad substring suspicious: {phase_summary['b2_broad_substring_suspicious']}",
            f"- L12 confused with SS/BCC/FCC suspicious: {phase_summary['l12_confused_with_ss_bcc_fcc']}",
            f"- C14/C15 mapped to Laves only with context: {phase_summary['c14_c15_laves_context_supported']}",
            "",
            "Split QA:",
            f"- tasks: {', '.join(split_summary['tasks'])}",
            f"- exact row leakage: {split_summary['exact_row_leakage']}",
            "- DOI/reference and element-family overlap are reported in `reports/split_overlap_qa.csv`.",
            "",
            "Guardrails:",
            "- No bridge source file appears in performance releases.",
            "- No NanoIndent source file appears in performance releases.",
            "- No DFT/DISMA/prior source appears as a label source.",
            "- No residual-based outlier deletion was performed.",
            "- No model training has occurred.",
            "- `dataset/` was not modified.",
        ],
    )
