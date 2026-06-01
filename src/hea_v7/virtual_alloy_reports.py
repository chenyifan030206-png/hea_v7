from __future__ import annotations

import numpy as np
import pandas as pd

from hea_v7.candidate_ranking import worst_ood
from hea_v7.contracts import REPORTS
from hea_v7.virtual_alloy_constraints import POWDER_ELEMENTS


def select_virtual_shortlist() -> dict[str, pd.DataFrame]:
    pool = pd.read_csv(REPORTS / "virtual_alloy_pool.csv")
    comp = pd.read_csv(REPORTS / "virtual_alloy_score_components.csv")
    ranking = build_virtual_ranking(pool, comp)
    audit = ranking[
        [
            "virtual_candidate_id",
            "virtual_pool",
            "gate_pass_strict",
            "triage_level",
            "OOD_level_d0",
            "OOD_level_d003",
            "OOD_level_worst",
            "uncertainty_worst",
            "B2_Laves_Sigma_risk_worst",
            "abnormal_ratio_flags",
            "warning_labels",
        ]
    ]
    shortlist = choose_shortlist(ranking)
    ranking.to_csv(REPORTS / "virtual_alloy_ranking_full.csv", index=False)
    audit.to_csv(REPORTS / "virtual_alloy_gate_audit.csv", index=False)
    shortlist.to_csv(REPORTS / "virtual_alloy_shortlist.csv", index=False)
    shortlist.to_csv(REPORTS / "final_experimental_shortlist_v2.csv", index=False)
    write_comparison_report(shortlist, ranking)
    write_final_shortlist_report(shortlist, ranking)
    return {"ranking": ranking, "audit": audit, "shortlist": shortlist}


def build_virtual_ranking(pool: pd.DataFrame, comp: pd.DataFrame) -> pd.DataFrame:
    q95_unc = comp["aggregate_uncertainty_score"].quantile(0.95)
    q90_phase = comp["phase_risk_penalty"].quantile(0.90)
    q95_drop = comp.groupby("virtual_candidate_id")["dilution_instability_raw"].first().quantile(0.95)
    rows = []
    for vid, group in comp.groupby("virtual_candidate_id"):
        p = pool[pool["virtual_candidate_id"].eq(vid)].iloc[0]
        d0 = nearest_dilution(group, 0.0)
        d003 = nearest_dilution(group, 0.03)
        worst = group.sort_values("total_score").iloc[0]
        phase_risk = group[["B2_present_probability", "Laves_or_sigma_present_probability", "Sigma_present_probability"]].max(axis=1).max()
        fail_ood = (group["aggregate_OOD_level"] == "extreme_ood").any()
        fail_unc = group["aggregate_uncertainty_score"].max() >= q95_unc
        fail_phase = group["phase_risk_penalty"].max() >= q90_phase
        fail_dilution = group["dilution_instability_raw"].max() >= q95_drop
        strict = not (fail_ood or fail_unc or fail_phase or fail_dilution)
        flags = warning_labels(fail_ood, fail_unc, fail_phase, fail_dilution, str(p["abnormal_ratio_flags"]))
        row = {
            "virtual_candidate_id": vid,
            **{el: p[el] for el in POWDER_ELEMENTS},
            "virtual_pool": p["virtual_pool"],
            "eligible_roles": p["eligible_roles"],
            "Al_plus_Ti": p["Al_plus_Ti"],
            "Al_over_Ti": p["Al_over_Ti"],
            "Ni_over_AlTi": p["Ni_over_AlTi"],
            "FeCoNiCr_sum": p["FeCoNiCr_sum"],
            "VEC": p["VEC"],
            "atomic_size_mismatch_delta": p["atomic_size_mismatch_delta"],
            "ideal_configurational_entropy_R_units": p["ideal_configurational_entropy_R_units"],
            "robust_score": group["total_score"].min(),
            "score_at_d0": d0["total_score"],
            "worst_dilution_score": group["total_score"].min(),
            "score_drop_d0_to_worst": max(0.0, d0["total_score"] - group["total_score"].min()),
            "worst_dilution_level": worst["dilution_level"],
            "HV_pred_d0": d0["HV_pred"],
            "HV_high_probability_d0": d0["hv_high_probability"],
            "OOD_level_d0": d0["aggregate_OOD_level"],
            "OOD_level_d003": d003["aggregate_OOD_level"],
            "OOD_level_worst": worst_ood(group["aggregate_OOD_level"]),
            "uncertainty_worst": group["aggregate_uncertainty_score"].max(),
            "phase_risk_worst": group["phase_risk_penalty"].max(),
            "B2_Laves_Sigma_risk_worst": phase_risk,
            "L12_prob_min": group["L12_present_probability"].min(),
            "L12_prob_max": group["L12_present_probability"].max(),
            "L12_readiness_hint": p["L12_readiness_hint"],
            "abnormal_ratio_flags": p["abnormal_ratio_flags"],
            "gate_pass_strict": strict,
            "triage_level": assign_triage_level(strict, d0, fail_phase, fail_unc, fail_ood, str(p["abnormal_ratio_flags"])),
            "warning_labels": flags,
        }
        rows.append(row)
    return pd.DataFrame(rows).sort_values(["robust_score", "score_at_d0"], ascending=False).reset_index(drop=True)


