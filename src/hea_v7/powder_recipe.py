from __future__ import annotations

from typing import Any

import pandas as pd

from hea_v7.contracts import CONFIGS, REPORTS, load_yaml


ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]


def load_shortlist() -> dict[str, Any]:
    return load_yaml(CONFIGS / "experimental_shortlist.yaml")


def load_batch_config() -> dict[str, Any]:
    return load_yaml(CONFIGS / "powder_batch_config.yaml")


def shortlist_frame() -> pd.DataFrame:
    cfg = load_shortlist()
    rows = []
    forbidden = "; ".join(cfg["forbidden_claims"])
    for item in cfg["candidates"]:
        comp = item["composition_at_percent"]
        rows.append(
            {
                "role": item["role"],
                "candidate_id": item["candidate_id"],
                **{f"{el}_at": float(comp[el]) for el in ELEMENTS},
                "experimental_priority": item["experimental_priority"],
                "must_do_flag": yes_no(item["must_do_flag"]),
                "optional_flag": yes_no(item["optional_flag"]),
                "reserve_flag": yes_no(item["reserve_flag"]),
                "warning_labels": ";".join(item["warning_labels"]),
                "rationale": item["rationale"],
                "forbidden_claims": forbidden,
            }
        )
    return pd.DataFrame(rows).sort_values("experimental_priority")


def yes_no(value: object) -> str:
    if isinstance(value, bool):
        return "yes" if value else "no"
    return str(value).lower()


def atomic_to_weight_percent(row: pd.Series, atomic_weights: dict[str, float]) -> dict[str, float]:
    weighted = {el: float(row[f"{el}_at"]) * float(atomic_weights[el]) for el in ELEMENTS}
    denom = sum(weighted.values())
    return {f"{el}_wt": 100.0 * weighted[el] / denom for el in ELEMENTS}


def build_weight_percent_table() -> pd.DataFrame:
    batch_cfg = load_batch_config()
    rows = []
    for row in shortlist_frame().to_dict(orient="records"):
        series = pd.Series(row)
        wt = atomic_to_weight_percent(series, batch_cfg["atomic_weights"])
        out = {k: row[k] for k in ["role", "candidate_id", *[f"{el}_at" for el in ELEMENTS]]}
        out.update(wt)
        out["wt_sum"] = sum(wt.values())
        out["conversion_valid"] = abs(out["wt_sum"] - 100.0) <= 1e-8
        rows.append(out)
    return pd.DataFrame(rows)


def build_batch_recipe(weight_table: pd.DataFrame, batch_size_g: float) -> pd.DataFrame:
    cfg = load_batch_config()
    digits = int(cfg["rounding_digits"])
    threshold = float(cfg["rounding_warning_threshold_g"])
    rows = []
    for row in weight_table.to_dict(orient="records"):
        out = {"role": row["role"], "candidate_id": row["candidate_id"], "batch_size_g": batch_size_g}
        rounded_sum = 0.0
        for el in ELEMENTS:
            grams = batch_size_g * float(row[f"{el}_wt"]) / 100.0
            out[f"{el}_g"] = grams
            out[f"{el}_g_rounded_0p001"] = round(grams, digits)
            rounded_sum += out[f"{el}_g_rounded_0p001"]
        out["total_g"] = sum(out[f"{el}_g"] for el in ELEMENTS)
        out["total_g_rounded"] = rounded_sum
        out["rounding_error_g"] = rounded_sum - batch_size_g
        out["rounding_warning"] = abs(out["rounding_error_g"]) > threshold
        out["weighing_order"] = "Fe -> Co -> Ni -> Cr -> Ti -> Al; record actual mass after each element"
        out["notes"] = "nominal pure elemental powders assumed; verify purity, oxygen, and particle size before cladding"
        rows.append(out)
    return pd.DataFrame(rows)


def write_shortlist_and_recipes() -> dict[str, pd.DataFrame]:
    shortlist = shortlist_frame()
    shortlist.to_csv(REPORTS / "final_experimental_shortlist_v3.csv", index=False)
    write_shortlist_markdown(shortlist)
    wt = build_weight_percent_table()
    wt.to_csv(REPORTS / "powder_batch_recipe_at_wt_percent.csv", index=False)
    recipes = {}
    for size in load_batch_config()["batch_sizes_g"]:
        frame = build_batch_recipe(wt, float(size))
        frame.to_csv(REPORTS / f"powder_batch_recipe_{int(size)}g.csv", index=False)
        recipes[f"{int(size)}g"] = frame
    write_weighing_instruction()
    return {"shortlist": shortlist, "weight_percent": wt, **recipes}


def write_shortlist_markdown(shortlist: pd.DataFrame) -> None:
    lines = [
        "# Final experimental shortlist v3",
        "",
        "- S8 freezes the project-lead-selected S7.3 shortlist.",
        "- ML ranking is computational screening only.",
        "- No coating validation, alloy-family extrapolation proof, L12 precipitation proof, L12 strengthening proof, or phase fraction prediction is claimed.",
        "- Mandatory minimum set if resources are limited: C0 + C1 + C3.",
        "- Recommended four-candidate set if resources allow: C0 + C1 + C3 + C2.",
        "- R1 is reserve only and should not replace C0.",
        "",
    ]
    for row in shortlist.to_dict(orient="records"):
        comp = ", ".join(f"{el} {row[f'{el}_at']:.1f} at.%" for el in ELEMENTS)
        lines.append(f"- Priority {row['experimental_priority']}: `{row['role']}` / `{row['candidate_id']}`: {comp}; warnings=`{row['warning_labels']}`.")
    (REPORTS / "final_experimental_shortlist_v3.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_weighing_instruction() -> None:
    cfg = load_batch_config()
    weights = ", ".join(f"{el}={cfg['atomic_weights'][el]}" for el in ELEMENTS)
    lines = [
        "# Powder weighing instruction",
        "",
        f"- Atomic weights used for at.% to wt.% conversion: {weights}.",
        "- Formula: mass_fraction_i = atomic_fraction_i * atomic_weight_i / sum_j(atomic_fraction_j * atomic_weight_j).",
        "- Nominal pure elemental powders are assumed; real powder purity, oxygen content, and particle-size distribution must be checked experimentally.",
        "- Use clean weighing paper/boat for each element.",
        "- Weigh low-mass Al/Ti carefully.",
        "- Avoid cross-contamination.",
        "- Record actual weighed mass for every element.",
        "- Store each powder batch with candidate_id and batch size.",
        "- Dry and mix powders consistently.",
        "- If ball milling or mixing is used, record time, speed, ball-to-powder ratio, and atmosphere.",
        "- Oxygen content and powder particle size distribution can affect laser cladding quality.",
        "- Nominal powder composition is not the final coating composition because AlSi10Mg dilution occurs.",
    ]
    (REPORTS / "powder_weighing_instruction.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
