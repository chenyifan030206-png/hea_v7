from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from hea_v7.contracts import REPORTS


GATE_COLUMNS = {
    "extreme_ood": "extreme_ood_fail",
    "extreme_uncertainty": "extreme_uncertainty_fail",
    "extreme_B2_Laves_Sigma_risk": "extreme_B2_Laves_Sigma_risk_fail",
    "dilution_instability_extreme": "dilution_instability_extreme_fail",
}


def run_gate_failure_diagnosis() -> dict[str, Any]:
    ensure_triage_dirs()
    grid = pd.read_csv(REPORTS / "candidate_grid.csv")
    ranking = pd.read_csv(REPORTS / "candidate_ranking_full.csv")
    gate = pd.read_csv(REPORTS / "candidate_gate_audit.csv")
    scores = pd.read_csv(REPORTS / "candidate_score_components.csv")

    enriched = add_failure_flags(ranking.merge(grid[["candidate_id", "role_hint", "Al_plus_Ti", "Al_over_Ti", "Ni_over_AlTi"]], on="candidate_id", how="left"))
    breakdown = failure_breakdown(enriched)
    intersections = gate_intersection_matrix(enriched)
    near_miss = build_near_miss_pool(enriched, scores)

    breakdown.to_csv(REPORTS / "candidate_gate_failure_breakdown.csv", index=False)
    intersections.to_csv(REPORTS / "candidate_gate_intersection_matrix.csv", index=False)
    near_miss.to_csv(REPORTS / "candidate_near_miss_pool.csv", index=False)
    write_summary(enriched, breakdown, intersections, scores, grid, gate)
    failures = pd.DataFrame(columns=["stage", "error_type", "error_message"])
    failures.to_csv(REPORTS / "candidate_triage_failures.csv", index=False)
    return {
        "enriched": enriched,
        "breakdown": breakdown,
        "intersections": intersections,
        "near_miss": near_miss,
    }


def ensure_triage_dirs() -> None:
    for path in [
        Path("outputs") / "candidates" / "triage",
        Path("outputs") / "candidates" / "triage" / "reports",
        Path("outputs") / "candidates" / "triage" / "figures",
    ]:
        path.mkdir(parents=True, exist_ok=True)


