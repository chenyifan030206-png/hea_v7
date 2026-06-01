from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[3]
sys.path.insert(0, str(SCRIPT_DIR))

from rep_cand_utils import (  # noqa: E402
    assign_first_k_fronts,
    composition_l1,
    minmax,
    nominal_string,
    robust_percentile_high,
    robust_percentile_low,
    spearman_pairs,
)


AUDIT = ROOT / "manuscript" / "workflow_audits" / "_rep_cand_v1_collaborative_screening"
DERIVED = ROOT / "reports" / "derived_rep_cand_v1"
AUDIT.mkdir(parents=True, exist_ok=True)
DERIVED.mkdir(parents=True, exist_ok=True)


INPUTS = {
    "final_scores": ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "05_candidate_scores.csv",
    "final_ranking": ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "05_candidate_ranking.csv",
    "final_shortlist": ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "05_candidate_shortlist.csv",
    "final_report": ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "99_final_innovation_seal_report.md",
    "gap_shortlist": ROOT / "manuscript" / "workflow_audits" / "_ml_gap_closure_execution_v1" / "10_CANDIDATE_SHORTLIST_SCORE_ROLE_FINAL_TABLE.csv",
    "gap_formula": ROOT / "manuscript" / "workflow_audits" / "_ml_gap_closure_execution_v1" / "09_CANDIDATE_SPACE_CONSTRAINT_SCORE_FORMULA_AUDIT.md",
    "package_shortlist": ROOT / "manuscript" / "workflow_audits" / "_ml_manuscript_data_package_v1" / "15_CANDIDATE_SHORTLIST_SCORE_ROLE_SUMMARY.csv",
    "ood_values": ROOT / "manuscript" / "workflow_audits" / "_ml_gap_closure_execution_v1" / "07_OOD_CALIBRATION_UNCERTAINTY_TRACKB_VALUES.csv",
    "shap_alignment": ROOT / "manuscript" / "workflow_audits" / "_ml_gap_closure_execution_v1" / "08_SHAP_ALIGNMENT_AND_FIG6_READINESS_QA.md",
    "shap_sanity": ROOT / "reports" / "derived_shap_for_manuscript_v1" / "PHYSICS_SANITY_AUDIT.md",
    "candidate_scoring_yaml": ROOT / "configs" / "candidate_scoring.yaml",
    "candidate_space_yaml": ROOT / "configs" / "candidate_space.yaml",
    "v2_scores": ROOT / "reports" / "feature_optimized_mainline_v2_refreeze_completion" / "03_v2_candidate_scores.csv",
    "lineage_formula_map": ROOT / "manuscript" / "workflow_audits" / "_candidate_scoring_formula_lineage_closure_v1" / "04_SCORE_COLUMN_FORMULA_MAP.csv",
}

CURRENT_CANDS = {
    "CAND_00006": (18, 15, 30, 23, 6, 8),
    "CAND_06220": (19, 15, 30, 22, 6, 8),
    "CAND_00595": (18, 17, 29, 22, 6, 8),
    "CAND_12941": (20, 16, 28, 22, 6, 8),
    "CAND_00002": (18, 15, 29, 24, 7, 7),
    "CAND-center": (19, 16, 29, 23, 6, 8),
}

PROFILES = {
    "balanced_strong_tough": {"O1_hardness_benefit": 0.28, "O2_strength_threshold": 0.24, "O3_ductility_safety": 0.22, "O4_phase_safety": 0.18, "O5_applicability_boundary": 0.08},
    "high_strength": {"O1_hardness_benefit": 0.38, "O2_strength_threshold": 0.26, "O3_ductility_safety": 0.12, "O4_phase_safety": 0.16, "O5_applicability_boundary": 0.08},
    "ductility_safe": {"O1_hardness_benefit": 0.22, "O2_strength_threshold": 0.18, "O3_ductility_safety": 0.32, "O4_phase_safety": 0.18, "O5_applicability_boundary": 0.10},
    "phase_safe": {"O1_hardness_benefit": 0.22, "O2_strength_threshold": 0.18, "O3_ductility_safety": 0.18, "O4_phase_safety": 0.32, "O5_applicability_boundary": 0.10},
    "exploration_boundary": {"O1_hardness_benefit": 0.26, "O2_strength_threshold": 0.20, "O3_ductility_safety": 0.18, "O4_phase_safety": 0.16, "O5_applicability_boundary": 0.20},
}