def nearest_dilution(group: pd.DataFrame, level: float) -> pd.Series:
    return group.iloc[(group["dilution_level"] - level).abs().argsort().iloc[0]]


def warning_labels(fail_ood: bool, fail_unc: bool, fail_phase: bool, fail_dilution: bool, abnormal: str) -> str:
    labels = []
    if fail_ood:
        labels.append("strict_extreme_ood")
    if fail_unc:
        labels.append("strict_extreme_uncertainty")
    if fail_phase:
        labels.append("strict_B2_Laves_Sigma_risk")
    if fail_dilution:
        labels.append("strict_dilution_instability")
    if abnormal and abnormal != "nan":
        labels.extend([flag for flag in abnormal.split(";") if flag])
    labels.append("computational_triage_only")
    return ";".join(dict.fromkeys(labels))


def assign_triage_level(strict: bool, d0: pd.Series, fail_phase: bool, fail_unc: bool, fail_ood: bool, abnormal: str) -> str:
    if strict:
        return "strict_pass"
    if d0["aggregate_OOD_level"] == "extreme_ood" or d0["phase_risk_penalty"] >= 0.95:
        return "reject"
    if "pool_B_high_risk_boundary" in abnormal:
        return "triage_red"
    if fail_phase or fail_unc or fail_ood:
        return "triage_yellow"
    return "triage_green"


def choose_shortlist(ranking: pd.DataFrame) -> pd.DataFrame:
    rows = []
    c0 = ranking[ranking["virtual_candidate_id"].eq("C0_FeCoNiCrAlTi_balanced")]
    if not c0.empty:
        rows.append(add_role(c0.iloc[0], "C0_baseline", "baseline comparison", "1"))
    c1_pool = ranking[
        ranking["eligible_roles"].fillna("").str.contains("C1")
        & ranking["triage_level"].isin(["strict_pass", "triage_green", "triage_yellow"])
        & ~ranking["abnormal_ratio_flags"].fillna("").str.contains("high_Ti_boundary|high_Cr_boundary|low_Al_over_Ti_boundary", regex=True)
    ]
    if not c1_pool.empty:
        rows.append(add_role(c1_pool.sort_values(["robust_score", "phase_risk_worst"], ascending=[False, True]).iloc[0], "C1_mechanism_centered_balanced", "mechanism-centered low-risk pool with abnormal-ratio controls", "2"))
    c2_pool = ranking[
        ranking["eligible_roles"].fillna("").str.contains("C2")
        & ranking["triage_level"].isin(["triage_yellow", "triage_red", "strict_pass"])
    ]
    if not c2_pool.empty:
        rows.append(add_role(c2_pool.sort_values(["HV_pred_d0", "HV_high_probability_d0"], ascending=False).iloc[0], "C2_high_hardness_boundary", "high-risk boundary exploration; not low-risk", "4"))
    used = {row["virtual_candidate_id"] for row in rows}
    c3_pool = c1_pool[~c1_pool["virtual_candidate_id"].isin(used)].copy()
    if not c3_pool.empty:
        rows.append(add_role(c3_pool.sort_values(["score_drop_d0_to_worst", "robust_score"], ascending=[True, False]).iloc[0], "C3_dilution_robust_fallback", "mechanism-centered dilution-stability fallback", "3"))
    used = {row["virtual_candidate_id"] for row in rows}
    r1_pool = c1_pool[~c1_pool["virtual_candidate_id"].isin(used)]
    if not r1_pool.empty:
        rows.append(add_role(r1_pool.sort_values(["robust_score", "score_drop_d0_to_worst"], ascending=[False, True]).iloc[0], "R1_optional_reserve", "distinct mechanism-centered reserve", "reserve"))
    return pd.DataFrame(rows)


