from __future__ import annotations

import json
from datetime import datetime
from math import log
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from hea_v7.contracts import DATA, REPORTS, load_yaml
from hea_v7.element_props import PROPERTIES, element_property_table, known_elements
from hea_v7.io import write_markdown
from hea_v7.thermo import (
    load_binary_enthalpy_table,
    missing_pair_profile,
    thermo_descriptors,
    write_thermo_coverage_report,
)


TASK_RELEASES = {
    "performance_hv_regression": DATA / "releases" / "performance_hv_regression.csv",
    "performance_hv_high_cls": DATA / "releases" / "performance_hv_high_cls.csv",
    "performance_ys_high_cls": DATA / "releases" / "performance_ys_high_cls.csv",
    "performance_uts_high_cls": DATA / "releases" / "performance_uts_high_cls.csv",
    "performance_elong_good_cls": DATA / "releases" / "performance_elong_good_cls.csv",
    "phase_risk_internal": DATA / "releases" / "phase_risk_internal.csv",
}

FEATURE_SETS = [
    "X_comp",
    "X_phys_basic",
    "X_thermo_heuristic",
    "X_feconicralti_mechanism",
    "X_processing_context",
]

FORBIDDEN_CHECKED = [
    "target",
    "label",
    "class",
    "y_true",
    "y_pred",
    "prediction",
    "score",
    "metric",
    "HV",
    "hardness",
    "YS",
    "yield",
    "UTS",
    "tensile",
    "elongation",
    "phase labels",
    "source metadata",
    "formula text",
    "phase text",
    "split columns",
]

SOURCE_RELEASE_FREEZE_NAME = "release_v7_data_2026_pre_model"
R_GAS = 8.314462618


def build_all_feature_banks() -> dict[str, Any]:
    cfg = load_yaml(Path("configs") / "feature_sets.yaml")
    feature_root = DATA / "features"
    feature_root.mkdir(parents=True, exist_ok=True)
    all_elements = elements_found_in_releases()
    summaries: dict[str, dict[str, Any]] = {}
    for task, release_path in TASK_RELEASES.items():
        release = pd.read_csv(release_path)
        task_dir = feature_root / task
        task_dir.mkdir(parents=True, exist_ok=True)
        built = build_task_features(task, release_path, release, all_elements, cfg, task_dir)
        summaries[task] = built
    write_feature_card()
    write_local_profiles(summaries, all_elements)
    return {"tasks": summaries, "elements": all_elements}


def build_task_features(
    task: str,
    release_path: Path,
    release: pd.DataFrame,
    all_elements: list[str],
    cfg: dict[str, Any],
    task_dir: Path,
) -> dict[str, Any]:
    release_ids = release_row_ids(release)
    row_index = pd.DataFrame(
        {
            "release_row_number": np.arange(len(release), dtype=int),
            "release_row_id": release_ids,
        }
    )
    row_index.to_csv(task_dir / "row_index.csv", index=False)

    groups = {
        "X_comp": x_comp(release, release_ids, all_elements),
        "X_phys_basic": x_phys_basic(release, release_ids, all_elements),
        "X_thermo_heuristic": x_thermo_heuristic(release, release_ids, all_elements),
        "X_feconicralti_mechanism": x_feconicralti_mechanism(release, release_ids),
        "X_processing_context": x_processing_context(release, release_ids, cfg),
    }
    feature_columns_by_set: dict[str, list[str]] = {}
    for name, frame in groups.items():
        frame.to_parquet(task_dir / f"{name}.parquet", index=False)
        feature_columns_by_set[name] = [col for col in frame.columns if col != "release_row_id"]

    all_frames = [groups[name].set_index("release_row_id") for name in FEATURE_SETS]
    x_all = pd.concat(all_frames, axis=1).reset_index()
    x_all.to_parquet(task_dir / "X_all.parquet", index=False)

    manifest = {
        "task": task,
        "release_file": str(release_path.as_posix()),
        "row_count": int(len(release)),
        "feature_set_names": FEATURE_SETS,
        "feature_columns": feature_columns_by_set,
        "x_all_feature_columns": [col for col in x_all.columns if col != "release_row_id"],
        "non_feature_id_columns": ["release_row_id"],
        "forbidden_columns_checked": FORBIDDEN_CHECKED,
        "generation_timestamp": datetime.now().isoformat(timespec="seconds"),
        "source_release_freeze_name": SOURCE_RELEASE_FREEZE_NAME,
    }
    (task_dir / "feature_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return {
        "row_count": len(release),
        "feature_counts": {name: len(cols) for name, cols in feature_columns_by_set.items()},
        "x_all_feature_count": len(manifest["x_all_feature_columns"]),
    }


