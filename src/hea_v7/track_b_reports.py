from __future__ import annotations

import pandas as pd

from hea_v7.contracts import REPORTS


def write_track_b_reports(results: dict[str, pd.DataFrame]) -> None:
    write_summary(results)


def write_summary(results: dict[str, pd.DataFrame]) -> None:
    task_summary = results["task_summary"]
    comparison = results["comparison"]
    warning = results["warning"]
    failures = results["failures"]
    lines = [
        "# Track B robustness stress-test summary",
        "",
        "- Track B uses frozen S4.2 model configurations.",
        "- No tuning was performed.",
        "- Track B is robustness stress testing, not model selection.",
        "- Track B1 is DOI/reference-held-out.",
        "- Track B2 is alloy-family-held-out.",
        "- Track B3 is phase source-held-out.",
        "- Track A remains the main interpolation benchmark.",
        "- Substantial Track B drops indicate limited extrapolation and support uncertainty/OOD gates later.",
        "- `dataset/` was not modified.",
        "- No SHAP, permutation importance, RFECV, SFS, GA, or feature selection was performed.",
        "",
        "## Track B task summary",
        "",
    ]
    if task_summary.empty:
        lines.append("- No completed Track B metrics.")
    else:
        for row in task_summary.to_dict(orient="records"):
            lines.append(
                "- `{track}` / `{task}`: `{metric}`={value:.6g}, secondary `{secondary}`={secondary_value:.6g}, warnings=`{warnings}`.".format(
                    track=row["track"],
                    task=row["task"],
                    metric=row["primary_metric_name"],
                    value=row["primary_metric_mean"],
                    secondary=row["secondary_metric_name"],
                    secondary_value=row["secondary_metric_mean"],
                    warnings=row.get("warning_flags", ""),
                )
            )
    lines.extend(["", "## Track B versus Track A", ""])
    if comparison.empty:
        lines.append("- No comparison rows.")
    else:
        for row in comparison.to_dict(orient="records"):
            lines.append(
                "- `{track}` / `{task}`: Track A={a:.6g}, Track B={b:.6g}, drop={drop:.6g}, level=`{level}`.".format(
                    track=row["track"],
                    task=row["task"],
                    a=row["track_a_primary_metric_mean"],
                    b=row["track_b_primary_metric_mean"],
                    drop=row["absolute_drop"],
                    level=row["robustness_level"],
                )
            )
    lines.extend(["", "## Warning audit", ""])
    if warning.empty:
        lines.append("- No warning rows.")
    else:
        statuses = warning["audit_status"].value_counts().to_dict()
        lines.append(f"- Audit status counts: `{statuses}`.")
        group_fails = int((warning["group_overlap"].astype(str).str.lower() == "yes").sum())
        lines.append(f"- Corresponding group overlap failures: {group_fails}.")
    lines.extend(["", "## Failures", ""])
    if failures.empty:
        lines.append("- None.")
    else:
        for row in failures.to_dict(orient="records"):
            lines.append(
                "- `{track}` / `{task}` / `{fold}`: {etype}: {msg}".format(
                    track=row.get("track", ""),
                    task=row.get("task", ""),
                    fold=row.get("fold_or_source", ""),
                    etype=row.get("error_type", ""),
                    msg=row.get("error_message", ""),
                )
            )
    (REPORTS / "track_b_robustness_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
