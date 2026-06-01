from __future__ import annotations

import pandas as pd

from hea_v7.candidate_scoring import build_candidate_predictions, build_score_components
from hea_v7.contracts import REPORTS
from hea_v7.dilution import diluted_composition
from hea_v7.virtual_alloy_constraints import EFFECTIVE_ELEMENTS, POWDER_ELEMENTS, load_virtual_constraints


def build_virtual_dilution_grid(pool: pd.DataFrame | None = None) -> pd.DataFrame:
    cfg = load_virtual_constraints()
    if pool is None:
        pool = pd.read_csv(REPORTS / "virtual_alloy_pool.csv")
    substrate = cfg["dilution"]["substrate_atomic_percent"]
    levels = [float(v) for v in cfg["dilution"]["levels"]]
    rows = []
    for cand in pool.to_dict(orient="records"):
        powder = {el: float(cand.get(el, 0.0)) for el in POWDER_ELEMENTS}
        for level in levels:
            eff = diluted_composition(powder, substrate, level)
            rows.append(
                {
                    "virtual_candidate_id": cand["virtual_candidate_id"],
                    "candidate_id": cand["virtual_candidate_id"],
                    "virtual_pool": cand["virtual_pool"],
                    "dilution_level": level,
                    **{el: eff.get(el, 0.0) for el in EFFECTIVE_ELEMENTS},
                    **{f"powder_{el}": powder.get(el, 0.0) for el in POWDER_ELEMENTS},
                    "composition_sum": sum(eff.values()),
                    "dilution_valid": abs(sum(eff.values()) - 100.0) <= 1e-8,
                }
            )
    return pd.DataFrame(rows)


def score_virtual_alloys() -> dict[str, pd.DataFrame]:
    pool = pd.read_csv(REPORTS / "virtual_alloy_pool.csv")
    dilution = build_virtual_dilution_grid(pool)
    dilution.to_csv(REPORTS / "virtual_alloy_dilution_grid.csv", index=False)
    predictions = build_candidate_predictions(dilution)
    predictions = predictions.rename(columns={"candidate_id": "virtual_candidate_id"})
    predictions.to_csv(REPORTS / "virtual_alloy_prediction_summary.csv", index=False)
    scoring_input = predictions.rename(columns={"virtual_candidate_id": "candidate_id"})
    components = build_score_components(scoring_input)
    components = components.rename(columns={"candidate_id": "virtual_candidate_id"})
    components = components.merge(pool[["virtual_candidate_id", "virtual_pool", "abnormal_ratio_flags", "eligible_roles", "L12_readiness_hint"]], on="virtual_candidate_id", how="left")
    components.to_csv(REPORTS / "virtual_alloy_score_components.csv", index=False)
    pd.DataFrame(columns=["stage", "virtual_candidate_id", "error_type", "error_message"]).to_csv(REPORTS / "virtual_alloy_screen_failures.csv", index=False)
    return {"dilution": dilution, "predictions": predictions, "components": components}