def release_row_ids(release: pd.DataFrame) -> pd.Series:
    if "row_id" in release.columns:
        return release["row_id"].astype(str)
    return pd.Series([f"release_row_{idx}" for idx in range(len(release))])


def elements_found_in_releases() -> list[str]:
    elements: set[str] = set()
    valid = known_elements()
    for path in TASK_RELEASES.values():
        if not path.exists():
            continue
        cols = pd.read_csv(path, nrows=0).columns
        for col in cols:
            if col.startswith("at_frac_"):
                raw = col.replace("at_frac_", "")
                canonical = raw[:1].upper() + raw[1:].lower()
                if canonical in valid:
                    elements.add(canonical)
    return sorted(elements)


def composition_matrix(release: pd.DataFrame, all_elements: list[str]) -> pd.DataFrame:
    data = {}
    for element in all_elements:
        candidates = [f"at_frac_{element}", f"at_frac_{element.lower()}"]
        found = [col for col in candidates if col in release.columns]
        if found:
            values = sum(pd.to_numeric(release[col], errors="coerce").fillna(0.0) for col in found)
            data[element] = values
        else:
            data[element] = 0.0
    comp = pd.DataFrame(data, index=release.index).astype(float)
    row_sums = comp.sum(axis=1)
    return comp.div(row_sums.where(row_sums != 0), axis=0).fillna(0.0)


def x_comp(release: pd.DataFrame, release_ids: pd.Series, all_elements: list[str]) -> pd.DataFrame:
    comp = composition_matrix(release, all_elements)
    out = pd.DataFrame({"release_row_id": release_ids})
    for element in all_elements:
        out[f"at_{element}"] = comp[element]
    values = comp.to_numpy(dtype=float)
    sorted_values = np.sort(values, axis=1)[:, ::-1] if len(values) else np.empty((0, 0))
    positive = np.where(values > 0, values, np.nan)
    log_values = np.zeros_like(values)
    np.log(values, out=log_values, where=values > 0)
    entropy = -np.sum(np.where(values > 0, values * log_values, 0.0), axis=1)
    n_elements = (values > 0).sum(axis=1)
    out["n_elements"] = n_elements
    out["max_fraction"] = np.nanmax(np.where(values > 0, values, np.nan), axis=1)
    out["min_nonzero_fraction"] = np.nanmin(positive, axis=1)
    out["top1_fraction"] = sorted_values[:, 0]
    out["top2_fraction_sum"] = sorted_values[:, :2].sum(axis=1)
    out["top3_fraction_sum"] = sorted_values[:, :3].sum(axis=1)
    out["herfindahl_index"] = (values**2).sum(axis=1)
    out["composition_entropy_R_units"] = entropy
    out["composition_entropy_J_molK"] = entropy * R_GAS
    denom = np.log(n_elements, where=n_elements > 0, out=np.zeros_like(entropy))
    eq = np.divide(entropy, denom, out=np.full_like(entropy, np.nan), where=denom > 0)
    eq = np.where(n_elements == 1, 1.0, eq)
    out["equiatomicity_score"] = eq
    return out


