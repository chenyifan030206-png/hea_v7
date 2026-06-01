from __future__ import annotations

import pandas as pd

from hea_v7.candidate_space import ELEMENTS, load_candidate_space
from hea_v7.contracts import REPORTS


EFFECTIVE_ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti", "Si", "Mg"]


def build_dilution_grid(candidates: pd.DataFrame, cfg: dict | None = None) -> pd.DataFrame:
    cfg = cfg or load_candidate_space()
    sub = cfg["dilution"]["substrate_atomic_percent"]
    levels = [float(v) for v in cfg["dilution"]["levels"]]
    rows = []
    for cand in candidates.to_dict(orient="records"):
        powder = {el: float(cand.get(el, 0.0)) for el in ELEMENTS}
        for d in levels:
            eff = diluted_composition(powder, sub, d)
            rows.append(
                {
                    "candidate_id": cand["candidate_id"],
                    "dilution_level": d,
                    **{el: eff.get(el, 0.0) for el in EFFECTIVE_ELEMENTS},
                    **{f"powder_{el}": powder.get(el, 0.0) for el in ELEMENTS},
                    "composition_sum": sum(eff.values()),
                    "dilution_valid": abs(sum(eff.values()) - 100.0) <= 1e-8,
                }
            )
    return pd.DataFrame(rows)


def diluted_composition(powder: dict[str, float], substrate: dict[str, float], d: float) -> dict[str, float]:
    raw = {}
    for el in EFFECTIVE_ELEMENTS:
        raw[el] = (1.0 - d) * powder.get(el, 0.0) + d * substrate.get(el, 0.0)
    total = sum(raw.values())
    return {el: value / total * 100.0 for el, value in raw.items()}


def write_dilution_grid() -> pd.DataFrame:
    candidates = pd.read_csv(REPORTS / "candidate_grid.csv")
    grid = build_dilution_grid(candidates)
    grid.to_csv(REPORTS / "candidate_dilution_grid.csv", index=False)
    return grid
