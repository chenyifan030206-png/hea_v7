from __future__ import annotations

from typing import Any

import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.dft_prior_sources import DFT_DATA, DFT_REPORTS, load_query_plan


def build_competing_phase_outputs() -> dict[str, pd.DataFrame]:
    entries = load_available_entries()
    competing = build_competing_phase_table(entries)
    candidate = build_candidate_risk_matrix(competing)
    agreement = build_database_agreement_audit(entries)
    competing.to_csv(DFT_REPORTS / "dft_prior_competing_phase_table.csv", index=False)
    candidate.to_csv(DFT_REPORTS / "dft_prior_candidate_risk_matrix.csv", index=False)
    agreement.to_csv(DFT_REPORTS / "dft_database_agreement_audit.csv", index=False)
    return {"entries": entries, "competing": competing, "candidate": candidate, "agreement": agreement}


def load_available_entries() -> pd.DataFrame:
    frames = []
    for name in ["oqmd_normalized_entries.csv", "mp_normalized_entries.csv", "aflow_normalized_entries.csv"]:
        path = DFT_DATA / name
        if path.exists():
            frame = pd.read_csv(path)
            if not frame.empty:
                frames.append(frame)
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)


def build_competing_phase_table(entries: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "risk_category",
        "formula_or_system",
        "representative_entry",
        "source",
        "formation_energy",
        "energy_above_hull",
        "stability_category",
        "prototype",
        "spacegroup",
        "ntypes",
        "evidence_strength",
        "risk_interpretation",
        "candidate_relevance",
        "claim_boundary",
        "notes",
    ]
    if entries.empty:
        return pd.DataFrame(columns=columns)
    rows = []
    for (category, formula), group in entries.groupby(["category", "formula_or_system"], dropna=False):
        selected = select_representative(group)
        hull = to_float(selected.get("energy_above_hull_or_stability"))
        rows.append(
            {
                "risk_category": category,
                "formula_or_system": formula,
                "representative_entry": selected.get("entry_name", ""),
                "source": selected.get("source", ""),
                "formation_energy": selected.get("formation_energy_per_atom_or_delta_e", ""),
                "energy_above_hull": selected.get("energy_above_hull_or_stability", ""),
                "stability_category": stability_category(hull),
                "prototype": selected.get("prototype", ""),
                "spacegroup": selected.get("spacegroup", ""),
                "ntypes": selected.get("ntypes", ""),
                "evidence_strength": "database_prior_single_source" if group["source"].nunique() == 1 else "database_prior_multi_source",
                "risk_interpretation": interpretation_for_category(str(category), hull),
                "candidate_relevance": relevance_for_category(str(category)),
                "claim_boundary": "prior-only; not an experimental label, phase fraction, coating validation, or L12 proof",
                "notes": "heuristic stability category from available database fields",
            }
        )
    return pd.DataFrame(rows, columns=columns)


def build_candidate_risk_matrix(competing: pd.DataFrame) -> pd.DataFrame:
    plan = load_query_plan()
    rows = []
    has_b2 = has_near_stable(competing, ["B2", "ordered_intermetallic"])
    has_laves = has_near_stable(competing, ["Laves", "AB2"])
    has_cr = has_near_stable(competing, ["Cr_rich", "Sigma"])
    has_silicide = has_near_stable(competing, ["silicide", "substrate_dilution"])
    has_mgsi = has_formula_near_stable(competing, ["Mg2Si"])
    for role, cfg in plan["candidates"].items():
        comp = cfg["composition_at_percent"]
        al = float(comp["Al"])
        ti = float(comp["Ti"])
        ni = float(comp["Ni"])
        cr = float(comp["Cr"])
        alti = al + ti
        al_over_ti = al / ti if ti else float("inf")
        ni_over = ni / alti if alti else float("inf")
        b2 = composition_weighted_risk(has_b2, alti >= 12 or ti >= 7)
        laves = composition_weighted_risk(has_laves, ti >= 7 or cr >= 23)
        sigma = composition_weighted_risk(has_cr, cr >= 23)
        silicide = composition_weighted_risk(has_silicide, ti >= 6)
        mgsi = "dilution_prior_present_all_candidates" if has_mgsi else "moderate_or_unresolved"
        l12 = "readiness_prior_only" if 8 <= alti <= 12 and 1.0 <= al_over_ti <= 2.5 and 2.5 <= ni_over <= 4.8 else "weak_or_outside_window"
        overall = overall_risk([b2, laves, sigma, silicide, mgsi], role)
        rows.append(
            {
                "candidate_role": role,
                "candidate_id": cfg["candidate_id"],
                "composition": " ".join(f"{el}{comp[el]}" for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]),
                "Al_plus_Ti": alti,
                "Al_over_Ti": al_over_ti,
                "Ni_over_AlTi": ni_over,
                "Cr_level": cr,
                "Ti_level": ti,
                "L12_readiness_prior": l12,
                "B2_intermetallic_prior": b2,
                "Laves_AB2_prior": laves,
                "Sigma_Cr_rich_prior": sigma,
                "silicide_dilution_prior": silicide,
                "Mg_Si_dilution_prior": mgsi,
                "overall_dft_prior_risk_level": overall,
                "supports_current_priority_flag": "yes" if role in {"C0", "C1", "C3", "R1"} and overall != "high" else "mixed",
                "supports_C2_boundary_warning_flag": "yes" if role == "C2" and overall == "high" else "not_applicable" if role != "C2" else "mixed",
                "caveat": "DFT database prior only; not coating validation, phase fraction, or L12 precipitation proof",
            }
        )
    return pd.DataFrame(rows)