def x_phys_basic(release: pd.DataFrame, release_ids: pd.Series, all_elements: list[str]) -> pd.DataFrame:
    comp = composition_matrix(release, all_elements)
    props = element_property_table()
    out = pd.DataFrame({"release_row_id": release_ids})
    for prop in PROPERTIES:
        stat = weighted_property_stats(comp, props, prop)
        for key, values in stat.items():
            out[f"{prop}_{key}"] = values
    out["VEC"] = out["valence_electrons_weighted_mean"]
    out["atomic_size_mismatch_delta"] = mismatch(comp, props, "atomic_radius")
    out["electronegativity_mismatch"] = weighted_std(comp, props, "electronegativity_pauling")
    out["melting_point_weighted_mean"] = out["melting_point_K_weighted_mean"]
    out["density_weighted_mean"] = out["density_g_cm3_weighted_mean"]
    return out


def weighted_property_stats(comp: pd.DataFrame, props: pd.DataFrame, prop: str) -> dict[str, np.ndarray]:
    prop_values = pd.Series({el: props.loc[el, prop] if el in props.index else np.nan for el in comp.columns})
    values = prop_values.to_numpy(dtype=float)
    weights = comp.to_numpy(dtype=float)
    available = np.isfinite(values)
    masked_weights = np.where(available, weights, 0.0)
    weight_sum = masked_weights.sum(axis=1)
    weighted_mean = np.divide(
        masked_weights @ np.nan_to_num(values, nan=0.0),
        weight_sum,
        out=np.full(len(comp), np.nan),
        where=weight_sum > 0,
    )
    diffs = np.where(available, values - weighted_mean[:, None], np.nan)
    weighted_var = np.divide(
        np.nansum(masked_weights * diffs**2, axis=1),
        weight_sum,
        out=np.full(len(comp), np.nan),
        where=weight_sum > 0,
    )
    present_values = np.where((weights > 0) & available, values, np.nan)
    return {
        "weighted_mean": weighted_mean,
        "weighted_std": np.sqrt(weighted_var),
        "min": np.nanmin(present_values, axis=1),
        "max": np.nanmax(present_values, axis=1),
        "range": np.nanmax(present_values, axis=1) - np.nanmin(present_values, axis=1),
        "missing_flag": (np.where(weights > 0, ~available, False).sum(axis=1) > 0).astype(int),
    }


def weighted_std(comp: pd.DataFrame, props: pd.DataFrame, prop: str) -> np.ndarray:
    return weighted_property_stats(comp, props, prop)["weighted_std"]


def mismatch(comp: pd.DataFrame, props: pd.DataFrame, prop: str) -> np.ndarray:
    mean = weighted_property_stats(comp, props, prop)["weighted_mean"]
    values = np.array([props.loc[el, prop] if el in props.index else np.nan for el in comp.columns], dtype=float)
    weights = comp.to_numpy(dtype=float)
    ratio = np.divide(values, mean[:, None], out=np.full_like(weights, np.nan), where=mean[:, None] != 0)
    return 100.0 * np.sqrt(np.nansum(weights * (1.0 - ratio) ** 2, axis=1))


def x_thermo_heuristic(release: pd.DataFrame, release_ids: pd.Series, all_elements: list[str]) -> pd.DataFrame:
    comp = composition_matrix(release, all_elements)
    descriptors = thermo_descriptors(comp)
    return pd.concat([pd.DataFrame({"release_row_id": release_ids}), descriptors], axis=1)


