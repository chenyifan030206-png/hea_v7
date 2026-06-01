from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from hea_v7.contracts import CONFIGS, REPORTS, load_yaml
from hea_v7.element_props import element_property_table
from hea_v7.io import write_markdown


R_GAS = 8.314462618


def load_binary_enthalpy_table(path: Path | None = None) -> dict[frozenset[str], float]:
    cfg_path = path or (CONFIGS / "thermo_binary_enthalpy.yaml")
    raw = load_yaml(cfg_path)
    table: dict[frozenset[str], float] = {}
    for key, value in (raw.get("values") or {}).items():
        left, right = [part.strip() for part in str(key).split("-", maxsplit=1)]
        table[frozenset({left, right})] = float(value)
    return table


def binary_enthalpy_config(path: Path | None = None) -> dict[str, Any]:
    return load_yaml(path or (CONFIGS / "thermo_binary_enthalpy.yaml"))


def composition_entropy(comp: pd.DataFrame) -> np.ndarray:
    values = comp.to_numpy(dtype=float)
    log_values = np.zeros_like(values)
    np.log(values, out=log_values, where=values > 0)
    return -np.sum(np.where(values > 0, values * log_values, 0.0), axis=1)


def weighted_melting_point(comp: pd.DataFrame) -> np.ndarray:
    props = element_property_table()
    values = np.array(
        [props.loc[element, "melting_point_K"] if element in props.index else np.nan for element in comp.columns],
        dtype=float,
    )
    weights = comp.to_numpy(dtype=float)
    available = np.isfinite(values)
    masked_weights = np.where(available, weights, 0.0)
    denom = masked_weights.sum(axis=1)
    return np.divide(
        masked_weights @ np.nan_to_num(values, nan=0.0),
        denom,
        out=np.full(len(comp), np.nan),
        where=denom > 0,
    )


def thermo_descriptors(comp: pd.DataFrame, enthalpy_table: dict[frozenset[str], float] | None = None) -> pd.DataFrame:
    table = enthalpy_table if enthalpy_table is not None else load_binary_enthalpy_table()
    entropy_r = composition_entropy(comp)
    entropy_j = entropy_r * R_GAS
    tm_weighted = weighted_melting_point(comp)

    rows: list[dict[str, float]] = []
    for _, row in comp.iterrows():
        fractions = {element: float(value) for element, value in row.items() if float(value) > 0}
        pair_rows = pair_contributions(fractions, table)
        total_pairs = len(pair_rows)
        available_pairs = [pair for pair in pair_rows if pair["available"]]
        missing_pairs = total_pairs - len(available_pairs)
        total_weight = sum(pair["weight"] for pair in pair_rows)
        available_weight = sum(pair["weight"] for pair in available_pairs)
        partial = sum(pair["contribution"] for pair in available_pairs) if available_pairs else np.nan
        strict = partial if total_pairs > 0 and missing_pairs == 0 else np.nan
        coverage = available_weight / total_weight if total_weight > 0 else np.nan
        rows.append(
            {
                "delta_h_mix_kj_mol_strict": strict,
                "delta_h_mix_partial_kj_mol": partial,
                "delta_h_mix_pair_coverage": coverage,
                "delta_h_mix_missing_pair_count": missing_pairs,
                "delta_h_mix_available_pair_count": len(available_pairs),
                "delta_h_mix_total_pair_count": total_pairs,
                "delta_h_mix_missing_flag": int(pd.isna(strict)),
            }
        )

    out = pd.DataFrame(rows)
    out["ideal_configurational_entropy_R_units"] = entropy_r
    out["ideal_configurational_entropy_J_molK"] = entropy_j
    out["omega_parameter_strict"] = omega(tm_weighted, entropy_j, out["delta_h_mix_kj_mol_strict"])
    out["omega_partial_parameter"] = omega(tm_weighted, entropy_j, out["delta_h_mix_partial_kj_mol"])
    out["omega_missing_flag"] = out["omega_parameter_strict"].isna().astype(int)
    out["delta_h_mix_kj_mol"] = out["delta_h_mix_kj_mol_strict"]
    out["omega_parameter"] = out["omega_parameter_strict"]
    return out[
        [
            "ideal_configurational_entropy_R_units",
            "ideal_configurational_entropy_J_molK",
            "delta_h_mix_kj_mol",
            "delta_h_mix_kj_mol_strict",
            "delta_h_mix_partial_kj_mol",
            "delta_h_mix_pair_coverage",
            "delta_h_mix_missing_pair_count",
            "delta_h_mix_available_pair_count",
            "delta_h_mix_total_pair_count",
            "delta_h_mix_missing_flag",
            "omega_parameter",
            "omega_parameter_strict",
            "omega_partial_parameter",
            "omega_missing_flag",
        ]
    ]


