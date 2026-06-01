from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
import yaml

from hea_v7.candidate_gate_diagnostics import GATE_COLUMNS, add_failure_flags, per_candidate_severity
from hea_v7.contracts import REPORTS


TRIAGE_POLICY = {
    "policy_name": "candidate_triage_policy_v7_warning_labeled",
    "does_not_replace_strict_policy": True,
    "purpose": "secondary experimental-screening policy used only when strict gate-pass candidates are zero",
    "triage_levels": {
        "strict_pass": "all original gates pass",
        "triage_green": "no extreme OOD at d<=0.10, no extreme B2/Laves/Sigma risk, uncertainty and dilution below q97.5, at most one warning gate",
        "triage_yellow": "no structural failure, no invalid composition, no extreme OOD/phase/uncertainty at d=0, at most two warning gates",
        "triage_red": "severe warning but boundary-exploration only; cannot be C1 or C3",
        "reject": "invalid composition, d0 extreme risk, or multiple extreme failures",
    },
    "role_rules": {
        "C1": "green preferred; yellow allowed if no green exists; never red",
        "C2": "yellow or red allowed for high-hardness boundary if d0 is not structurally invalid",
        "C3": "green/yellow only, prioritizing low dilution score drop",
        "C0": "baseline comparison; not required to strict-pass",
    },
}


def run_candidate_triage() -> dict[str, pd.DataFrame]:
    write_policy()
    grid = pd.read_csv(REPORTS / "candidate_grid.csv")
    ranking = pd.read_csv(REPORTS / "candidate_ranking_full.csv")
    scores = pd.read_csv(REPORTS / "candidate_score_components.csv")
    ranking = add_failure_flags(ranking.merge(grid[["candidate_id", "role_hint", "Al_plus_Ti", "Al_over_Ti", "Ni_over_AlTi", "L12_readiness_hint"]], on="candidate_id", how="left"))
    triage = build_triage_ranking(ranking, scores)
    selected = select_triage_candidates(triage)
    audit = triage_gate_audit(triage)

    triage.to_csv(REPORTS / "candidate_triage_ranking_full.csv", index=False)
    audit.to_csv(REPORTS / "candidate_triage_gate_audit.csv", index=False)
    selected.to_csv(REPORTS / "final_triage_recommended_candidates.csv", index=False)
    write_reports(triage, selected)
    ensure_failures()
    return {"triage": triage, "selected": selected, "audit": audit}


def write_policy() -> None:
    (REPORTS / "candidate_triage_policy.yaml").write_text(yaml.safe_dump(TRIAGE_POLICY, sort_keys=False), encoding="utf-8")


def ensure_failures() -> None:
    path = REPORTS / "candidate_triage_failures.csv"
    if not path.exists():
        pd.DataFrame(columns=["stage", "error_type", "error_message"]).to_csv(path, index=False)


def build_triage_ranking(ranking: pd.DataFrame, scores: pd.DataFrame) -> pd.DataFrame:
    sev = per_candidate_severity(scores)
    d0 = d0_risk(scores)
    out = ranking.merge(sev, on="candidate_id", how="left").merge(d0, on="candidate_id", how="left")
    out["strict_gate_pass"] = out["gate_pass"].astype(bool)
    out["warning_gate_count"] = out["failed_gate_count"]
    out["max_gate_severity"] = out[["OOD_severity", "uncertainty_severity", "phase_risk_severity", "dilution_instability_severity"]].max(axis=1)
    out["triage_level"] = out.apply(assign_triage_level, axis=1)
    out["triage_score"] = (
        out["robust_score"]
        - 0.030 * out["failed_gate_count"]
        - 0.020 * out["OOD_severity"]
        - 0.015 * out["uncertainty_severity"]
        - 0.020 * out["phase_risk_severity"]
        - 0.015 * out["dilution_instability_severity"]
    )
    out["triage_role_eligibility"] = out["triage_level"].map(role_eligibility)
    out["triage_caveat_flags"] = out.apply(triage_caveats, axis=1)
    return out.sort_values(["triage_score", "robust_score"], ascending=False).reset_index(drop=True)