def x_feconicralti_mechanism(release: pd.DataFrame, release_ids: pd.Series) -> pd.DataFrame:
    out = pd.DataFrame({"release_row_id": release_ids})
    for element in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]:
        out[element] = at(release, element)
    al_ti = out["Al"] + out["Ti"]
    out["Al_plus_Ti"] = al_ti
    out["Al_over_Ti_safe"] = safe_ratio(out["Al"], out["Ti"])
    out["Ni_over_AlTi_safe"] = safe_ratio(out["Ni"], al_ti)
    out["Cr_over_AlTi_safe"] = safe_ratio(out["Cr"], al_ti)
    out["Al_times_Ti"] = out["Al"] * out["Ti"]
    out["Ni_times_Al"] = out["Ni"] * out["Al"]
    out["Ni_times_Ti"] = out["Ni"] * out["Ti"]
    out["Cr_times_Al"] = out["Cr"] * out["Al"]
    out["Cr_times_Ti"] = out["Cr"] * out["Ti"]
    out["FeCoNi_sum"] = out["Fe"] + out["Co"] + out["Ni"]
    out["FeCoNiCr_sum"] = out["FeCoNi_sum"] + out["Cr"]
    out["FCC_stabilizer_sum"] = sum(at(release, el) for el in ["Fe", "Co", "Ni", "Mn", "Cu"])
    out["BCC_B2_stabilizer_sum"] = sum(at(release, el) for el in ["Al", "Ti", "V", "Nb", "Mo", "Ta", "W"])
    out["refractory_fraction"] = sum(at(release, el) for el in ["Ti", "V", "Nb", "Mo", "Ta", "W", "Zr", "Hf"])
    out["light_element_fraction"] = sum(at(release, el) for el in ["Al", "Ti", "Si", "B", "C"])
    out["L12_readiness_heuristic"] = out["Ni"] * out["Al_plus_Ti"] * out["FeCoNiCr_sum"]
    out["B2_risk_heuristic"] = out["Al_plus_Ti"] * out["BCC_B2_stabilizer_sum"]
    out["Laves_risk_heuristic"] = out["refractory_fraction"] * (out["Al"] + out["Cr"] + out["Ti"])
    return out


def at(release: pd.DataFrame, element: str) -> pd.Series:
    col = f"at_frac_{element}"
    if col not in release.columns:
        return pd.Series(0.0, index=release.index)
    return pd.to_numeric(release[col], errors="coerce").fillna(0.0)


def safe_ratio(numer: pd.Series, denom: pd.Series) -> pd.Series:
    return numer.divide(denom.where(denom != 0)).replace([np.inf, -np.inf], np.nan)


def x_processing_context(release: pd.DataFrame, release_ids: pd.Series, cfg: dict[str, Any]) -> pd.DataFrame:
    out = pd.DataFrame({"release_row_id": release_ids})
    raw = release.get("processing_method", pd.Series("", index=release.index)).fillna("").astype(str).str.upper()
    assigned = pd.Series(False, index=release.index)
    for category, tokens in cfg["processing_context"]["categories"].items():
        mask = raw.apply(lambda text, needles=tokens: any(token.upper() in text for token in needles))
        out[f"proc_{category}"] = mask.astype(int)
        assigned = assigned | mask
    out["proc_OTHER"] = ((raw.str.strip() != "") & ~assigned).astype(int)
    out["proc_UNKNOWN"] = (raw.str.strip() == "").astype(int)
    temp = pd.to_numeric(release.get("test_temperature", pd.Series(np.nan, index=release.index)), errors="coerce")
    out["test_temperature_C"] = temp
    tcfg = cfg["temperature"]
    out["is_room_temperature_test"] = temp.between(
        tcfg["room_temperature_min_C"], tcfg["room_temperature_max_C"], inclusive="both"
    ).fillna(False).astype(int)
    out["is_high_temperature_test"] = (temp >= float(tcfg["high_temperature_min_C"])).fillna(False).astype(int)
    out["test_temperature_missing_flag"] = temp.isna().astype(int)
    return out


def write_feature_card() -> None:
    write_markdown(
        REPORTS / "feature_card.md",
        "S2 feature card",
        [
            "- Feature banks are hierarchical: X_comp, X_phys_basic, X_thermo_heuristic, X_feconicralti_mechanism, X_processing_context.",
            "- X_comp is the composition-only baseline.",
            "- X_phys_basic contains deterministic weighted elemental physical descriptors from the internal property table.",
            "- X_thermo_heuristic contains ideal configurational entropy plus strict and partial binary enthalpy descriptors.",
            "- Strict delta_h_mix is reported only when every nonzero binary pair is available.",
            "- Partial delta_h_mix sums available pairs only and never fills missing pair enthalpies with zero.",
            "- Omega strict and partial variants use weighted melting point, ideal entropy, and the corresponding delta_h_mix.",
            "- FeCoNiCrAlTi mechanism proxies are readiness/risk heuristics only.",
            "- LASSO, GA, SHAP, RFECV, SFS, permutation importance, and all feature selection are deferred to later CV/model stages.",
            "- High-correlation features are reported but not removed.",
            "- Phase labels are not used as performance features.",
            "- DFT/DISMA/CALPHAD labels are not used.",
            "- L12 readiness is not validated L12 strengthening.",
            "",
            "Heuristic definitions:",
            "- L12_readiness_heuristic = Ni * (Al + Ti) * (Fe + Co + Ni + Cr).",
            "- B2_risk_heuristic = (Al + Ti) * (Al + Ti + V + Nb + Mo + Ta + W).",
            "- Laves_risk_heuristic = refractory_fraction * (Al + Cr + Ti).",
        ],
    )


