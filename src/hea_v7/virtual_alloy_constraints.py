from __future__ import annotations

from itertools import product
from math import log
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from hea_v7.candidate_space import b2_hint, l12_hint, laves_hint, safe_ratio
from hea_v7.contracts import CONFIGS, REPORTS, load_yaml
from hea_v7.element_props import element_property_table


POWDER_ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]
EFFECTIVE_ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti", "Si", "Mg"]
R_GAS = 8.314462618


def load_virtual_constraints(path: Path = CONFIGS / "virtual_alloy_constraints.yaml") -> dict[str, Any]:
    return load_yaml(path)


def generate_virtual_alloy_pool(cfg: dict[str, Any] | None = None) -> pd.DataFrame:
    cfg = cfg or load_virtual_constraints()
    rows = []
    rows.extend(generate_pool_c(cfg))
    rows.extend(generate_pool_a(cfg))
    rows.extend(generate_pool_b(cfg))
    df = pd.DataFrame(rows)
    df = df.drop_duplicates(subset=POWDER_ELEMENTS, keep="first").reset_index(drop=True)
    df = assign_virtual_ids(df)
    return df


def generate_pool_a(cfg: dict[str, Any]) -> list[dict[str, Any]]:
    pool = cfg["pools"]["A_mechanism_centered_low_risk"]
    return generate_pool_rows("A", "mechanism_centered_low_risk", pool["composition"], cfg, pool)


def generate_pool_b(cfg: dict[str, Any]) -> list[dict[str, Any]]:
    pool = cfg["pools"]["B_high_hardness_boundary"]
    return generate_pool_rows("B", "high_hardness_boundary", pool["composition"], cfg, pool)