def add_role(row: pd.Series, role: str, reason: str, priority: str) -> dict:
    out = row.to_dict()
    out["role"] = role
    out["experimental_priority"] = priority
    out["reason_selected"] = reason
    return out


def write_comparison_report(shortlist: pd.DataFrame, ranking: pd.DataFrame) -> None:
    previous = pd.read_csv(REPORTS / "final_triage_recommended_candidates.csv")
    lines = [
        "# Virtual alloy versus previous triage",
        "",
        "- Previous S7.1 candidates are retained as warning-labeled references, not automatically discarded.",
        "- New S7.3 candidates are literature-constrained virtual-screen candidates.",
        "- If no new candidate improves risk, S7.1 candidates remain high-risk references only.",
        "",
        "## Previous S7.1 selected candidates",
        "",
    ]
    for row in previous.to_dict(orient="records"):
        lines.append(f"- `{row['role_assignment']}` / `{row['candidate_id']}`: Ti={row['Ti']}, Cr={row['Cr']}, Al/Ti={row['Al_over_Ti']}, caveats=`{row['triage_caveat_flags']}`.")
    lines.extend(["", "## New S7.3 shortlist", ""])
    for row in shortlist.to_dict(orient="records"):
        lines.append(f"- `{row['role']}` / `{row['virtual_candidate_id']}`: Ti={row['Ti']}, Cr={row['Cr']}, Al/Ti={row['Al_over_Ti'] if 'Al_over_Ti' in row else np.nan}, warnings=`{row['warning_labels']}`.")
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "- New C1/C3 selection is restricted to Pool A when possible, reducing abnormal high-Ti/high-Cr/low-Al-over-Ti ratios relative to the S7.1 C1/C3 boundary picks.",
            "- C2 remains a high-hardness boundary candidate and must carry high-risk warnings.",
            "- OOD under AlSi10Mg dilution remains a caveat if reported in the warning labels.",
            "- L12 readiness is preserved as a tie-breaker signal only, not mechanism proof.",
        ]
    )
    (REPORTS / "virtual_alloy_vs_previous_triage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_final_shortlist_report(shortlist: pd.DataFrame, ranking: pd.DataFrame) -> None:
    strict_count = int(ranking["gate_pass_strict"].sum())
    lines = [
        "# Final experimental shortlist v2",
        "",
        f"- Strict gate-pass remains {strict_count} unless new candidates truly pass strict gates.",
        "- S7.3 added literature-constrained virtual alloy screening to avoid abnormal ratios.",
        "- C1/C3 are selected only from mechanism-centered low-risk pool when possible.",
        "- C2 remains a high-hardness boundary candidate.",
        "- L12 readiness is not L12 proof.",
        "- All candidates require laser-cladding validation.",
        "- OOD under AlSi10Mg dilution remains a caveat if still present.",
        "- Candidate selection is computational triage only.",
        "",
        "## Shortlist",
        "",
    ]
    for row in shortlist.to_dict(orient="records"):
        comp = ", ".join(f"{el} {row[el]:.1f}" for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"])
        lines.append(f"- `{row['role']}` / `{row['virtual_candidate_id']}`: {comp}; pool={row['virtual_pool']}; warnings=`{row['warning_labels']}`; reason={row['reason_selected']}.")
    (REPORTS / "final_experimental_shortlist_v2.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
