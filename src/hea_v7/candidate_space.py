from __future__ import annotations

from itertools import product
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import CONFIGS, REPORTS, load_yaml


ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]
OUTPUT_DIRS = [
    Path("outputs") / "candidates",
    Path("outputs") / "candidates" / "predictions",
    Path("outputs") / "candidates" / "reports",
    Path("outputs") / "candidates" / "figures",
]


def load_candidate_space(path: Path = CONFIGS / "candidate_space.yaml") -> dict[str, Any]:
    return load_yaml(path)


def generate_candidate_grid(cfg: dict[str, Any] | None = None) -> pd.DataFrame:
    cfg = cfg or load_candidate_space()
    rows = baseline_rows(cfg)
    ranges = cfg["main_constraints"]
    step = int(cfg["grid"]["default_step_at_percent"])
    for fe, co, ni, cr, al, ti in product(
        range(ranges["Fe"][0], ranges["Fe"][1] + 1, step),
        range(ranges["Co"][0], ranges["Co"][1] + 1, step),
        range(ranges["Ni"][0], ranges["Ni"][1] + 1, step),
        range(ranges["Cr"][0], ranges["Cr"][1] + 1, step),
        range(ranges["Al"][0], ranges["Al"][1] + 1, step),
        range(ranges["Ti"][0], ranges["Ti"][1] + 1, step),
    ):
        comp = {"Fe": fe, "Co": co, "Ni": ni, "Cr": cr, "Al": al, "Ti": ti}
        if sum(comp.values()) != 100:
            continue
        row = candidate_row(f"CAND_{len(rows) - len(cfg['required_baselines']) + 1:05d}", "screening", comp, cfg, False)
        if row["constraint_pass"]:
            rows.append(row)
    df = pd.DataFrame(rows)
    df = df.drop_duplicates(subset=ELEMENTS, keep="first").reset_index(drop=True)
    return df


def baseline_rows(cfg: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        candidate_row(item["candidate_id"], item.get("role_hint", "baseline"), item["composition"], cfg, True)
        for item in cfg["required_baselines"]
    ]


def candidate_row(candidate_id: str, role_hint: str, comp: dict[str, float], cfg: dict[str, Any], baseline: bool) -> dict[str, Any]:
    al_ti = comp["Al"] + comp["Ti"]
    al_over_ti = safe_ratio(comp["Al"], comp["Ti"])
    ni_over_alti = safe_ratio(comp["Ni"], al_ti)
    feconicr = comp["Fe"] + comp["Co"] + comp["Ni"] + comp["Cr"]
    constraint_pass = baseline or constraints_pass(comp, cfg)
    return {
        "candidate_id": candidate_id,
        "role_hint": role_hint,
        **{el: float(comp.get(el, 0.0)) for el in ELEMENTS},
        "Al_plus_Ti": float(al_ti),
        "Al_over_Ti": float(al_over_ti),
        "Ni_over_AlTi": float(ni_over_alti),
        "FeCoNiCr_sum": float(feconicr),
        "L12_readiness_hint": l12_hint(comp),
        "B2_risk_hint": b2_hint(comp),
        "Laves_risk_hint": laves_hint(comp),
        "baseline_flag": bool(baseline),
        "constraint_pass": bool(constraint_pass),
        "notes": "baseline may violate sweep constraints" if baseline else "constraint-screened FeCoNiCrAlTi powder",
    }


def constraints_pass(comp: dict[str, float], cfg: dict[str, Any]) -> bool:
    main = cfg["main_constraints"]
    if any(comp[el] < main[el][0] or comp[el] > main[el][1] for el in ELEMENTS):
        return False
    mech = cfg["mechanism_process_constraints"]
    al_ti = comp["Al"] + comp["Ti"]
    return (
        mech["Al_plus_Ti"][0] <= al_ti <= mech["Al_plus_Ti"][1]
        and mech["Al_over_Ti"][0] <= safe_ratio(comp["Al"], comp["Ti"]) <= mech["Al_over_Ti"][1]
        and mech["Ni_over_AlTi"][0] <= safe_ratio(comp["Ni"], al_ti) <= mech["Ni_over_AlTi"][1]
        and comp["Cr"] >= mech["Cr_min"]
        and comp["Fe"] + comp["Co"] + comp["Ni"] + comp["Cr"] >= mech["FeCoNiCr_min"]
    )


def safe_ratio(num: float, den: float) -> float:
    return float(num / den) if den else float("inf")


def l12_hint(comp: dict[str, float]) -> float:
    al_ti = comp["Al"] + comp["Ti"]
    ratio = safe_ratio(comp["Ni"], al_ti)
    return float(max(0.0, min(1.0, 1.0 - abs(ratio - 4.0) / 4.0)) * max(0.0, min(1.0, al_ti / 12.0)))


def b2_hint(comp: dict[str, float]) -> float:
    return float(max(0.0, min(1.0, (comp["Al"] + comp["Ti"] - 6.0) / 8.0)))


def laves_hint(comp: dict[str, float]) -> float:
    return float(max(0.0, min(1.0, (comp["Ti"] - 4.0) / 5.0)))


def write_candidate_grid() -> pd.DataFrame:
    for path in OUTPUT_DIRS:
        path.mkdir(parents=True, exist_ok=True)
    df = generate_candidate_grid()
    df.to_csv(REPORTS / "candidate_grid.csv", index=False)
    lines = [
        "# Candidate space summary",
        "",
        "- Candidate generation is computational only.",
        "- Constraints are mechanism-readiness/risk constraints, not proof of phase formation.",
        "- `L12_readiness_hint` is not L12 precipitation evidence.",
        f"- Powder candidates generated: {len(df)}.",
        f"- Baselines included: {int(df['baseline_flag'].sum())}.",
        "- No elements outside Fe, Co, Ni, Cr, Al, Ti are included in powder candidates.",
    ]
    (REPORTS / "candidate_space_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return df