def generate_pool_c(cfg: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for base in cfg["pools"]["C_baselines"]["baselines"]:
        rows.append(build_row(base["virtual_candidate_id"], "C", base["role_hint"], base["composition"], cfg, True))
    return rows


def generate_pool_rows(pool_key: str, role_hint: str, comp_ranges: dict[str, list[int]], cfg: dict[str, Any], pool_cfg: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    step = int(cfg["step_at_percent"])
    ranges = [range(comp_ranges[el][0], comp_ranges[el][1] + 1, step) for el in POWDER_ELEMENTS]
    for values in product(*ranges):
        comp = dict(zip(POWDER_ELEMENTS, values, strict=True))
        if sum(comp.values()) != 100:
            continue
        if pool_key == "A" and not pool_a_pass(comp, pool_cfg):
            continue
        if pool_key == "B" and not pool_b_pass(comp, pool_cfg):
            continue
        row = build_row("", pool_key, role_hint, comp, cfg, False)
        if pool_key == "A" and not descriptor_hard_pass(row, pool_cfg):
            continue
        rows.append(row)
    return rows


def pool_a_pass(comp: dict[str, float], pool_cfg: dict[str, Any]) -> bool:
    ratios = pool_cfg["hard_ratios"]
    al_ti = comp["Al"] + comp["Ti"]
    return (
        ratios["Al_plus_Ti"][0] <= al_ti <= ratios["Al_plus_Ti"][1]
        and ratios["Al_over_Ti"][0] <= safe_ratio(comp["Al"], comp["Ti"]) <= ratios["Al_over_Ti"][1]
        and ratios["Ni_over_AlTi"][0] <= safe_ratio(comp["Ni"], al_ti) <= ratios["Ni_over_AlTi"][1]
        and ratios["FeCoNiCr_sum"][0] <= comp["Fe"] + comp["Co"] + comp["Ni"] + comp["Cr"] <= ratios["FeCoNiCr_sum"][1]
        and comp["Ti"] <= ratios["Ti_max"]
        and comp["Cr"] <= ratios["Cr_max"]
    )


def pool_b_pass(comp: dict[str, float], pool_cfg: dict[str, Any]) -> bool:
    bounds = pool_cfg["boundary"]
    al_ti = comp["Al"] + comp["Ti"]
    return (
        bounds["Al_plus_Ti"][0] <= al_ti <= bounds["Al_plus_Ti"][1]
        and bounds["Al_over_Ti"][0] <= safe_ratio(comp["Al"], comp["Ti"]) <= bounds["Al_over_Ti"][1]
        and bounds["Ni_over_AlTi"][0] <= safe_ratio(comp["Ni"], al_ti) <= bounds["Ni_over_AlTi"][1]
        and comp["Ti"] <= bounds["Ti_max"]
        and comp["Cr"] <= bounds["Cr_max"]
    )


def build_row(candidate_id: str, pool: str, role_hint: str, comp: dict[str, float], cfg: dict[str, Any], baseline: bool) -> dict[str, Any]:
    al_ti = comp["Al"] + comp["Ti"]
    al_over_ti = safe_ratio(comp["Al"], comp["Ti"])
    ni_over_alti = safe_ratio(comp["Ni"], al_ti)
    feconicr = comp["Fe"] + comp["Co"] + comp["Ni"] + comp["Cr"]
    descriptors = composition_descriptors(comp)
    flags = abnormal_flags(comp, pool)
    eligible = eligible_roles(pool, comp, flags, baseline)
    return {
        "virtual_candidate_id": candidate_id,
        "virtual_pool": pool,
        "role_hint": role_hint,
        **{el: float(comp.get(el, 0.0)) for el in POWDER_ELEMENTS},
        "Al_plus_Ti": float(al_ti),
        "Al_over_Ti": float(al_over_ti),
        "Ni_over_AlTi": float(ni_over_alti),
        "FeCoNiCr_sum": float(feconicr),
        **descriptors,
        "L12_readiness_hint": l12_hint(comp),
        "B2_risk_hint": b2_hint(comp),
        "Laves_risk_hint": laves_hint(comp),
        "abnormal_ratio_flags": ";".join(flags),
        "virtual_pool_label": pool,
        "eligible_roles": eligible,
        "baseline_flag": bool(baseline),
    }


def composition_descriptors(comp: dict[str, float]) -> dict[str, float]:
    props = element_property_table()
    fractions = {el: comp.get(el, 0.0) / 100.0 for el in POWDER_ELEMENTS if comp.get(el, 0.0) > 0}
    vec = sum(fractions[el] * float(props.loc[el, "valence_electrons"]) for el in fractions)
    radii = {el: float(props.loc[el, "atomic_radius"]) for el in fractions}
    r_mean = sum(fractions[el] * radii[el] for el in fractions)
    delta = 100.0 * np.sqrt(sum(fractions[el] * (1.0 - radii[el] / r_mean) ** 2 for el in fractions)) if r_mean else np.nan
    entropy = -sum(c * log(c) for c in fractions.values() if c > 0)
    return {
        "VEC": float(vec),
        "atomic_size_mismatch_delta": float(delta),
        "ideal_configurational_entropy_R_units": float(entropy),
    }


def descriptor_hard_pass(row: dict[str, Any], pool_cfg: dict[str, Any]) -> bool:
    desc = pool_cfg["descriptors"]
    return float(row["atomic_size_mismatch_delta"]) <= float(desc["atomic_size_mismatch_delta_hard_max"])


def abnormal_flags(comp: dict[str, float], pool: str) -> list[str]:
    flags = []
    al_over_ti = safe_ratio(comp["Al"], comp["Ti"])
    if comp["Ti"] >= 7:
        flags.append("high_Ti_boundary")
    if comp["Cr"] >= 23:
        flags.append("high_Cr_boundary")
    if al_over_ti <= 0.8:
        flags.append("low_Al_over_Ti_boundary")
    if comp["Al"] + comp["Ti"] >= 12:
        flags.append("high_AlTi_boundary")
    if pool == "B":
        flags.append("pool_B_high_risk_boundary")
    if comp["Ti"] >= 7 and comp["Cr"] >= 23:
        flags.append("Ti_Cr_joint_boundary")
    return flags


def eligible_roles(pool: str, comp: dict[str, float], flags: list[str], baseline: bool) -> str:
    if baseline:
        return "C0"
    low_risk_ok = pool == "A" and comp["Ti"] <= 6 and comp["Cr"] <= 22 and safe_ratio(comp["Al"], comp["Ti"]) >= 0.8
    roles = []
    if low_risk_ok:
        roles.extend(["C1", "C3", "R1"])
    if pool == "B":
        roles.append("C2")
    return ";".join(roles)


def assign_virtual_ids(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for idx, row in out.iterrows():
        if str(row["virtual_candidate_id"]):
            continue
        prefix = "VA" if row["virtual_pool"] == "A" else "VB"
        out.at[idx, "virtual_candidate_id"] = f"{prefix}_{idx + 1:05d}"
    return out


def write_virtual_pool() -> pd.DataFrame:
    for path in [
        Path("outputs") / "virtual_alloy_screen",
        Path("outputs") / "virtual_alloy_screen" / "predictions",
        Path("outputs") / "virtual_alloy_screen" / "reports",
    ]:
        path.mkdir(parents=True, exist_ok=True)
    cfg = load_virtual_constraints()
    pool = generate_virtual_alloy_pool(cfg)
    pool.to_csv(REPORTS / "virtual_alloy_pool.csv", index=False)
    write_constraint_card(pool, cfg)
    write_descriptor_audit(pool)
    return pool


def write_constraint_card(pool: pd.DataFrame, cfg: dict[str, Any]) -> None:
    thermo = load_yaml(CONFIGS / "thermo_binary_enthalpy.yaml")
    enthalpy_deferred = not bool(thermo.get("values"))
    lines = [
        "# Virtual alloy constraint card",
        "",
        "- These constraints are literature-informed and project-specific design filters, not universal thermodynamic laws.",
        f"- Pool A candidates: {int(pool['virtual_pool'].eq('A').sum())}.",
        f"- Pool B candidates: {int(pool['virtual_pool'].eq('B').sum())}.",
        f"- Pool C baselines: {int(pool['virtual_pool'].eq('C').sum())}.",
        f"- ΔH_mix and Ω deferred: {'yes' if enthalpy_deferred else 'no'}.",
        "- L12_readiness_hint is not L12 precipitation evidence.",
        "- Pool B candidates are high-risk boundary candidates only.",
        "- Previous S7/S7.1 strict-gate and triage reports are preserved.",
    ]
    (REPORTS / "virtual_alloy_constraint_card.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_descriptor_audit(pool: pd.DataFrame) -> None:
    rows = []
    for col in ["VEC", "atomic_size_mismatch_delta", "ideal_configurational_entropy_R_units"]:
        rows.append(
            {
                "descriptor": col,
                "computed": bool(pool[col].notna().all()),
                "non_null_count": int(pool[col].notna().sum()),
                "min": float(pool[col].min()),
                "median": float(pool[col].median()),
                "max": float(pool[col].max()),
            }
        )
    rows.extend(
        [
            {"descriptor": "delta_h_mix", "computed": False, "non_null_count": 0, "min": np.nan, "median": np.nan, "max": np.nan},
            {"descriptor": "omega_parameter", "computed": False, "non_null_count": 0, "min": np.nan, "median": np.nan, "max": np.nan},
        ]
    )
    pd.DataFrame(rows).to_csv(REPORTS / "virtual_alloy_descriptor_audit.csv", index=False)