def write_local_profiles(summaries: dict[str, dict[str, Any]], all_elements: list[str]) -> None:
    props = element_property_table()
    coverage_rows = []
    missing_element_property_pairs = []
    for element in all_elements:
        for prop in PROPERTIES:
            present = element in props.index and pd.notna(props.loc[element, prop])
            coverage_rows.append({"element": element, "property": prop, "available": bool(present)})
            if not present:
                missing_element_property_pairs.append(f"{element}:{prop}")
    pd.DataFrame(coverage_rows).to_csv(REPORTS / "local_element_coverage.csv", index=False)
    thermo_coverage = compute_thermo_coverage(all_elements)
    thermo_coverage.to_csv(REPORTS / "thermo_descriptor_coverage.csv", index=False)
    missing_binary_pairs = compute_missing_pairs(all_elements)
    write_thermo_coverage_report(thermo_coverage, missing_binary_pairs, all_elements)
    lines = [
        f"- Elements found in all releases: {', '.join(all_elements)}",
        f"- Missing element-property pairs: {len(missing_element_property_pairs)}",
        f"- Missing pairs: {', '.join(missing_element_property_pairs[:80]) if missing_element_property_pairs else 'none'}",
        "",
        "Rows and feature counts per task:",
    ]
    for task, summary in summaries.items():
        counts = ", ".join(f"{key}={value}" for key, value in summary["feature_counts"].items())
        lines.append(f"- {task}: rows={summary['row_count']}; {counts}; X_all={summary['x_all_feature_count']}")
    lines.extend(
        [
            "",
            "- All-NaN columns are expected only for unavailable thermodynamic descriptors.",
            "- FeCoNiCrAlTi mechanism proxies are computable for all rows because absent elements are encoded as zero.",
        ]
    )
    write_markdown(REPORTS / "local_feature_data_profile.md", "Local feature data profile", lines)


def compute_thermo_coverage(all_elements: list[str]) -> pd.DataFrame:
    rows = []
    for task in TASK_RELEASES:
        path = DATA / "features" / task / "X_thermo_heuristic.parquet"
        if not path.exists():
            continue
        frame = pd.read_parquet(path)
        rows.append(
            {
                "task": task,
                "delta_h_mix_strict_coverage": float(frame["delta_h_mix_kj_mol_strict"].notna().mean()),
                "delta_h_mix_partial_coverage": float(frame["delta_h_mix_partial_kj_mol"].notna().mean()),
                "omega_strict_coverage": float(frame["omega_parameter_strict"].notna().mean()),
                "omega_partial_coverage": float(frame["omega_partial_parameter"].notna().mean()),
                "mean_pair_coverage": float(frame["delta_h_mix_pair_coverage"].mean(skipna=True)),
                "median_missing_pair_count": float(frame["delta_h_mix_missing_pair_count"].median()),
            }
        )
    return pd.DataFrame(rows)


def compute_missing_pairs(all_elements: list[str]) -> pd.DataFrame:
    table = load_binary_enthalpy_table()
    frames = []
    for release_path in TASK_RELEASES.values():
        release = pd.read_csv(release_path)
        frames.append(composition_matrix(release, all_elements))
    comp = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=all_elements)
    return missing_pair_profile(comp, table)