def add_failure_flags(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    caveats = out["caveat_flags"].fillna("").astype(str)
    for gate_name, token in GATE_COLUMNS.items():
        out[f"fail_{gate_name}"] = caveats.str.contains(token, regex=False)
    flag_cols = [f"fail_{name}" for name in GATE_COLUMNS]
    out["failed_gate_count"] = out[flag_cols].sum(axis=1).astype(int)
    out["only_one_gate_failed"] = out["failed_gate_count"].eq(1)
    out["multiple_gates_failed"] = out["failed_gate_count"].gt(1)
    return out


def failure_breakdown(df: pd.DataFrame) -> pd.DataFrame:
    total = len(df)
    rows = []
    for gate_name in GATE_COLUMNS:
        count = int(df[f"fail_{gate_name}"].sum())
        rows.append(
            {
                "category": "gate",
                "failure": gate_name,
                "count": count,
                "percentage": count / total if total else np.nan,
            }
        )
    one = int(df["only_one_gate_failed"].sum())
    multi = int(df["multiple_gates_failed"].sum())
    rows.extend(
        [
            {"category": "summary", "failure": "only_one_gate", "count": one, "percentage": one / total if total else np.nan},
            {"category": "summary", "failure": "multiple_gates", "count": multi, "percentage": multi / total if total else np.nan},
        ]
    )
    for column, bins in {
        "Al_plus_Ti": [0, 4, 7, 10, 14, 100],
        "Al_over_Ti": [0, 0.5, 1, 2, 4, 100],
        "Ni_over_AlTi": [0, 2, 3.5, 5, 7, 100],
    }.items():
        labels = [f"{bins[i]}-{bins[i + 1]}" for i in range(len(bins) - 1)]
        bucket = pd.cut(df[column], bins=bins, labels=labels, include_lowest=True)
        for label, group in df.groupby(bucket, observed=False):
            rows.append(
                {
                    "category": f"{column}_bin",
                    "failure": str(label),
                    "count": int(len(group)),
                    "percentage": len(group) / total if total else np.nan,
                }
            )
    return pd.DataFrame(rows)


def gate_intersection_matrix(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for a in GATE_COLUMNS:
        row = {"gate": a}
        for b in GATE_COLUMNS:
            row[b] = int((df[f"fail_{a}"] & df[f"fail_{b}"]).sum())
        rows.append(row)
    return pd.DataFrame(rows)


def build_near_miss_pool(ranking_flags: pd.DataFrame, scores: pd.DataFrame, top_n: int = 500) -> pd.DataFrame:
    severity = per_candidate_severity(scores)
    out = ranking_flags.merge(severity, on="candidate_id", how="left")
    out["structurally_valid"] = True
    out["maximum_gate_severity"] = out[["OOD_severity", "uncertainty_severity", "phase_risk_severity", "dilution_instability_severity"]].max(axis=1)
    out["near_miss_sort_score"] = (
        out["failed_gate_count"] * 1000
        + out["maximum_gate_severity"] * 100
        - out["robust_score"].rank(pct=True)
        + out["dilution_instability_severity"]
        + out["phase_risk_severity"]
        + out["OOD_severity"]
        + out["uncertainty_severity"]
    )
    cols = [
        "candidate_id",
        "Fe",
        "Co",
        "Ni",
        "Cr",
        "Al",
        "Ti",
        "robust_score",
        "score_at_d0",
        "score_drop_d0_to_worst",
        "failed_gate_count",
        "maximum_gate_severity",
        "OOD_severity",
        "uncertainty_severity",
        "phase_risk_severity",
        "dilution_instability_severity",
        "Al_plus_Ti",
        "Al_over_Ti",
        "Ni_over_AlTi",
        "B2_risk_worst",
        "Laves_or_sigma_risk_worst",
        "caveat_flags",
        "structurally_valid",
    ]
    return out.sort_values(
        ["failed_gate_count", "maximum_gate_severity", "robust_score", "score_drop_d0_to_worst"],
        ascending=[True, True, False, True],
    )[cols].head(top_n)


def per_candidate_severity(scores: pd.DataFrame) -> pd.DataFrame:
    order = {"in_domain": 0, "near_domain": 1, "out_of_domain": 2, "extreme_ood": 3}
    q_unc = scores["aggregate_uncertainty_score"].rank(pct=True)
    q_phase = scores["phase_risk_penalty"].rank(pct=True)
    q_dil = scores["dilution_instability_raw"].rank(pct=True)
    tmp = scores[["candidate_id", "dilution_level", "aggregate_OOD_level", "aggregate_uncertainty_score", "phase_risk_penalty", "dilution_instability_raw", "total_score"]].copy()
    tmp["OOD_severity"] = tmp["aggregate_OOD_level"].map(order).fillna(3)
    tmp["uncertainty_severity"] = pd.cut(q_unc, bins=[0, 0.9, 0.95, 0.975, 1.0], labels=[0, 1, 2, 3], include_lowest=True).astype(int)
    tmp["phase_risk_severity"] = pd.cut(q_phase, bins=[0, 0.9, 0.95, 0.975, 1.0], labels=[0, 1, 2, 3], include_lowest=True).astype(int)
    tmp["dilution_instability_severity"] = pd.cut(q_dil, bins=[0, 0.9, 0.95, 0.975, 1.0], labels=[0, 1, 2, 3], include_lowest=True).astype(int)
    return (
        tmp.groupby("candidate_id", as_index=False)
        .agg(
            OOD_severity=("OOD_severity", "max"),
            uncertainty_severity=("uncertainty_severity", "max"),
            phase_risk_severity=("phase_risk_severity", "max"),
            dilution_instability_severity=("dilution_instability_severity", "max"),
        )
    )


def dominant_dilution_failure(scores: pd.DataFrame) -> tuple[float, int]:
    order = {"in_domain": 0, "near_domain": 1, "out_of_domain": 2, "extreme_ood": 3}
    tmp = scores[["candidate_id", "dilution_level", "aggregate_OOD_level", "aggregate_uncertainty_score", "phase_risk_penalty"]].copy()
    tmp["extreme_marker"] = tmp["aggregate_OOD_level"].map(order).fillna(0).ge(3)
    counts = tmp.groupby("dilution_level")["extreme_marker"].sum().sort_values(ascending=False)
    if counts.empty:
        return (float("nan"), 0)
    return float(counts.index[0]), int(counts.iloc[0])


def baseline_failure_lines(df: pd.DataFrame) -> list[str]:
    rows = []
    for cid in ["C0_FeCoNiCr_equiatomic", "C0_FeCoNiCrAlTi_low_AlTi", "C0_FeCoNiCrAlTi_balanced"]:
        match = df[df["candidate_id"].eq(cid)]
        if match.empty:
            rows.append(f"- `{cid}`: not found.")
            continue
        row = match.iloc[0]
        rows.append(f"- `{cid}`: `{row['caveat_flags']}`.")
    return rows


def write_summary(enriched: pd.DataFrame, breakdown: pd.DataFrame, intersections: pd.DataFrame, scores: pd.DataFrame, grid: pd.DataFrame, gate: pd.DataFrame) -> None:
    dominant_level, dominant_count = dominant_dilution_failure(scores)
    total = len(enriched)
    top_gates = breakdown[breakdown["category"].eq("gate")].sort_values("count", ascending=False)
    lines = [
        "# Candidate gate failure summary",
        "",
        f"- Strict gate-pass candidates = {int(enriched['gate_pass'].astype(bool).sum())}.",
        f"- Strict gate-fail candidates = {int((~enriched['gate_pass'].astype(bool)).sum())}.",
        "- Strict-gate failure is preserved and not overwritten.",
        "- Gate-failure diagnosis is used only to define risk-tiered experimental triage.",
        "",
        "## Top failing gates",
        "",
    ]
    for row in top_gates.to_dict(orient="records"):
        lines.append(f"- {row['failure']}: {row['count']} / {total} ({row['percentage']:.1%}).")
    one = int(enriched["only_one_gate_failed"].sum())
    multi = int(enriched["multiple_gates_failed"].sum())
    lines.extend(
        [
            "",
            f"- Candidates failing only one gate: {one}.",
            f"- Candidates failing multiple gates: {multi}.",
            f"- Dominant dilution failure level by extreme OOD marker: d={dominant_level:.2f} ({dominant_count} rows).",
            "",
            "## Baseline failure reasons",
            "",
            *baseline_failure_lines(enriched),
            "",
            "## Notes",
            "",
            "- Triage does not certify coating performance.",
            "- L12 readiness remains a model-side signal, not L12 precipitation evidence.",
            "- Raw dataset files were not read for modeling.",
        ]
    )
    (REPORTS / "candidate_gate_failure_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