def build_database_agreement_audit(entries: pd.DataFrame) -> pd.DataFrame:
    columns = ["formula_or_system", "sources_present", "source_count", "agreement_status", "hull_data_missing", "notes"]
    if entries.empty:
        return pd.DataFrame([{"formula_or_system": "all", "sources_present": "none", "source_count": 0, "agreement_status": "no_database_records", "hull_data_missing": "yes", "notes": "network/API sources unavailable or no records returned"}], columns=columns)
    rows = []
    for formula, group in entries.groupby("formula_or_system", dropna=False):
        hull_missing = group["energy_above_hull_or_stability"].isna().all() or group["energy_above_hull_or_stability"].astype(str).str.len().eq(0).all()
        rows.append(
            {
                "formula_or_system": formula,
                "sources_present": ";".join(sorted(group["source"].dropna().astype(str).unique())),
                "source_count": group["source"].nunique(),
                "agreement_status": "single_source_only" if group["source"].nunique() == 1 else "multi_source_available",
                "hull_data_missing": "yes" if hull_missing else "no",
                "notes": "database prior agreement audit; values are not experimental labels",
            }
        )
    return pd.DataFrame(rows, columns=columns)


def select_representative(group: pd.DataFrame) -> pd.Series:
    temp = group.copy()
    temp["_hull"] = temp["energy_above_hull_or_stability"].map(to_float)
    temp["_form"] = temp["formation_energy_per_atom_or_delta_e"].map(to_float)
    temp["_sort"] = temp["_hull"].fillna(temp["_form"]).fillna(999.0)
    return temp.sort_values("_sort").iloc[0]


def stability_category(value: float | None) -> str:
    if value is None:
        return "unstable_or_unknown"
    if value <= 0.025:
        return "stable_or_near_stable"
    if value <= 0.100:
        return "metastable_low"
    if value <= 0.200:
        return "metastable_high"
    return "unstable_or_unknown"


def interpretation_for_category(category: str, hull: float | None) -> str:
    status = stability_category(hull)
    if "L12" in category:
        return f"{status} L12-readiness analog prior only; not L12 proof"
    if "B2" in category or "ordered" in category:
        return f"{status} ordered intermetallic/B2 risk prior"
    if "Laves" in category or "AB2" in category:
        return f"{status} Laves/AB2 intermetallic risk prior"
    if "substrate" in category or "Si" in category:
        return f"{status} dilution-induced silicide/Mg-Si competing-phase prior"
    return f"{status} competing-phase prior"


def relevance_for_category(category: str) -> str:
    if "substrate" in category or "Si" in category:
        return "AlSi10Mg dilution risk for all candidates"
    if "Cr" in category or "Laves" in category or "B2" in category:
        return "especially relevant to C2 high Ti/Cr boundary and high Al/Ti cases"
    return "general FeCoNiCrAlTi competing-phase context"


def has_near_stable(table: pd.DataFrame, tokens: list[str]) -> bool:
    if table.empty:
        return False
    mask = table["risk_category"].astype(str).str.contains("|".join(tokens), case=False, regex=True)
    return table[mask]["stability_category"].isin(["stable_or_near_stable", "metastable_low"]).any()


def has_formula_near_stable(table: pd.DataFrame, formulas: list[str]) -> bool:
    if table.empty:
        return False
    return table[table["formula_or_system"].isin(formulas)]["stability_category"].isin(["stable_or_near_stable", "metastable_low"]).any()


def composition_weighted_risk(database_prior_present: bool, composition_trigger: bool) -> str:
    if database_prior_present and composition_trigger:
        return "elevated"
    if database_prior_present:
        return "database_prior_present_composition_moderate"
    return "moderate_or_unresolved"


def overall_risk(risks: list[str], role: str) -> str:
    elevated = sum(r == "elevated" for r in risks)
    if role == "C2" or elevated >= 3:
        return "high"
    if elevated >= 1:
        return "moderate"
    return "unresolved_prior_only"


def to_float(value: Any) -> float | None:
    try:
        if value == "" or pd.isna(value):
            return None
        return abs(float(value))
    except Exception:
        return None
