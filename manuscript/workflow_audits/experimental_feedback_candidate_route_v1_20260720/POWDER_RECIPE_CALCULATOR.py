"""Audit-only powder recipe calculator for the experimental-feedback route.

The default pre-alloy assumption is provisional equiatomic Fe25Co25Ni25Cr25
at.%. Replace ``--prealloy-at`` only after a certificate/COA is available.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping

ATOMIC_WEIGHTS = {
    "Fe": 55.845,
    "Co": 58.933194,
    "Ni": 58.6934,
    "Cr": 51.9961,
    "Al": 26.9815385,
    "Ti": 47.867,
}
ELEMENTS = tuple(ATOMIC_WEIGHTS)
POWDERS = ("FeCoNiCr_prealloy",) + ELEMENTS
DEFAULT_PREALLOY_AT = {"Fe": 25.0, "Co": 25.0, "Ni": 25.0, "Cr": 25.0}


@dataclass(frozen=True)
class RecipeResult:
    recipe_g: dict[str, float]
    limiting_powders: tuple[str, ...]
    assumption_status: str


def normalize_at_percent(composition: Mapping[str, float]) -> dict[str, float]:
    values = {el: float(composition.get(el, 0.0)) for el in ELEMENTS}
    total = sum(values.values())
    if abs(total - 100.0) > 1e-6:
        raise ValueError(f"Nominal composition must sum to 100 at.%; got {total:.8f}")
    if any(value < 0 for value in values.values()):
        raise ValueError("Nominal atomic percentages must be non-negative")
    return values


def prealloy_weight_fractions(prealloy_at: Mapping[str, float]) -> dict[str, float]:
    atoms = {el: float(prealloy_at.get(el, 0.0)) for el in ("Fe", "Co", "Ni", "Cr")}
    if abs(sum(atoms.values()) - 100.0) > 1e-6:
        raise ValueError("Pre-alloy composition must sum to 100 at.%")
    denominator = sum(atoms[el] * ATOMIC_WEIGHTS[el] for el in atoms)
    return {el: atoms[el] * ATOMIC_WEIGHTS[el] / denominator for el in atoms}


def calculate_recipe(
    composition_at: Mapping[str, float],
    batch_mass_g: float = 100.0,
    prealloy_at: Mapping[str, float] = DEFAULT_PREALLOY_AT,
    assumption_status: str = "PROVISIONAL_EQUIATOMIC_PREALLOY",
) -> RecipeResult:
    comp = normalize_at_percent(composition_at)
    denominator = sum(comp[el] * ATOMIC_WEIGHTS[el] for el in ELEMENTS)
    target_mass = {
        el: batch_mass_g * comp[el] * ATOMIC_WEIGHTS[el] / denominator for el in ELEMENTS
    }
    pre_wf = prealloy_weight_fractions(prealloy_at)
    ratios = {
        el: target_mass[el] / pre_wf[el]
        for el in pre_wf
        if pre_wf[el] > 0
    }
    prealloy_mass = min(ratios.values())
    limiting = tuple(sorted(el for el, value in ratios.items() if abs(value - prealloy_mass) < 1e-8))
    recipe = {"FeCoNiCr_prealloy": prealloy_mass}
    recipe.update({el: target_mass[el] - prealloy_mass * pre_wf.get(el, 0.0) for el in ELEMENTS})
    for key, value in recipe.items():
        if value < -1e-8:
            raise ArithmeticError(f"Negative recipe component {key}: {value}")
        recipe[key] = max(0.0, value)
    if abs(sum(recipe.values()) - batch_mass_g) > 1e-7:
        raise ArithmeticError("Recipe mass balance failed")
    return RecipeResult(recipe, limiting, assumption_status)


def subtract_inventory(
    inventory_g: Mapping[str, float],
    recipe_g: Mapping[str, float],
    reserve_g: Mapping[str, float] | None = None,
) -> dict[str, float]:
    reserve = {powder: 0.0 for powder in POWDERS}
    if reserve_g:
        reserve.update({key: float(value) for key, value in reserve_g.items()})
    remaining = {powder: float(inventory_g[powder]) - float(recipe_g.get(powder, 0.0)) for powder in POWDERS}
    violations = [powder for powder in POWDERS if remaining[powder] < reserve[powder] - 1e-8]
    if violations:
        raise ValueError("Inventory/reserve violation: " + ", ".join(violations))
    return remaining


def parse_pairs(text: str) -> dict[str, float]:
    result: dict[str, float] = {}
    for token in text.split(","):
        key, value = token.strip().split("=", 1)
        result[key.strip()] = float(value)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--composition", required=True, help="Fe=25,Co=19,Ni=23,Cr=23,Al=4,Ti=6")
    parser.add_argument("--batch-mass-g", type=float, default=100.0)
    parser.add_argument("--prealloy-at", default="Fe=25,Co=25,Ni=25,Cr=25")
    parser.add_argument("--inventory-json", type=Path)
    parser.add_argument("--reserve-g", default="")
    args = parser.parse_args()
    result = calculate_recipe(parse_pairs(args.composition), args.batch_mass_g, parse_pairs(args.prealloy_at))
    payload: dict[str, object] = {
        "recipe_g": result.recipe_g,
        "recipe_g_rounded_0p01": {key: round(value, 2) for key, value in result.recipe_g.items()},
        "limiting_powders": result.limiting_powders,
        "assumption_status": result.assumption_status,
    }
    if args.inventory_json:
        inventory = json.loads(args.inventory_json.read_text(encoding="utf-8"))
        reserve = parse_pairs(args.reserve_g) if args.reserve_g else None
        payload["remaining_inventory_g"] = subtract_inventory(inventory, result.recipe_g, reserve)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