def d0_risk(scores: pd.DataFrame) -> pd.DataFrame:
    d0 = scores[scores["dilution_level"].eq(0.0)].copy()
    return d0[
        [
            "candidate_id",
            "aggregate_OOD_level",
            "aggregate_uncertainty_score",
            "phase_risk_penalty",
            "HV_pred",
            "hv_high_probability",
        ]
    ].rename(
        columns={
            "aggregate_OOD_level": "OOD_level_d0",
            "aggregate_uncertainty_score": "uncertainty_d0",
            "phase_risk_penalty": "phase_risk_d0",
            "HV_pred": "HV_pred_d0_from_scores",
            "hv_high_probability": "HV_high_probability_d0",
        }
    )


def assign_triage_level(row: pd.Series) -> str:
    if bool(row["strict_gate_pass"]):
        return "strict_pass"
    if row["OOD_level_d0"] == "extreme_ood" or row["uncertainty_d0"] >= row.get("uncertainty_worst", np.inf):
        return "reject"
    if row["phase_risk_d0"] >= 0.95:
        return "reject"
    if row["failed_gate_count"] <= 1 and row["OOD_severity"] <= 2 and row["phase_risk_severity"] <= 2 and row["uncertainty_severity"] <= 2 and row["dilution_instability_severity"] <= 2:
        return "triage_green"
    if row["failed_gate_count"] <= 2 and row["OOD_severity"] <= 3 and row["phase_risk_severity"] <= 2 and row["uncertainty_severity"] <= 3:
        return "triage_yellow"
    if row["OOD_level_d0"] != "extreme_ood" and row["phase_risk_d0"] < 0.95:
        return "triage_red"
    return "reject"


def role_eligibility(level: str) -> str:
    return {
        "strict_pass": "C1,C2,C3",
        "triage_green": "C1,C2,C3",
        "triage_yellow": "C1_if_no_green,C2,C3",
        "triage_red": "C2_only",
        "reject": "",
    }.get(level, "")


def triage_caveats(row: pd.Series) -> str:
    flags = []
    if row["triage_level"] != "strict_pass":
        flags.append("not_strict_pass")
    for name in GATE_COLUMNS:
        if bool(row.get(f"fail_{name}", False)):
            flags.append(name)
    flags.append("experimental_triage_only")
    return ";".join(flags)


def triage_gate_audit(triage: pd.DataFrame) -> pd.DataFrame:
    return triage[
        [
            "candidate_id",
            "strict_gate_pass",
            "triage_level",
            "failed_gate_count",
            "warning_gate_count",
            "max_gate_severity",
            "triage_caveat_flags",
            "OOD_level_d0",
            "OOD_level_worst",
            "phase_risk_d0",
            "uncertainty_d0",
        ]
    ]


