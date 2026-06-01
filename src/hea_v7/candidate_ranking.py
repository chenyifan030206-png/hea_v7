from __future__ import annotations

import pandas as pd

from hea_v7.contracts import REPORTS


def select_candidates() -> dict[str, pd.DataFrame]:
    comp = pd.read_csv(REPORTS / "candidate_score_components.csv")
    grid = pd.read_csv(REPORTS / "candidate_grid.csv")
    ranking = aggregate_candidates(comp, grid)
    gates = gate_audit(ranking)
    selected = role_selection(ranking)
    sensitivity = sensitivity_summary(comp)
    ranking.to_csv(REPORTS / "candidate_ranking_full.csv", index=False)
    gates.to_csv(REPORTS / "candidate_gate_audit.csv", index=False)
    selected.to_csv(REPORTS / "candidate_role_selection.csv", index=False)
    selected.to_csv(REPORTS / "final_recommended_candidates.csv", index=False)
    sensitivity.to_csv(REPORTS / "candidate_sensitivity_summary.csv", index=False)
    return {"ranking": ranking, "gates": gates, "selected": selected, "sensitivity": sensitivity}


def aggregate_candidates(comp: pd.DataFrame, grid: pd.DataFrame) -> pd.DataFrame:
    q95_unc = comp["aggregate_uncertainty_score"].quantile(0.95)
    q90_phase = comp["phase_risk_penalty"].quantile(0.90)
    q95_drop = comp.groupby("candidate_id")["dilution_instability_raw"].first().quantile(0.95)
    rows = []
    for cid, group in comp.groupby("candidate_id"):
        d0 = group[group["dilution_level"].eq(0.0)].iloc[0]
        worst = group.sort_values("total_score").iloc[0]
        powder = grid[grid["candidate_id"].eq(cid)].iloc[0]
        l12_cols = [c for c in group.columns if c == "L12_present_probability"]
        fail_extreme_ood = (group["aggregate_OOD_level"] == "extreme_ood").any()
        fail_unc = group["aggregate_uncertainty_score"].max() >= q95_unc
        fail_phase = group["phase_risk_penalty"].max() >= q90_phase
        fail_dilution = group["dilution_instability_raw"].max() >= q95_drop
        gate_pass = not (fail_extreme_ood or fail_unc or fail_phase or fail_dilution)
        rows.append(
            {
                "candidate_id": cid,
                **{el: powder[el] for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]},
                "robust_score": group["total_score"].min(),
                "score_at_d0": d0["total_score"],
                "score_drop_d0_to_worst": max(0.0, d0["total_score"] - group["total_score"].min()),
                "worst_dilution_level": worst["dilution_level"],
                "HV_pred_d0": d0["HV_pred"],
                "HV_pred_worst": worst["HV_pred"],
                "HV_high_prob_worst": group["hv_high_probability"].min(),
                "YS_high_prob_worst": group["ys_high_probability"].min(),
                "UTS_high_prob_worst": group["uts_high_probability"].min(),
                "EL_good_prob_worst": group["elong_good_probability"].min(),
                "B2_risk_worst": group.get("B2_present_probability", pd.Series([0])).max(),
                "L12_prob_min": group[l12_cols[0]].min() if l12_cols else float("nan"),
                "L12_prob_max": group[l12_cols[0]].max() if l12_cols else float("nan"),
                "Laves_or_sigma_risk_worst": group.get("Laves_or_sigma_present_probability", pd.Series([0])).max(),
                "OOD_level_worst": worst_ood(group["aggregate_OOD_level"]),
                "uncertainty_worst": group["aggregate_uncertainty_score"].max(),
                "gate_pass": gate_pass,
                "role_assignment": "",
                "caveat_flags": caveats(fail_extreme_ood, fail_unc, fail_phase, fail_dilution),
                "notes": "computational screening only; not experimental validation",
            }
        )
    return pd.DataFrame(rows).sort_values("robust_score", ascending=False).reset_index(drop=True)


def worst_ood(values) -> str:
    order = {"in_domain": 0, "near_domain": 1, "out_of_domain": 2, "extreme_ood": 3}
    return max(values.astype(str), key=lambda v: order.get(v, -1))


