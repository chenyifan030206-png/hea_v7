"""Dry-run AL-CAL1 acquisition from frozen candidate-response artifacts.

This script reads existing CSVs only. It does not load models, recompute model
predictions, alter T1--T5, rerun Pareto sorting, or write outside its audit
directory.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

AUDIT_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(AUDIT_DIR))
from POWDER_RECIPE_CALCULATOR import ATOMIC_WEIGHTS, DEFAULT_PREALLOY_AT, prealloy_weight_fractions  # noqa: E402

ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]
POWDERS = ["FeCoNiCr_prealloy", *ELEMENTS]
ANCHORS = ["CAND_46825", "CAND_28842", "CAND_41073", "CAND_13154"]  # VC-1, VC-4, VC-5, VC-6
ORIGINAL_VC = {
    "CAND_46825": "VC-1",
    "CAND_00002": "VC-2",
    "CAND_25895": "VC-3",
    "CAND_28842": "VC-4",
    "CAND_41073": "VC-5",
    "CAND_13154": "VC-6",
    "CAND_06516": "VC-S1",
}
CURRENT_INVENTORY = {
    "FeCoNiCr_prealloy": 208.09,
    "Fe": 79.64,
    "Co": 94.67,
    "Ni": 56.30,
    "Cr": 85.78,
    "Al": 92.13,
    "Ti": 83.41,
}
RESPONSE_COLUMNS = [
    "HV_pred_v2",
    "hv_high_probability_v2",
    "ys_high_probability_v2",
    "uts_high_probability_v2",
    "elong_good_probability_v2",
    "O1_hardness_benefit",
    "O2_strength_threshold",
    "O3_ductility_safety",
    "O4_phase_safety",
    "O5_applicability_boundary",
]

SCENARIOS = {
    "model_validation_heavy": {
        "response": 0.45, "composition": 0.10, "profile": 0.10, "domain": 0.10,
        "powder": 0.10, "lookahead": 0.10, "risk": 0.05,
    },
    "composition_coverage_heavy": {
        "response": 0.20, "composition": 0.40, "profile": 0.15, "domain": 0.10,
        "powder": 0.05, "lookahead": 0.05, "risk": 0.05,
    },
    "powder_safety_heavy": {
        "response": 0.20, "composition": 0.10, "profile": 0.05, "domain": 0.05,
        "powder": 0.30, "lookahead": 0.25, "risk": 0.05,
    },
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_nominal_v2(path: Path) -> pd.DataFrame:
    chunks = []
    usecols = ["candidate_id", "dilution_level", "HV_pred_v2", "hv_high_probability_v2",
               "ys_high_probability_v2", "uts_high_probability_v2", "elong_good_probability_v2",
               "aggregate_v2_OOD_level", "B2_Laves_Sigma_gate_status_v2"]
    for chunk in pd.read_csv(path, usecols=usecols, chunksize=100_000):
        chunks.append(chunk[np.isclose(chunk["dilution_level"], 0.0)])
    result = pd.concat(chunks, ignore_index=True).drop(columns="dilution_level")
    if len(result) != 75_885 or result["candidate_id"].nunique() != 75_885:
        raise RuntimeError(f"Expected 75,885 nominal frozen responses; got {len(result)}")
    return result


def recipe_matrix(compositions: np.ndarray) -> np.ndarray:
    aw = np.array([ATOMIC_WEIGHTS[el] for el in ELEMENTS], dtype=float)
    denominator = (compositions * aw).sum(axis=1)
    targets = 100.0 * compositions * aw / denominator[:, None]
    pre_wf_map = prealloy_weight_fractions(DEFAULT_PREALLOY_AT)
    pre_wf = np.array([pre_wf_map.get(el, 0.0) for el in ELEMENTS])
    ratios = targets[:, :4] / pre_wf[:4]
    pre_mass = ratios.min(axis=1)
    residuals = targets - pre_mass[:, None] * pre_wf[None, :]
    residuals[np.abs(residuals) < 1e-10] = 0.0
    recipes = np.column_stack([pre_mass, residuals])
    if np.any(recipes < -1e-8) or not np.allclose(recipes.sum(axis=1), 100.0, atol=1e-7):
        raise RuntimeError("Powder recipe mass balance failed")
    return np.maximum(recipes, 0.0)


def percentile_component(values: np.ndarray) -> np.ndarray:
    return pd.Series(values).rank(method="average", pct=True).to_numpy(float)


def min_distance(points: np.ndarray, anchors: np.ndarray) -> np.ndarray:
    distances = np.full(len(points), np.inf)
    for anchor in anchors:
        distances = np.minimum(distances, np.linalg.norm(points - anchor, axis=1))
    return distances


def exact_lookahead(
    index: int,
    recipes: np.ndarray,
    response_points: np.ndarray,
    anchor_points: np.ndarray,
    excluded_mask: np.ndarray,
) -> tuple[int, float, float]:
    inventory = np.array([CURRENT_INVENTORY[powder] for powder in POWDERS])
    remaining = inventory - recipes[index]
    feasible = np.all(recipes <= remaining[None, :] + 1e-8, axis=1) & ~excluded_mask
    feasible[index] = False
    count = int(feasible.sum())
    if count == 0:
        return 0, 0.0, 0.0
    expanded = np.vstack([anchor_points, response_points[index]])
    distances = min_distance(response_points[feasible], expanded)
    return count, float(np.median(distances)), float(np.quantile(distances, 0.90))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=AUDIT_DIR / "DRY_RUN_CANDIDATE_SHORTLIST.csv")
    args = parser.parse_args()
    rep_path = REPO_ROOT / "reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv"
    v2_path = REPO_ROOT / "reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv"
    rep = pd.read_csv(rep_path)
    if len(rep) != 75_885 or rep["candidate_id_or_row"].nunique() != 75_885:
        raise RuntimeError("Frozen REP candidate table failed the 75,885-row lock")
    v2 = read_nominal_v2(v2_path)
    data = rep.merge(v2, left_on="candidate_id_or_row", right_on="candidate_id", how="inner", validate="one_to_one")
    if len(data) != 75_885:
        raise RuntimeError(f"Candidate source join is incomplete: {len(data)} rows")

    compositions = data[ELEMENTS].to_numpy(float)
    recipes = recipe_matrix(compositions)
    inventory = np.array([CURRENT_INVENTORY[powder] for powder in POWDERS])
    feasible = np.all(recipes <= inventory[None, :] + 1e-8, axis=1)
    conservative_reserve = np.array([10.0] * len(POWDERS))
    conservative_feasible = np.all(recipes <= (inventory - conservative_reserve)[None, :] + 1e-8, axis=1)
    documented_window = (
        data["Fe"].between(18, 28) & data["Co"].between(15, 25)
        & data["Ni"].between(24, 36) & data["Cr"].between(14, 24)
        & data["Al"].between(4, 10) & data["Ti"].between(2, 8)
        & (data["Al"] + data["Ti"]).between(6, 14)
        & (data["Al"] / data["Ti"]).between(0.5, 4.0)
        & (data["Ni"] / (data["Al"] + data["Ti"])).between(2.0, 5.0)
        & (data[["Fe", "Co", "Ni", "Cr"]].sum(axis=1)).between(86, 94)
    ).to_numpy()

    response = data[RESPONSE_COLUMNS].rank(method="average", pct=True).to_numpy(float)
    composition_scaled = compositions / np.array([12.0, 13.0, 18.0, 15.0, 10.0, 8.0])
    anchor_mask = data["candidate_id_or_row"].isin(ANCHORS).to_numpy()
    if int(anchor_mask.sum()) != 4:
        raise RuntimeError("One or more fixed anchor IDs are absent")
    response_distance = min_distance(response, response[anchor_mask])
    composition_distance = min_distance(composition_scaled, composition_scaled[anchor_mask])

    anchor_profiles = data.loc[anchor_mask, "best_profile"].value_counts().to_dict()
    anchor_domains = data.loc[anchor_mask, "OOD_warning"].value_counts().to_dict()
    profile_gain = data["best_profile"].map(lambda value: 1.0 / (1.0 + anchor_profiles.get(value, 0))).to_numpy(float)
    domain_gain = data["OOD_warning"].map(lambda value: 1.0 / (1.0 + anchor_domains.get(value, 0))).to_numpy(float)
    remaining_fraction = np.clip((inventory[None, :] - recipes) / inventory[None, :], 0.0, 1.0)
    powder_margin = remaining_fraction.min(axis=1)
    lookahead_proxy = remaining_fraction.mean(axis=1)
    risk = (~data["phase_gate_status"].fillna("").str.lower().eq("controlled")).astype(float).to_numpy()
    redundancy = np.exp(-composition_distance)

    components = {
        "response": percentile_component(response_distance),
        "composition": percentile_component(composition_distance),
        "profile": profile_gain,
        "domain": domain_gain,
        "powder": percentile_component(powder_margin),
        "lookahead": percentile_component(lookahead_proxy),
        "risk": risk,
        "redundancy": redundancy,
    }
    data["powder_feasible_no_reserve"] = feasible
    data["powder_feasible_10g_reserve"] = conservative_feasible
    data["documented_manuscript_window_pass"] = documented_window
    for name, values in components.items():
        data[f"component_{name}"] = values

    excluded = anchor_mask.copy()
    for scenario, weights in SCENARIOS.items():
        score = (
            weights["response"] * components["response"]
            + weights["composition"] * components["composition"]
            + weights["profile"] * components["profile"]
            + weights["domain"] * components["domain"]
            + weights["powder"] * components["powder"]
            + weights["lookahead"] * components["lookahead"]
            - weights["risk"] * components["risk"]
            - 0.03 * components["redundancy"]
        )
        score[~feasible | excluded] = -np.inf
        data[f"score_{scenario}"] = score
        data[f"rank_{scenario}"] = pd.Series(score).rank(method="min", ascending=False).astype("Int64")
        documented_score = score.copy()
        documented_score[~documented_window] = -np.inf
        data[f"score_{scenario}_documented_window"] = documented_score
        data[f"rank_{scenario}_documented_window"] = pd.Series(documented_score).rank(method="min", ascending=False).astype("Int64")

    rank_columns = [f"rank_{name}" for name in SCENARIOS]
    data["mean_scenario_rank"] = data[rank_columns].astype(float).mean(axis=1)
    data["rank_span"] = data[rank_columns].astype(float).max(axis=1) - data[rank_columns].astype(float).min(axis=1)
    aggregate = data[feasible & ~excluded].nsmallest(20, "mean_scenario_rank")
    scenario_top = pd.concat([
        data.nlargest(20, f"score_{scenario}") for scenario in SCENARIOS
    ])
    original_pool = data[data["candidate_id_or_row"].isin(set(ORIGINAL_VC) - set(ANCHORS)) & feasible]
    original_best = original_pool.nsmallest(1, "mean_scenario_rank")
    documented_rank_columns = [f"rank_{name}_documented_window" for name in SCENARIOS]
    data["mean_scenario_rank_documented_window"] = data[documented_rank_columns].astype(float).mean(axis=1)
    documented_top = data[feasible & ~excluded & documented_window].nsmallest(20, "mean_scenario_rank_documented_window")
    documented_scenario_top = pd.concat([
        data.nlargest(20, f"score_{scenario}_documented_window") for scenario in SCENARIOS
    ])
    candidates = pd.concat([aggregate, scenario_top, original_best, documented_top, documented_scenario_top]).drop_duplicates("candidate_id_or_row")

    lookahead_results = {}
    for index in candidates.index:
        lookahead_results[index] = exact_lookahead(index, recipes, response, response[anchor_mask], excluded)
    data["lookahead_feasible_count"] = pd.Series({i: v[0] for i, v in lookahead_results.items()})
    data["lookahead_response_distance_median"] = pd.Series({i: v[1] for i, v in lookahead_results.items()})
    data["lookahead_response_distance_p90"] = pd.Series({i: v[2] for i, v in lookahead_results.items()})

    exact = data.loc[list(lookahead_results)].copy()
    exact = exact[exact["lookahead_feasible_count"] >= 1]
    exact["lookahead_count_pct"] = exact["lookahead_feasible_count"].rank(pct=True)
    exact["powder_exact_score"] = (
        0.20 * exact["component_response"] + 0.10 * exact["component_composition"]
        + 0.05 * exact["component_profile"] + 0.05 * exact["component_domain"]
        + 0.25 * exact["component_powder"] + 0.30 * exact["lookahead_count_pct"]
        - 0.05 * exact["component_risk"] - 0.03 * exact["component_redundancy"]
    )
    powder_best = exact.nlargest(1, "powder_exact_score")
    full_best = data[feasible & ~excluded].nsmallest(1, "mean_scenario_rank")
    top10 = data[feasible & ~excluded].nsmallest(10, "mean_scenario_rank")
    documented_best = data[feasible & ~excluded & documented_window].nsmallest(1, "mean_scenario_rank_documented_window")
    documented_top10 = data[feasible & ~excluded & documented_window].nsmallest(10, "mean_scenario_rank_documented_window")
    scenario_leaders = pd.concat([
        data.nlargest(1, f"score_{scenario}") for scenario in SCENARIOS
    ])
    documented_scenario_leaders = pd.concat([
        data.nlargest(1, f"score_{scenario}_documented_window") for scenario in SCENARIOS
    ])
    selected = pd.concat([
        top10, documented_top10, scenario_leaders, documented_scenario_leaders,
        full_best, documented_best, original_best, powder_best,
    ]).drop_duplicates("candidate_id_or_row").copy()
    missing_exact = [index for index in selected.index if index not in lookahead_results]
    for index in missing_exact:
        lookahead_results[index] = exact_lookahead(index, recipes, response, response[anchor_mask], excluded)
    for index in selected.index:
        selected.loc[index, "lookahead_feasible_count"] = lookahead_results[index][0]
        selected.loc[index, "lookahead_response_distance_median"] = lookahead_results[index][1]
        selected.loc[index, "lookahead_response_distance_p90"] = lookahead_results[index][2]

    labels = []
    full_id = full_best.iloc[0]["candidate_id_or_row"]
    original_id = original_best.iloc[0]["candidate_id_or_row"]
    powder_id = powder_best.iloc[0]["candidate_id_or_row"]
    documented_id = documented_best.iloc[0]["candidate_id_or_row"]
    full_leader_ids = set(scenario_leaders["candidate_id_or_row"])
    documented_leader_ids = set(documented_scenario_leaders["candidate_id_or_row"])
    for _, row in selected.iterrows():
        bucket = ["top10_overall"]
        if row["candidate_id_or_row"] == full_id:
            bucket.append("best_full_pool")
        if row["candidate_id_or_row"] == original_id:
            bucket.append("best_original_vc")
        if row["candidate_id_or_row"] == powder_id:
            bucket.append("best_powder_conservative")
        if row["candidate_id_or_row"] == documented_id:
            bucket.append("best_documented_window_sensitivity")
        if row["candidate_id_or_row"] in full_leader_ids:
            bucket.append("full_pool_scenario_leader")
        if row["candidate_id_or_row"] in documented_leader_ids:
            bucket.append("documented_window_scenario_leader")
        labels.append(";".join(bucket))
    selected["selection_bucket"] = labels
    selected["original_vc_label"] = selected["candidate_id_or_row"].map(ORIGINAL_VC).fillna("")
    for powder_index, powder in enumerate(POWDERS):
        selected[f"recipe_{powder}_g"] = recipes[selected.index, powder_index]
    selected["recipe_total_g"] = selected[[f"recipe_{powder}_g" for powder in POWDERS]].sum(axis=1)
    selected["recipe_status"] = "PROVISIONAL_EQUIATOMIC_PREALLOY"
    selected["decision_status"] = "DRY_RUN_ONLY_PENDING_VC5_VC6_AND_AL_CAL1_EXPERIMENTS"
    selected["source_rep_sha256"] = sha256(rep_path)
    selected["source_v2_sha256"] = sha256(v2_path)
    output_columns = [
        "selection_bucket", "candidate_id_or_row", "original_vc_label", *ELEMENTS,
        "best_profile", "pareto_front_rank", "OOD_warning", *RESPONSE_COLUMNS,
        *[f"component_{name}" for name in components],
        *[f"score_{name}" for name in SCENARIOS], *rank_columns,
        *[f"score_{name}_documented_window" for name in SCENARIOS], *documented_rank_columns,
        "mean_scenario_rank", "rank_span", "powder_feasible_no_reserve", "powder_feasible_10g_reserve",
        "documented_manuscript_window_pass", "mean_scenario_rank_documented_window",
        "lookahead_feasible_count", "lookahead_response_distance_median", "lookahead_response_distance_p90",
        *[f"recipe_{powder}_g" for powder in POWDERS], "recipe_total_g", "recipe_status",
        "decision_status", "source_rep_sha256", "source_v2_sha256",
    ]
    selected[output_columns].sort_values(["mean_scenario_rank", "candidate_id_or_row"]).to_csv(args.output, index=False)

    top_ids = {scenario: data.nlargest(1, f"score_{scenario}").iloc[0]["candidate_id_or_row"] for scenario in SCENARIOS}
    documented_top_ids = {scenario: data.nlargest(1, f"score_{scenario}_documented_window").iloc[0]["candidate_id_or_row"] for scenario in SCENARIOS}
    disagreement = len(set(top_ids.values())) > 1
    report = AUDIT_DIR / "DRY_RUN_DECISION_REPORT.md"
    lines = [
        "# AL-CAL1 dry-run decision report", "",
        "## Status", "",
        "This is a provisional information-gain dry-run. It does not lock AL-CAL1 and does not select AL-OPT1.",
        f"Scenario top-candidate disagreement: **{'YES' if disagreement else 'NO'}**.",
        "Because the scenario leaders are not unanimous, the route stops at a top-3 review gate.", "",
        "## Scenario leaders", "",
    ]
    for scenario, candidate_id in top_ids.items():
        lines.append(f"- `{scenario}`: `{candidate_id}`")
    lines.extend(["", "## Documented-window sensitivity leaders", ""])
    for scenario, candidate_id in documented_top_ids.items():
        lines.append(f"- `{scenario}`: `{candidate_id}`")
    lines.extend([
        "", "## Required comparison outputs", "",
        f"- Best full-pool aggregate dry-run: `{full_id}`.",
        f"- Best remaining original-VC dry-run: `{original_id}` ({ORIGINAL_VC.get(original_id, '')}).",
        f"- Best powder-conservative candidate among exact-lookahead scenario finalists: `{powder_id}`.",
        f"- Best documented-manuscript-window sensitivity candidate: `{documented_id}`.",
        "- Candidate-source constraint mismatch prevents treating either list as a final AL-CAL1 recommendation.",
        "", "## Method boundary", "",
        "Frozen nominal-response columns and frozen T1--T5/Pareto/profile/domain fields were read only.",
        "Response and composition distances are maximin distances from VC-1/VC-4/VC-5/VC-6 anchors.",
        "Exact two-step look-ahead was evaluated for the union of scenario finalists and reported shortlist; it requires at least one remaining 100 g feasible candidate.",
        "Response-space coverage is summarized by the median and 90th percentile nearest-anchor distance among remaining feasible candidates.",
        "No final calibration was fitted because five complete candidate-level experimental rows are not available.",
    ])
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