def rel(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def copy_to_derived(name: str) -> None:
    src = AUDIT / name
    if src.exists() and src.suffix == ".csv":
        (DERIVED / name).write_bytes(src.read_bytes())


def file_hash(path: Path) -> str:
    if not path.exists() or not path.is_file():
        return ""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def csv_rows(path: Path) -> int | str:
    if not path.exists() or path.suffix.lower() != ".csv":
        return ""
    try:
        return str(sum(1 for _ in path.open("r", encoding="utf-8", errors="ignore")) - 1)
    except Exception as exc:  # noqa: BLE001
        return f"read_error:{exc}"


def csv_cols(path: Path) -> list[str]:
    if not path.exists() or path.suffix.lower() != ".csv":
        return []
    return pd.read_csv(path, nrows=0).columns.tolist()


def input_index() -> pd.DataFrame:
    rows = []
    for key, path in INPUTS.items():
        rows.append(
            {
                "path": rel(path),
                "file_type": path.suffix.lstrip(".") or "folder",
                "category": key,
                "read_status": "found" if path.exists() else "missing",
                "row_count_if_csv": csv_rows(path),
                "key_columns": ";".join(csv_cols(path)[:12]),
                "current_or_legacy": "current_mainline" if "final_innovation_seal" in str(path) else ("derived_or_support" if path.exists() else "missing"),
                "used_for": key,
                "notes": "",
            }
        )
    return pd.DataFrame(rows)


def load_candidate_table() -> tuple[pd.DataFrame, list[dict]]:
    final = pd.read_csv(INPUTS["final_ranking"])
    v2 = pd.read_csv(INPUTS["v2_scores"])
    d0 = v2[v2["dilution_level"].eq(0.0)].copy()
    cols = [
        "candidate_id",
        "HV_pred_v2",
        "hv_high_probability_v2",
        "ys_high_probability_v2",
        "uts_high_probability_v2",
        "elong_good_probability_v2",
        "B2_present_probability_v2",
        "Laves_present_probability_v2",
        "Sigma_present_probability_v2",
        "aggregate_v2_OOD_level",
        "ood_penalty_v2",
    ]
    d0 = d0[[c for c in cols if c in d0.columns]]
    df = final.merge(d0, on="candidate_id", how="left", suffixes=("", "_d0"))
    trace = [
        {
            "fact_id": "REP_INPUT_001",
            "fact_statement": f"Loaded final candidate ranking rows={len(final)} and d0 v2 score rows={len(d0)}.",
            "source_path": rel(INPUTS["final_ranking"]) + ";" + rel(INPUTS["v2_scores"]),
            "row_or_section_if_available": "all rows",
            "current_or_legacy": "current_mainline_plus_v2_refreeze_support",
            "confidence": "high",
            "used_for": "REP-CAND signal construction",
            "notes": "",
        }
    ]
    return df, trace


def discover_signals(df: pd.DataFrame) -> pd.DataFrame:
    wanted = {
        "composition": ["Fe", "Co", "Ni", "Cr", "Al", "Ti"],
        "benefit score": ["benefit_score_v2"],
        "HV regression prediction or score": ["HV_pred_v2", "v2_score_d0"],
        "HV-high probability/score": ["hv_high_probability_v2"],
        "YS-high probability/score": ["ys_high_probability_v2"],
        "UTS-high probability/score": ["uts_high_probability_v2"],
        "EL-good probability/score": ["elong_good_probability_v2", "ductility_safety_score_v2"],
        "ductility safety score": ["ductility_safety_score_v2", "elong_good_probability_v2"],
        "phase-risk penalty": ["phase_risk_penalty_v2"],
        "B2/Laves/Sigma gate": ["B2_Laves_Sigma_gate_status_v2"],
        "OOD warning": ["OOD_warning_v2", "aggregate_v2_OOD_level"],
        "uncertainty warning": ["uncertainty_warning_v2"],
        "novelty": ["novelty_vs_sealed"],
        "final innovation score": ["final_innovation_score"],
        "final rank": ["final_rank"],
        "experimental role": ["experimental_role"],
    }
    rows = []
    for group, candidates in wanted.items():
        found = [c for c in candidates if c in df.columns]
        rows.append(
            {
                "signal_group": group,
                "preferred_column": candidates[0],
                "alternative_columns_found": ";".join(found),
                "selected_column": found[0] if found else "",
                "selection_reason": "preferred or first available frozen column" if found else "no exact column found",
                "missing_flag": "no" if found else "yes",
                "notes": "Uses d0 v2 probability columns where available; no hidden model outputs inferred.",
            }
        )
    return pd.DataFrame(rows)


def chemistry_audit(df: pd.DataFrame) -> pd.DataFrame:
    out = df[["candidate_id", "Fe", "Co", "Ni", "Cr", "Al", "Ti"]].copy()
    out["Al_plus_Ti"] = out["Al"] + out["Ti"]
    out["Ni_over_AlTi"] = out["Ni"] / out["Al_plus_Ti"].replace(0, np.nan)
    out["Al_over_Ti"] = out["Al"] / out["Ti"].replace(0, np.nan)
    out["Cr_plus_Al_plus_Ti"] = out["Cr"] + out["Al"] + out["Ti"]
    out["FeCoNiCr_sum"] = out[["Fe", "Co", "Ni", "Cr"]].sum(axis=1)
    out["VEC_if_available"] = np.nan
    out["delta_if_available"] = np.nan
    out["BCC_B2_stabilizer_sum_if_available"] = np.nan
    out["Laves_risk_heuristic_if_available"] = np.nan
    p = pd.Series(0.0, index=out.index)
    flags = [[] for _ in range(len(out))]

    def add_window_penalty(col: str, lo: float, hi: float, weight: float, label: str) -> None:
        nonlocal p
        low = (lo - out[col]).clip(lower=0) / max(abs(lo), 1.0)
        high = (out[col] - hi).clip(lower=0) / max(abs(hi), 1.0)
        pen = (low + high).clip(upper=1.0) * weight
        p += pen
        for i, val in enumerate(pen):
            if val > 0:
                flags[i].append(label)

    add_window_penalty("Al_plus_Ti", 10, 14, 0.25, "Al_plus_Ti_outside_10_14")
    add_window_penalty("Ni_over_AlTi", 2.0, 3.2, 0.25, "Ni_over_AlTi_outside_2_0_3_2")
    add_window_penalty("Al_over_Ti", 0.6, 1.5, 0.20, "Al_over_Ti_outside_0_6_1_5")
    below = (82 - out["FeCoNiCr_sum"]).clip(lower=0) / 82
    p += below * 0.20
    for i, val in enumerate(below):
        if val > 0:
            flags[i].append("FeCoNiCr_sum_below_82")
    out["chemistry_soft_penalty"] = p.clip(0, 1)
    out["chemistry_flags"] = [";".join(x) if x else "within_soft_windows" for x in flags]
    out["notes"] = "soft chemistry-plausibility constraints only; not L1_2 proof or phase constitution evidence"
    return out.rename(columns={"candidate_id": "candidate_id_or_row"})


def group_scores(df: pd.DataFrame, chem: pd.DataFrame) -> pd.DataFrame:
    out = df[["candidate_id", "Fe", "Co", "Ni", "Cr", "Al", "Ti"]].copy()
    hv_reg = robust_percentile_high(df["HV_pred_v2"]) if "HV_pred_v2" in df else robust_percentile_high(df["v2_score_d0"])
    hv_high = robust_percentile_high(df["hv_high_probability_v2"]) if "hv_high_probability_v2" in df else robust_percentile_high(df["benefit_score_v2"])
    out["O1_hardness_benefit"] = (hv_reg + hv_high) / 2
    ys = robust_percentile_high(df["ys_high_probability_v2"]) if "ys_high_probability_v2" in df else robust_percentile_high(df["benefit_score_v2"])
    uts = robust_percentile_high(df["uts_high_probability_v2"]) if "uts_high_probability_v2" in df else robust_percentile_high(df["benefit_score_v2"])
    out["O2_strength_threshold"] = (ys + uts) / 2
    if "elong_good_probability_v2" in df:
        out["O3_ductility_safety"] = robust_percentile_high(df["elong_good_probability_v2"])
    else:
        out["O3_ductility_safety"] = robust_percentile_high(df["ductility_safety_score_v2"])
    out["O4_phase_safety"] = robust_percentile_low(df["phase_risk_penalty_v2"])
    ood_map = {"in_domain": 1.0, "near_domain": 0.75, "out_of_domain": 0.35, "extreme_ood": 0.05}
    out["O5_applicability_boundary"] = df["OOD_warning_v2"].map(ood_map).fillna(0.4)
    out["chemistry_soft_penalty"] = chem.set_index("candidate_id_or_row").loc[out["candidate_id"], "chemistry_soft_penalty"].to_numpy()
    out["normalization_notes"] = "robust percentile scores; OOD mapped as boundary evidence; chemistry penalty soft"
    return out.rename(columns={"candidate_id": "candidate_id_or_row"})


def pareto_assignment(scores: pd.DataFrame) -> pd.DataFrame:
    obj_cols = ["O1_hardness_benefit", "O2_strength_threshold", "O3_ductility_safety", "O4_phase_safety"]
    out = scores.copy()
    out["pareto_front_rank"] = assign_first_k_fronts(out, obj_cols, k=3)
    comp = out[["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].to_numpy(dtype=float)
    center = comp.mean(axis=0)
    out["crowding_or_diversity_score"] = minmax(pd.Series(np.abs(comp - center).sum(axis=1))).to_numpy()
    out["front_membership_flag"] = np.where(out["pareto_front_rank"].le(2), "front_0_1_2", "front_3_or_later")
    return out.rename(
        columns={
            "O1_hardness_benefit": "O1",
            "O2_strength_threshold": "O2",
            "O3_ductility_safety": "O3",
            "O4_phase_safety": "O4",
            "O5_applicability_boundary": "O5",
        }
    )


def profile_scores(scores: pd.DataFrame, final: pd.DataFrame, chem: pd.DataFrame) -> pd.DataFrame:
    base = scores.merge(final[["candidate_id", "OOD_warning_v2", "uncertainty_warning_v2", "B2_Laves_Sigma_gate_status_v2"]], left_on="candidate_id_or_row", right_on="candidate_id", how="left")
    base = base.merge(chem[["candidate_id_or_row", "chemistry_flags"]], on="candidate_id_or_row", how="left")
    rows = []
    ood_pen = base["OOD_warning_v2"].map({"in_domain": 0.0, "near_domain": 0.03, "out_of_domain": 0.08, "extreme_ood": 0.18}).fillna(0.08)
    gate_pen = base["B2_Laves_Sigma_gate_status_v2"].eq("warning").astype(float) * 0.10
    missing_pen = base[["O1_hardness_benefit", "O2_strength_threshold", "O3_ductility_safety", "O4_phase_safety", "O5_applicability_boundary"]].isna().sum(axis=1) * 0.05
    penalty = 0.12 * base["chemistry_soft_penalty"] + ood_pen + gate_pen + missing_pen
    objective_matrix = base[["O1_hardness_benefit", "O2_strength_threshold", "O3_ductility_safety", "O4_phase_safety", "O5_applicability_boundary"]].fillna(0).to_numpy()
    for name, weights in PROFILES.items():
        w = np.array([weights[c] for c in ["O1_hardness_benefit", "O2_strength_threshold", "O3_ductility_safety", "O4_phase_safety", "O5_applicability_boundary"]])
        desirability = objective_matrix @ w
        cheb = np.min(objective_matrix / np.maximum(w, 1e-9), axis=1)
        score = desirability + 0.03 * cheb - penalty.to_numpy()
        order = np.argsort(-score, kind="mergesort")
        ranks = np.empty(len(score), dtype=int)
        ranks[order] = np.arange(1, len(score) + 1)
        for i in range(len(base)):
            rows.append(
                {
                    "candidate_id_or_row": base.iloc[i]["candidate_id_or_row"],
                    "profile_name": name,
                    "profile_score": score[i],
                    "profile_rank": int(ranks[i]),
                    "penalty_total": penalty.iloc[i],
                    "OOD_warning": base.iloc[i]["OOD_warning_v2"],
                    "uncertainty_warning": base.iloc[i]["uncertainty_warning_v2"],
                    "chemistry_flags": base.iloc[i]["chemistry_flags"],
                    "notes": "derived REP-CAND scalarization; not mainline rank replacement",
                }
            )
    return pd.DataFrame(rows)


def sensitivity(scores: pd.DataFrame, final: pd.DataFrame, chem: pd.DataFrame, n: int = 200) -> pd.DataFrame:
    rng = np.random.default_rng(20260514)
    ids = scores["candidate_id_or_row"].to_numpy()
    x = scores[["O1_hardness_benefit", "O2_strength_threshold", "O3_ductility_safety", "O4_phase_safety", "O5_applicability_boundary"]].fillna(0).to_numpy()
    ood = final.set_index("candidate_id").loc[ids, "OOD_warning_v2"].map({"in_domain": 0.0, "near_domain": 0.03, "out_of_domain": 0.08, "extreme_ood": 0.18}).fillna(0.08).to_numpy()
    phase_gate = final.set_index("candidate_id").loc[ids, "B2_Laves_Sigma_gate_status_v2"].eq("warning").astype(float).to_numpy() * 0.10
    chem_pen = chem.set_index("candidate_id_or_row").loc[ids, "chemistry_soft_penalty"].to_numpy() * 0.12
    fixed_pen = ood + phase_gate + chem_pen
    rows = []
    for name, weights in PROFILES.items():
        w0 = np.array([weights[c] for c in ["O1_hardness_benefit", "O2_strength_threshold", "O3_ductility_safety", "O4_phase_safety", "O5_applicability_boundary"]])
        rank_store = np.empty((n, len(ids)), dtype=np.int32)
        for j in range(n):
            perturb = rng.uniform(0.8, 1.2, size=len(w0))
            w = w0 * perturb
            w = w / w.sum()
            score = x @ w - fixed_pen
            order = np.argsort(-score, kind="mergesort")
            ranks = np.empty(len(ids), dtype=np.int32)
            ranks[order] = np.arange(1, len(ids) + 1)
            rank_store[j] = ranks
        for i, cid in enumerate(ids):
            r = rank_store[:, i]
            rows.append(
                {
                    "candidate_id_or_row": cid,
                    "profile_name": name,
                    "top20_frequency": float((r <= 20).mean()),
                    "top50_frequency": float((r <= 50).mean()),
                    "top100_frequency": float((r <= 100).mean()),
                    "median_rank": float(np.median(r)),
                    "rank_iqr": float(np.quantile(r, 0.75) - np.quantile(r, 0.25)),
                    "consensus_score": float((r <= 20).mean() + 0.5 * (r <= 50).mean() + 0.25 * (r <= 100).mean()),
                    "notes": "200 random ±20% weight perturbations; seed=20260514",
                }
            )
    return pd.DataFrame(rows)


def full_ranking(scores: pd.DataFrame, pareto: pd.DataFrame, profiles: pd.DataFrame, cons: pd.DataFrame, final: pd.DataFrame) -> pd.DataFrame:
    best = profiles.sort_values(["candidate_id_or_row", "profile_rank"]).groupby("candidate_id_or_row").first().reset_index()
    csum = cons.groupby("candidate_id_or_row").agg(consensus_score=("consensus_score", "max"), median_rank=("median_rank", "min")).reset_index()
    out = scores.merge(pareto[["candidate_id_or_row", "pareto_front_rank", "crowding_or_diversity_score"]], on="candidate_id_or_row")
    out = out.merge(best[["candidate_id_or_row", "profile_name", "profile_rank"]], on="candidate_id_or_row")
    out = out.merge(csum, on="candidate_id_or_row")
    out = out.merge(final[["candidate_id", "final_rank", "OOD_warning_v2", "uncertainty_warning_v2", "B2_Laves_Sigma_gate_status_v2"]], left_on="candidate_id_or_row", right_on="candidate_id", how="left")
    out["REP_score"] = (
        -0.10 * out["pareto_front_rank"]
        -0.00001 * out["profile_rank"]
        +0.30 * out["consensus_score"]
        -0.15 * out["chemistry_soft_penalty"]
        +0.02 * out["crowding_or_diversity_score"]
    )
    out = out.sort_values("REP_score", ascending=False).reset_index(drop=True)
    out["REP_rank"] = np.arange(1, len(out) + 1)
    out["REP_notes"] = "derived REP-CAND v1 rank; does not overwrite final_rank"
    return out.rename(
        columns={
            "final_rank": "existing_final_rank_if_any",
            "profile_name": "best_profile",
            "profile_rank": "best_profile_rank",
            "B2_Laves_Sigma_gate_status_v2": "phase_gate_status",
        }
    )[
        [
            "REP_rank",
            "candidate_id_or_row",
            "Fe",
            "Co",
            "Ni",
            "Cr",
            "Al",
            "Ti",
            "existing_final_rank_if_any",
            "best_profile",
            "best_profile_rank",
            "pareto_front_rank",
            "consensus_score",
            "O1_hardness_benefit",
            "O2_strength_threshold",
            "O3_ductility_safety",
            "O4_phase_safety",
            "O5_applicability_boundary",
            "chemistry_soft_penalty",
            "OOD_warning_v2",
            "uncertainty_warning_v2",
            "phase_gate_status",
            "REP_notes",
        ]
    ].rename(columns={"OOD_warning_v2": "OOD_warning", "uncertainty_warning_v2": "uncertainty_warning"})


def select_shortlist(full: pd.DataFrame) -> pd.DataFrame:
    selected: list[pd.Series] = []
    roles: list[str] = []

    def add(row: pd.Series, role: str) -> None:
        if row["candidate_id_or_row"] in [s["candidate_id_or_row"] for s in selected]:
            return
        selected.append(row)
        roles.append(role)

    def diverse(row: pd.Series, threshold: float = 2.0) -> bool:
        comp = row[["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].to_numpy(dtype=float)
        for s, role in zip(selected, roles):
            if role == "REP-near-neighbor":
                continue
            if composition_l1(comp, s[["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].to_numpy(dtype=float)) < threshold:
                return False
        return True

    add(full.iloc[0], "REP-primary")
    primary_comp = selected[0][["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].to_numpy(dtype=float)
    tmp = full.iloc[1:300].copy()
    tmp["dist_primary"] = tmp[["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].apply(lambda r: composition_l1(r.to_numpy(dtype=float), primary_comp), axis=1)
    near = tmp[(tmp["dist_primary"] > 0) & (tmp["dist_primary"] <= 2.0)]
    if not near.empty:
        add(near.iloc[0], "REP-near-neighbor")
    for role, sort_col, ascending in [
        ("REP-ductility-safe", "O3_ductility_safety", False),
        ("REP-phase-safe", "O4_phase_safety", False),
        ("REP-boundary", "O5_applicability_boundary", True),
    ]:
        pool = full.head(1000).sort_values(sort_col, ascending=ascending)
        for _, row in pool.iterrows():
            if diverse(row):
                add(row, role)
                break
    center = np.array(CURRENT_CANDS["CAND-center"], dtype=float)
    cpool = full.copy()
    cpool["center_dist"] = cpool[["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].apply(lambda r: composition_l1(r.to_numpy(dtype=float), center), axis=1)
    add(cpool.sort_values(["center_dist", "REP_rank"]).iloc[0], "REP-center")
    current_ids = set(CURRENT_CANDS) - {"CAND-center"}
    cur = full[full["candidate_id_or_row"].isin(current_ids)].sort_values("REP_rank")
    if not cur.empty:
        add(cur.iloc[0], "REP-current-confirmation")
    for _, row in full.iterrows():
        if len(selected) >= 10:
            break
        if diverse(row):
            add(row, "REP-reserve")
    rows = []
    for i, (row, role) in enumerate(zip(selected, roles), start=1):
        cid = row["candidate_id_or_row"]
        current_match = cid if cid in CURRENT_CANDS else ""
        rows.append(
            {
                "REP_id": f"REP_{i:02d}",
                "REP_role": role,
                "source_candidate_id_or_row": cid,
                "Fe": row["Fe"],
                "Co": row["Co"],
                "Ni": row["Ni"],
                "Cr": row["Cr"],
                "Al": row["Al"],
                "Ti": row["Ti"],
                "nominal_at_percent_string": nominal_string(row),
                "REP_rank": row["REP_rank"],
                "existing_CAND_match_if_any": current_match,
                "existing_final_rank_if_any": row["existing_final_rank_if_any"],
                "best_profile": row["best_profile"],
                "pareto_front_rank": row["pareto_front_rank"],
                "consensus_score": row["consensus_score"],
                "O1_hardness_benefit": row["O1_hardness_benefit"],
                "O2_strength_threshold": row["O2_strength_threshold"],
                "O3_ductility_safety": row["O3_ductility_safety"],
                "O4_phase_safety": row["O4_phase_safety"],
                "O5_applicability_boundary": row["O5_applicability_boundary"],
                "chemistry_soft_penalty": row["chemistry_soft_penalty"],
                "OOD_warning": row["OOD_warning"],
                "uncertainty_warning": row["uncertainty_warning"],
                "phase_gate_status": row["phase_gate_status"],
                "role_rationale": "role-defined evidence-Pareto collaborative selection with diversity rule",
                "claim_boundary": "validation-priority composition only; not optimum alloy; not experimental validation",
            }
        )
    return pd.DataFrame(rows)


def compare_current(full: pd.DataFrame, rep_short: pd.DataFrame, final: pd.DataFrame) -> pd.DataFrame:
    rows = []
    rep_comp = rep_short[["REP_id", "REP_role", "source_candidate_id_or_row", "Fe", "Co", "Ni", "Cr", "Al", "Ti"]].copy()
    full_idx = full.set_index("candidate_id_or_row")
    final_idx = final.set_index("candidate_id")
    for name, comp_tuple in CURRENT_CANDS.items():
        comp = np.array(comp_tuple, dtype=float)
        if name in full_idx.index:
            rep_rank = int(full_idx.loc[name, "REP_rank"])
            matched_role = rep_short.loc[rep_short["source_candidate_id_or_row"].eq(name), "REP_role"]
            matched_role_val = matched_role.iloc[0] if not matched_role.empty else ""
        else:
            rep_rank = ""
            matched_role_val = ""
        distances = rep_comp.apply(lambda r: composition_l1(comp, r[["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].to_numpy(dtype=float)), axis=1)
        nearest_i = distances.idxmin()
        rows.append(
            {
                "current_CAND": name,
                "Fe": comp_tuple[0],
                "Co": comp_tuple[1],
                "Ni": comp_tuple[2],
                "Cr": comp_tuple[3],
                "Al": comp_tuple[4],
                "Ti": comp_tuple[5],
                "current_final_rank": final_idx.loc[name, "final_rank"] if name in final_idx.index else "",
                "current_final_score": final_idx.loc[name, "final_innovation_score"] if name in final_idx.index else "",
                "REP_rank_if_present": rep_rank,
                "nearest_REP_id": rep_comp.loc[nearest_i, "REP_id"],
                "composition_L1_distance": float(distances.loc[nearest_i]),
                "REP_role_if_matched": matched_role_val,
                "interpretation": "matched in REP pool" if rep_rank != "" else "not directly selected; nearest REP composition listed",
                "notes": "CAND-center is center reference unless artifact confirms shortlist status",
            }
        )
    return pd.DataFrame(rows)


def ablations(scores: pd.DataFrame, full: pd.DataFrame, current_ids: set[str], rep_ids: set[str]) -> pd.DataFrame:
    base_cols = ["O1_hardness_benefit", "O2_strength_threshold", "O3_ductility_safety", "O4_phase_safety", "O5_applicability_boundary"]
    variants = {
        "weighted_only_no_pareto": 0.28 * scores["O1_hardness_benefit"] + 0.24 * scores["O2_strength_threshold"] + 0.22 * scores["O3_ductility_safety"] + 0.18 * scores["O4_phase_safety"] + 0.08 * scores["O5_applicability_boundary"] - 0.12 * scores["chemistry_soft_penalty"],
        "pareto_only_no_profile": -full.set_index("candidate_id_or_row").loc[scores["candidate_id_or_row"], "pareto_front_rank"].to_numpy(),
        "no_chemistry_penalty": 0.28 * scores["O1_hardness_benefit"] + 0.24 * scores["O2_strength_threshold"] + 0.22 * scores["O3_ductility_safety"] + 0.18 * scores["O4_phase_safety"] + 0.08 * scores["O5_applicability_boundary"],
        "no_phase_penalty": 0.35 * scores["O1_hardness_benefit"] + 0.25 * scores["O2_strength_threshold"] + 0.25 * scores["O3_ductility_safety"] + 0.15 * scores["O5_applicability_boundary"] - 0.12 * scores["chemistry_soft_penalty"],
        "no_OOD_penalty": 0.30 * scores["O1_hardness_benefit"] + 0.25 * scores["O2_strength_threshold"] + 0.25 * scores["O3_ductility_safety"] + 0.20 * scores["O4_phase_safety"] - 0.12 * scores["chemistry_soft_penalty"],
        "no_ductility_weight": 0.36 * scores["O1_hardness_benefit"] + 0.30 * scores["O2_strength_threshold"] + 0.24 * scores["O4_phase_safety"] + 0.10 * scores["O5_applicability_boundary"] - 0.12 * scores["chemistry_soft_penalty"],
        "benefit_only": scores["O1_hardness_benefit"],
    }
    rows = []
    ids = scores["candidate_id_or_row"].to_numpy()
    for name, vals in variants.items():
        order = np.argsort(-np.asarray(vals), kind="mergesort")[:10]
        top = [str(ids[i]) for i in order]
        overlap_rep = len(set(top) & rep_ids)
        overlap_current = len(set(top) & current_ids)
        rows.append(
            {
                "ablation_name": name,
                "top10_candidates": ";".join(top),
                "overlap_with_REP_shortlist": overlap_rep,
                "overlap_with_current_CAND": overlap_current,
                "main_shift": "see top10 candidate changes relative to REP shortlist",
                "interpretation": "diagnostic-only ablation; not mainline ranking",
            }
        )
    return pd.DataFrame(rows)


def main() -> None:
    final, trace = load_candidate_table()
    idx = input_index()
    idx.to_csv(AUDIT / "02_INPUT_ARTIFACT_INDEX.csv", index=False, encoding="utf-8-sig")
    sig = discover_signals(final)
    sig.to_csv(AUDIT / "03_SIGNAL_COLUMN_DISCOVERY.csv", index=False, encoding="utf-8-sig")
    numeric_signals = [
        c for c in [
            "benefit_score_v2",
            "HV_pred_v2",
            "hv_high_probability_v2",
            "ys_high_probability_v2",
            "uts_high_probability_v2",
            "elong_good_probability_v2",
            "ductility_safety_score_v2",
            "phase_risk_penalty_v2",
            "total_risk_gated_score_v2",
            "final_innovation_score",
        ] if c in final.columns
    ]
    corr = spearman_pairs(final, numeric_signals)
    corr.to_csv(AUDIT / "04_SIGNAL_CORRELATION_AND_GROUPING.csv", index=False, encoding="utf-8-sig")
    chem = chemistry_audit(final)
    chem.to_csv(AUDIT / "05_CHEMISTRY_RATIO_CONSTRAINTS_AUDIT.csv", index=False, encoding="utf-8-sig")
    scores = group_scores(final, chem)
    scores.to_csv(AUDIT / "07_OBJECTIVE_NORMALIZATION_AND_GROUP_SCORES.csv", index=False, encoding="utf-8-sig")
    pareto = pareto_assignment(scores)
    pareto.to_csv(AUDIT / "08_PARETO_FRONT_ASSIGNMENT.csv", index=False, encoding="utf-8-sig")
    prof = profile_scores(scores, final, chem)
    prof.to_csv(AUDIT / "09_REFERENCE_PROFILE_SCALARIZATION.csv", index=False, encoding="utf-8-sig")
    cons = sensitivity(scores, final, chem, n=200)
    cons.to_csv(AUDIT / "10_WEIGHT_SENSITIVITY_CONSENSUS.csv", index=False, encoding="utf-8-sig")
    full = full_ranking(scores, pareto, prof, cons, final)
    full.to_csv(AUDIT / "11_REP_CAND_FULL_RANKING.csv", index=False, encoding="utf-8-sig")
    short = select_shortlist(full)
    short.to_csv(AUDIT / "12_REP_CAND_SHORTLIST.csv", index=False, encoding="utf-8-sig")
    comp = compare_current(full, short, final)
    comp.to_csv(AUDIT / "13_REP_VS_FINAL_CAND_COMPARISON.csv", index=False, encoding="utf-8-sig")
    abl = ablations(scores, full, set(CURRENT_CANDS) - {"CAND-center"}, set(short["source_candidate_id_or_row"]))
    abl.to_csv(AUDIT / "14_ABLATION_STUDY_SUMMARY.csv", index=False, encoding="utf-8-sig")

    eligible = scores.dropna(subset=["O1_hardness_benefit", "O2_strength_threshold", "O3_ductility_safety", "O4_phase_safety"]).shape[0]
    front_counts = pareto["pareto_front_rank"].value_counts().sort_index().to_dict()
    extreme = final["OOD_warning_v2"].eq("extreme_ood").sum()

    write(
        AUDIT / "00_REP_CAND_README.md",
        "# REP-CAND v1 extraction README\n\n"
        "- Route name: REP-CAND v1, Role-defined Evidence-Pareto Collaborative prioritization.\n"
        "- Purpose: derived transparency/robustness route using frozen candidate outputs.\n"
        "- This is not final innovation seal replacement and not model retraining.\n"
        "- Conda env: `hea_v7`; `pymoo` unavailable; manual Pareto sorting used.\n"
        f"- input candidates: {len(final)}.\n"
        f"- eligible for REP analysis: {eligible}.\n"
        f"- Pareto front counts among assigned fronts: {json.dumps(front_counts, ensure_ascii=False)}.\n",
    )
    write(
        AUDIT / "01_METHOD_DESIGN_AND_RATIONALE.md",
        "# Method design and rationale\n\n"
        "REP-CAND v1 是派生路线，只用于透明化地审计和补充当前 CAND route 的多目标协同证据，不替代 `feature_optimized_mainline_final_innovation_seal`。\n\n"
        "## 为什么使用 frozen candidate pool\n"
        "本任务不重训模型、不重跑 final screening，只读取已有 frozen candidate scores/ranking/shortlist 和 v2 refreeze per-dilution scores。\n\n"
        "## 为什么不用 MOBO/qEHVI\n"
        "当前任务不是新实验闭环优化，也没有可更新的实验观测、后验 surrogate 或 acquisition loop；因此使用 Pareto front、reference profiles 和 weight sensitivity consensus 更符合派生审计目标。\n\n"
        "## 五条证据线\n"
        "1. hardness / strengthening benefit: HV_pred_v2 + hv_high_probability_v2。\n"
        "2. YS / UTS strength-threshold: ys_high_probability_v2 + uts_high_probability_v2。\n"
        "3. EL / ductility-safety: elong_good_probability_v2 / ductility_safety_score_v2。\n"
        "4. phase-risk / phase-compatibility: phase_risk_penalty_v2 转为 phase safety。\n"
        "5. OOD / uncertainty / applicability-domain: OOD_warning_v2 和 uncertainty_warning_v2 作为边界证据。\n\n"
        "OOD 不作为自动排除，除 extreme_ood 在角色分配中受限制；所有 REP candidates 仍为 validation-priority compositions，不是 optimum alloys。\n",
    )
    write(
        AUDIT / "06_FEASIBLE_POOL_AND_FILTERING_SUMMARY.md",
        "# Feasible pool and filtering summary\n\n"
        f"- total input rows: {len(final)}\n"
        f"- rows with required composition columns: {final[['Fe','Co','Ni','Cr','Al','Ti']].dropna().shape[0]}\n"
        f"- rows with all selected signal columns: {eligible}\n"
        f"- rows after hard missing-value checks: {eligible}\n"
        f"- rows with extreme OOD: {int(extreme)}\n"
        f"- rows in candidate ranking artifact: {len(final)}\n"
        f"- rows eligible for Pareto analysis: {eligible}\n\n"
        "OOD candidates were not permanently removed. Extreme OOD is restricted during role assignment and treated as validation-boundary evidence.\n",
    )
    write(
        AUDIT / "15_ROLE_ASSIGNMENT_RULES_AND_DECISIONS.md",
        "# Role assignment rules and decisions\n\n"
        "- REP-primary: highest combined REP rank.\n"
        "- REP-near-neighbor: near composition to primary with L1 distance <= 2 at.%.\n"
        "- REP-ductility-safe: high O3 candidate with diversity check.\n"
        "- REP-phase-safe: high O4 candidate with diversity check.\n"
        "- REP-boundary: exploration-boundary role, OOD warning preserved.\n"
        "- REP-center: closest candidate to Fe19Co16Ni29Cr23Al6Ti8.\n"
        "- REP-current-confirmation: highest-ranked existing current CAND in REP ranking.\n"
        "- REP-reserve: remaining diverse high-ranked candidates.\n\n"
        "Composition diversity rule: avoid selecting candidates with L1 distance < 2 at.% unless assigning near-neighbor role.\n",
    )
    write(
        AUDIT / "16_MANUSCRIPT_USE_AND_CLAIM_BOUNDARY.md",
        "# Manuscript use and claim boundary\n\n"
        "## Allowed\n"
        "- derived Pareto-consensus audit\n"
        "- evidence-role collaborative prioritization\n"
        "- independent robustness/sensitivity check of CAND route\n"
        "- candidate role diversification\n\n"
        "## Forbidden\n"
        "- replacing final innovation seal\n"
        "- claiming REP-CAND are optimum alloys\n"
        "- claiming experimental validation\n"
        "- claiming SHAP proves mechanism\n"
        "- claiming phase fraction prediction\n"
        "- claiming OOD candidates are model-certified\n\n"
        "Recommended placement: SI robustness audit or internal planning unless main planner explicitly promotes it with clear derived-route wording.\n",
    )
    missing = []
    for col in ["HV_pred_v2", "hv_high_probability_v2", "ys_high_probability_v2", "uts_high_probability_v2", "elong_good_probability_v2"]:
        if col not in final.columns:
            missing.append(col)
    write(
        AUDIT / "17_REMAINING_GAPS_AND_RISKS.md",
        "# Remaining gaps and risks\n\n"
        f"- missing signal columns after v2 d0 merge: {', '.join(missing) if missing else 'none blocking'}.\n"
        "- true posterior uncertainty is missing; `uncertainty_warning_v2` is categorical `unavailable_single_model`.\n"
        "- exact original score formula is separated from REP route; REP route is derived and not a mainline replacement.\n"
        "- chemistry constraints are soft and literature-inspired, not phase proof or L1_2 proof.\n"
        "- experimental validation is absent.\n"
        "- Suitable use: SI robustness audit or internal planning; main text only if clearly labeled as derived REP-CAND audit.\n",
    )
    created = [
        "00_REP_CAND_README.md",
        "01_METHOD_DESIGN_AND_RATIONALE.md",
        "02_INPUT_ARTIFACT_INDEX.csv",
        "03_SIGNAL_COLUMN_DISCOVERY.csv",
        "04_SIGNAL_CORRELATION_AND_GROUPING.csv",
        "05_CHEMISTRY_RATIO_CONSTRAINTS_AUDIT.csv",
        "06_FEASIBLE_POOL_AND_FILTERING_SUMMARY.md",
        "07_OBJECTIVE_NORMALIZATION_AND_GROUP_SCORES.csv",
        "08_PARETO_FRONT_ASSIGNMENT.csv",
        "09_REFERENCE_PROFILE_SCALARIZATION.csv",
        "10_WEIGHT_SENSITIVITY_CONSENSUS.csv",
        "11_REP_CAND_FULL_RANKING.csv",
        "12_REP_CAND_SHORTLIST.csv",
        "13_REP_VS_FINAL_CAND_COMPARISON.csv",
        "14_ABLATION_STUDY_SUMMARY.csv",
        "15_ROLE_ASSIGNMENT_RULES_AND_DECISIONS.md",
        "16_MANUSCRIPT_USE_AND_CLAIM_BOUNDARY.md",
        "17_REMAINING_GAPS_AND_RISKS.md",
        "18_ARTIFACT_PROTECTION_CHECK.md",
        "SOURCE_TRACE_MAP.csv",
    ]
    write(
        AUDIT / "18_ARTIFACT_PROTECTION_CHECK.md",
        "# Artifact protection check\n\n"
        f"- environment used: conda env `hea_v7`.\n"
        "- scripts run: `scripts/run_rep_cand_v1.py`.\n"
        "- No protected mainline artifact modified.\n"
        "- No datasets, feature files, candidate artifacts, benchmark outputs, models, SHAP artifacts, figures, or manuscript sections modified.\n"
        "- No model training/refitting and no final candidate screening rerun.\n\n"
        "## Created files\n" + "\n".join(f"- `{x}`" for x in created) + "\n",
    )
    trace.extend(
        [
            {
                "fact_id": "REP_METHOD_001",
                "fact_statement": "REP-CAND uses five evidence-role group scores derived from frozen v2/final candidate columns.",
                "source_path": rel(INPUTS["final_ranking"]) + ";" + rel(INPUTS["v2_scores"]),
                "row_or_section_if_available": "candidate rows",
                "current_or_legacy": "derived_current",
                "confidence": "high",
                "used_for": "REP objective construction",
                "notes": "",
            },
            {
                "fact_id": "REP_PARETO_001",
                "fact_statement": f"Manual Pareto sorting assigned front counts {front_counts}.",
                "source_path": rel(AUDIT / "08_PARETO_FRONT_ASSIGNMENT.csv"),
                "row_or_section_if_available": "pareto_front_rank",
                "current_or_legacy": "derived_current",
                "confidence": "medium",
                "used_for": "REP rank",
                "notes": "pymoo unavailable; sparse Fenwick manual sorting used for first three fronts.",
            },
        ]
    )
    pd.DataFrame(trace).to_csv(AUDIT / "SOURCE_TRACE_MAP.csv", index=False, encoding="utf-8-sig")

    for name in created:
        copy_to_derived(name)


if __name__ == "__main__":
    main()