def caveats(ood, unc, phase, dilution) -> str:
    flags = []
    if ood:
        flags.append("extreme_ood_fail")
    if unc:
        flags.append("extreme_uncertainty_fail")
    if phase:
        flags.append("extreme_B2_Laves_Sigma_risk_fail")
    if dilution:
        flags.append("dilution_instability_extreme_fail")
    return ";".join(flags)


def gate_audit(ranking: pd.DataFrame) -> pd.DataFrame:
    return ranking[["candidate_id", "gate_pass", "caveat_flags", "OOD_level_worst", "uncertainty_worst", "B2_risk_worst", "Laves_or_sigma_risk_worst", "score_drop_d0_to_worst"]]


def role_selection(ranking: pd.DataFrame) -> pd.DataFrame:
    rows = []
    c0 = ranking[ranking["candidate_id"].eq("C0_FeCoNiCrAlTi_balanced")]
    if c0.empty:
        c0 = ranking[ranking["candidate_id"].eq("C0_FeCoNiCr_equiatomic")]
    if not c0.empty:
        rows.append(add_role(c0.iloc[0], "C0_baseline", "experimental comparison baseline"))
    passed = ranking[ranking["gate_pass"].astype(bool)].copy()
    non_base = passed[~passed["candidate_id"].str.startswith("C0_")]
    if not non_base.empty:
        rows.append(add_role(non_base.sort_values("robust_score", ascending=False).iloc[0], "C1_low_risk_balanced", "highest robust gate-pass candidate"))
        high = non_base.sort_values(["HV_pred_d0", "HV_high_prob_worst"], ascending=False)
        rows.append(add_role(high.iloc[0], "C2_high_hardness_boundary", "higher-risk boundary exploration candidate"))
        stable = non_base.sort_values(["score_drop_d0_to_worst", "robust_score"], ascending=[True, False])
        rows.append(add_role(stable.iloc[0], "C3_dilution_robust_fallback", "dilution-stable fallback candidate"))
    return pd.DataFrame(rows).drop_duplicates(subset=["role_assignment", "candidate_id"])


def add_role(row: pd.Series, role: str, note: str) -> dict:
    out = row.to_dict()
    out["role_assignment"] = role
    out["selection_note"] = note
    return out


def sensitivity_summary(comp: pd.DataFrame) -> pd.DataFrame:
    base = rank_variant(comp, "total_score")
    prop = rank_variant(comp, "property_score")
    high_ood = rank_custom(comp, ood=2.0)
    high_phase = rank_custom(comp, phase=2.0)
    high_dil = rank_custom(comp, dilution=2.0)
    ids = sorted(set(comp["candidate_id"]))
    rows = []
    for cid in ids:
        ranks = [base[cid], prop[cid], high_ood[cid], high_phase[cid], high_dil[cid]]
        rows.append(
            {
                "candidate_id": cid,
                "baseline_rank": base[cid],
                "property_only_rank": prop[cid],
                "high_ood_penalty_rank": high_ood[cid],
                "high_phase_penalty_rank": high_phase[cid],
                "high_dilution_penalty_rank": high_dil[cid],
                "rank_stability_score": max(ranks) - min(ranks),
                "sensitivity_note": "not model tuning; risk-weight emphasis diagnostic only",
            }
        )
    return pd.DataFrame(rows)


def rank_variant(comp: pd.DataFrame, score_col: str) -> dict[str, int]:
    agg = comp.groupby("candidate_id")[score_col].min().sort_values(ascending=False)
    return {cid: int(rank + 1) for rank, cid in enumerate(agg.index)}


def rank_custom(comp: pd.DataFrame, ood=1.0, phase=1.0, dilution=1.0) -> dict[str, int]:
    tmp = comp.copy()
    tmp["custom_score"] = tmp["property_score"] - (
        0.20 * ood * tmp["ood_penalty"]
        + 0.15 * phase * tmp["phase_risk_penalty"]
        + 0.15 * tmp["uncertainty_penalty"]
        + 0.20 * dilution * tmp["dilution_instability_penalty"]
    )
    return rank_variant(tmp, "custom_score")
