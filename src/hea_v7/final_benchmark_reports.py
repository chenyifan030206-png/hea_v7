from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import DATA, REPORTS


DATA_RELEASE = "release_v7_data_2026_pre_model"
FEATURE_RELEASE = "feature_release_v7_active_2026_pre_model"
PROTOCOL = "benchmark_protocol_v7_rcv_lb_2026"


def write_final_benchmark_reports(results: dict[str, pd.DataFrame]) -> None:
    write_summary(results)
    write_model_cards(results)
    write_interpolation_caveat()


def write_summary(results: dict[str, pd.DataFrame]) -> None:
    task_summary = results["task_summary"]
    failures = results["failures"]
    warning = results["warning"]
    lines = [
        "# S4.2 locked final benchmark summary",
        "",
        f"- Protocol: `{PROTOCOL}`.",
        f"- Linked data release: `{DATA_RELEASE}`.",
        f"- Linked feature release: `{FEATURE_RELEASE}`.",
        "- This is the S4.2 locked final RCV-LB-2026 benchmark.",
        "- Hyperparameters were frozen before this stage using development-only tuning.",
        "- No hyperparameter tuning was performed in S4.2.",
        "- No feature selection was performed in S4.2.",
        "- No SHAP, LASSO, GA, RFECV, SFS, or permutation importance was performed.",
        "- No resampling was used.",
        "- `dataset/` was not modified.",
        "- Track A is a literature interpolation benchmark.",
        "- Results must not be interpreted as coating validation, alloy-family extrapolation, "
        "or experimental L12 strengthening proof.",
        "- Phase OOF predictions use long format with one row per `release_row_id` and phase label.",
        "- HV-high suspicious high metric warnings are reported as warnings unless structural "
        "leakage is found.",
        "",
        "## Task metrics",
        "",
    ]
    for row in task_summary.to_dict(orient="records"):
        lines.append(
            "- `{task}`: `{model}` on `{panel}`, {primary}={pmean:.6g} +/- {pstd:.6g}, "
            "{secondary}={smean:.6g}, warnings=`{warnings}`.".format(
                task=row["task"],
                model=row["model"],
                panel=row["panel"],
                primary=row["primary_metric_name"],
                pmean=row["primary_metric_mean"],
                pstd=row["primary_metric_std"],
                secondary=row["secondary_metric_name"],
                smean=row["secondary_metric_mean"],
                warnings=row.get("warning_flags", ""),
            )
        )
    lines.extend(["", "## Warning audit", ""])
    for row in warning.to_dict(orient="records"):
        lines.append(
            "- `{task}`: status=`{status}`, suspicious_high=`{suspicious}`, "
            "overlap_warning=`{overlap}`.".format(
                task=row["task"],
                status=row["audit_status"],
                suspicious=row["suspicious_high_metric_flag"],
                overlap=row["fingerprint_overlap_warning"],
            )
        )
    lines.extend(["", "## Failures", ""])
    if failures.empty:
        lines.append("- None.")
    else:
        for row in failures.to_dict(orient="records"):
            lines.append(
                "- `{task}` `{model}` trial/fold `{trial}`: {etype}: {msg}".format(
                    task=row.get("task", ""),
                    model=row.get("model", ""),
                    trial=row.get("trial", ""),
                    etype=row.get("error_type", ""),
                    msg=row.get("error_message", ""),
                )
            )
    write_text(REPORTS / "final_benchmark_summary.md", "\n".join(lines) + "\n")


def write_model_cards(results: dict[str, pd.DataFrame]) -> None:
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry_v3.csv")
    task_summary = results["task_summary"]
    warning = results["warning"]
    roles = {
        "performance_hv_regression": "main regression task",
        "performance_hv_high_cls": "main screening classifier",
        "performance_ys_high_cls": "strength gate",
        "performance_uts_high_cls": "auxiliary strength gate",
        "performance_elong_good_cls": "ductility safety gate",
        "phase_risk_internal": "multilabel phase-risk gate",
    }
    lines = ["# Final benchmark model cards", ""]
    for row in registry.to_dict(orient="records"):
        task = row["task"]
        summary = first_record(task_summary[task_summary["task"] == task])
        warn = first_record(warning[warning["task"] == task])
        release_file = DATA / "releases" / f"{task}.csv"
        release_rows = len(pd.read_csv(release_file))
        split_protocol = "10 folds x 50 repeats" if task != "phase_risk_internal" else "5 folds x 20 repeats"
        lines.extend(
            [
                f"## {task}",
                "",
                f"- Task role: {roles.get(task, '')}.",
                f"- Release file: `{release_file.as_posix()}`.",
                f"- Feature panel: `{row['selected_panel']}`.",
                f"- Selected model: `{row['selected_model']}`.",
                f"- Frozen parameter file: `{row['selected_best_params_path']}`.",
                f"- Number of rows: {release_rows}.",
                f"- Split protocol: {split_protocol}.",
                f"- Primary metric: `{summary.get('primary_metric_name', '')}`.",
                f"- Caveats: Track A interpolation benchmark only.",
                f"- Warning flags: `{summary.get('warning_flags', '')}`; audit=`{warn.get('audit_status', '')}`.",
                "",
            ]
        )
    write_text(REPORTS / "final_benchmark_model_cards.md", "\n".join(lines))


def write_interpolation_caveat() -> None:
    lines = [
        "# Final benchmark interpolation caveat",
        "",
        "- RCV-LB-2026 evaluates interpolation within literature-reported composition-property space.",
        "- DOI, family, and fingerprint overlap warnings are reported transparently.",
        "- Track B stress tests are required later for DOI-held-out, family-held-out, and source-held-out robustness.",
        "- Coating performance requires target experimental validation.",
        "- L12 strengthening mechanism requires TEM, SAED, HRTEM, STEM-EDS, APT-type evidence, or equivalent direct characterization.",
        "- These results must not be described as coating validation or alloy-family extrapolation proof.",
    ]
    write_text(REPORTS / "final_benchmark_interpolation_caveat.md", "\n".join(lines) + "\n")


def first_record(df: pd.DataFrame) -> dict[str, Any]:
    if df.empty:
        return {}
    return df.iloc[0].to_dict()


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