def pair_contributions(
    fractions: dict[str, float], table: dict[frozenset[str], float]
) -> list[dict[str, Any]]:
    rows = []
    for left, right in combinations(sorted(fractions), 2):
        key = frozenset({left, right})
        weight = 4.0 * fractions[left] * fractions[right]
        if key in table:
            rows.append(
                {
                    "pair": tuple(sorted(key)),
                    "weight": weight,
                    "available": True,
                    "contribution": weight * table[key],
                }
            )
        else:
            rows.append({"pair": (left, right), "weight": weight, "available": False, "contribution": np.nan})
    return rows


def omega(tm_weighted: np.ndarray, entropy_j: np.ndarray, delta_h_kj: pd.Series) -> np.ndarray:
    delta_h_j = pd.to_numeric(delta_h_kj, errors="coerce").to_numpy(dtype=float) * 1000.0
    denom = np.abs(delta_h_j)
    return np.divide(
        tm_weighted * entropy_j,
        denom,
        out=np.full(len(delta_h_j), np.nan),
        where=np.isfinite(denom) & (denom != 0),
    )


def missing_pair_profile(comp: pd.DataFrame, table: dict[frozenset[str], float] | None = None) -> pd.DataFrame:
    values = table if table is not None else load_binary_enthalpy_table()
    counter: Counter[str] = Counter()
    weighted = defaultdict(float)
    for _, row in comp.iterrows():
        fractions = {element: float(value) for element, value in row.items() if float(value) > 0}
        for pair in pair_contributions(fractions, values):
            if not pair["available"]:
                name = "-".join(pair["pair"])
                counter[name] += 1
                weighted[name] += float(pair["weight"])
    return pd.DataFrame(
        [
            {"pair": pair, "row_frequency": counter[pair], "weighted_pair_contribution": weighted[pair]}
            for pair in counter
        ]
    ).sort_values(["row_frequency", "weighted_pair_contribution"], ascending=False)


def write_thermo_coverage_report(
    coverage: pd.DataFrame,
    missing_pairs: pd.DataFrame,
    elements_in_releases: list[str],
) -> None:
    cfg = binary_enthalpy_config()
    table = load_binary_enthalpy_table()
    table_elements = sorted({element for pair in table for element in pair})
    if not table_elements:
        table_elements = sorted(set(cfg.get("elements", {}).get("tier_1_target_dilution", [])) | set(cfg.get("elements", {}).get("tier_2_common_hea_mpea", [])))
    lines = [
        f"- Elements declared in table scope: {len(table_elements)}",
        f"- Binary pairs available: {len(table)}",
        f"- Elements covered: {', '.join(table_elements) if table_elements else 'none'}",
        f"- Elements found in local releases: {', '.join(elements_in_releases)}",
        "",
        "Coverage per task:",
    ]
    for row in coverage.itertuples(index=False):
        lines.append(
            f"- {row.task}: strict ΔH={row.delta_h_mix_strict_coverage:.3f}, partial ΔH={row.delta_h_mix_partial_coverage:.3f}, strict omega={row.omega_strict_coverage:.3f}, partial omega={row.omega_partial_coverage:.3f}"
        )
    lines.append("")
    lines.append("Top missing pairs by row frequency / weighted pair contribution:")
    if missing_pairs.empty:
        lines.append("- none")
    else:
        for row in missing_pairs.head(20).itertuples(index=False):
            lines.append(
                f"- {row.pair}: rows={row.row_frequency}, weighted_pair_contribution={row.weighted_pair_contribution:.6g}"
            )
    lines.extend(
        [
            "",
            "Unknown pair enthalpies were not filled with zero.",
            "Strict thermodynamic descriptors are not overwritten by partial estimates.",
        ]
    )
    write_markdown(REPORTS / "thermo_binary_enthalpy_coverage.md", "Thermo binary enthalpy coverage", lines)