def select_triage_candidates(triage: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    c0 = triage[triage["candidate_id"].eq("C0_FeCoNiCrAlTi_balanced")]
    if c0.empty:
        c0 = triage[triage["candidate_id"].eq("C0_FeCoNiCr_equiatomic")]
    if not c0.empty:
        rows.append(add_role(c0.iloc[0], "C0_baseline", "experimental comparison baseline; not a strict-pass recommendation"))

    non_base = triage[~triage["candidate_id"].str.startswith("C0_")]
    green = non_base[non_base["triage_level"].eq("triage_green")]
    yellow = non_base[non_base["triage_level"].eq("triage_yellow")]
    red = non_base[non_base["triage_level"].eq("triage_red")]

    c1_pool = green if not green.empty else yellow
    if not c1_pool.empty:
        rows.append(add_role(c1_pool.sort_values(["triage_score", "robust_score"], ascending=False).iloc[0], "C1_low_risk_balanced_triage", "warning-labeled low-risk experimental triage"))

    c2_pool = pd.concat([yellow, red], ignore_index=False)
    if not c2_pool.empty:
        rows.append(add_role(c2_pool.sort_values(["HV_pred_d0", "HV_high_probability_d0", "triage_score"], ascending=False).iloc[0], "C2_high_hardness_boundary_triage", "high-risk boundary exploration only"))

    c3_pool = pd.concat([green, yellow], ignore_index=False)
    if not c3_pool.empty:
        rows.append(add_role(c3_pool.sort_values(["score_drop_d0_to_worst", "triage_score"], ascending=[True, False]).iloc[0], "C3_dilution_robust_fallback_triage", "warning-labeled dilution-stability fallback"))

    return pd.DataFrame(rows).drop_duplicates(subset=["role_assignment", "candidate_id"])


def add_role(row: pd.Series, role: str, note: str) -> dict[str, Any]:
    out = row.to_dict()
    out["role_assignment"] = role
    out["selection_note"] = note
    return out


def write_reports(triage: pd.DataFrame, selected: pd.DataFrame) -> None:
    write_final_triage_report(triage, selected)
    write_experimental_stub(selected)
    write_comparison(triage, selected)


def write_final_triage_report(triage: pd.DataFrame, selected: pd.DataFrame) -> None:
    counts = triage["triage_level"].value_counts().to_dict()
    lines = [
        "# Final triage candidate report",
        "",
        "- Strict gate-pass candidates were zero.",
        "- The original strict gate result is preserved.",
        "- Triage candidates are not model-certified optimal compositions.",
        "- Triage candidates are computationally prioritized experimental screening options.",
        "- Track B robustness drops require OOD and uncertainty caveats.",
        "- YS-high is a context-dependent secondary gate.",
        "- EL-good has mixed interpretability and is only a safety gate.",
        "- Phase-risk is conservative and not a phase fraction prediction.",
        "- L12 readiness/probability is not L12 precipitation evidence.",
        "- Final validation requires laser-cladding experiments.",
        "",
        "## Triage counts",
        "",
    ]
    for level in ["strict_pass", "triage_green", "triage_yellow", "triage_red", "reject"]:
        lines.append(f"- {level}: {int(counts.get(level, 0))}.")
    lines.extend(["", "## Selected warning-labeled candidates", ""])
    if selected.empty:
        lines.append("- No triage candidates could be selected.")
    for row in selected.to_dict(orient="records"):
        comp = ", ".join(f"{el} {row[el]:.1f}" for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"])
        lines.append(f"- `{row['role_assignment']}` / `{row['candidate_id']}`: {comp} at.%; triage_level=`{row['triage_level']}`; caveats=`{row['triage_caveat_flags']}`.")
    (REPORTS / "final_triage_candidate_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_experimental_stub(selected: pd.DataFrame) -> None:
    lines = [
        "# Triage experimental plan stub",
        "",
        "- Triage candidates are not experimental validation.",
        "- Single-track laser cladding should be performed first; multi-track follow-up only after track quality passes.",
        "",
        "## Selected triage powder compositions",
        "",
    ]
    for row in selected.to_dict(orient="records"):
        comp = ", ".join(f"{el} {row[el]:.1f} at.%" for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"])
        lines.append(f"- `{row['role_assignment']}` / `{row['candidate_id']}`: {comp}.")
    lines.extend(
        [
            "",
            "## Expected dilution-effective composition range",
            "",
            "- Effective compositions should be evaluated over d = 0.00 to 0.20 with AlSi10Mg adding Al, Si, and Mg only.",
            "",
            "## Suggested validation order",
            "",
            "1. C0 baseline",
            "2. C1 low-risk balanced triage",
            "3. C3 dilution-robust fallback triage",
            "4. C2 high-hardness boundary triage",
            "",
            "## Minimum characterization",
            "",
            "- OM/SEM/EDS/XRD/HV mapping as minimum",
            "- Morphology and cracking inspection before multi-track work",
            "- Dilution measurement by EDS/EPMA",
            "- TEM/SAED/HRTEM/STEM-EDS/APT only if L12 mechanism is claimed",
        ]
    )
    (REPORTS / "triage_experimental_plan_stub.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_comparison(triage: pd.DataFrame, selected: pd.DataFrame) -> None:
    lines = [
        "# Triage versus strict gate comparison",
        "",
        "- Strict policy result: 0 candidates.",
        f"- Triage policy result: {len(selected)} warning-labeled entries, including the C0 comparison baseline when available.",
        "- Triage is introduced because strict deployment gates rejected the entire computational space.",
        "- Warnings should be interpreted as experimental risk labels, not as hidden pass/fail relaxation.",
        "- This is scientifically safer than silently relaxing strict gates because the strict result remains intact and every selected triage entry carries caveats.",
        "- Triage does not claim coating validation, alloy-family extrapolation proof, or L12 mechanism validation.",
    ]
    (REPORTS / "triage_vs_strict_gate_comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

