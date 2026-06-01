from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_powder_weight_percent_conversion_valid() -> None:
    wt = pd.read_csv("reports/powder_batch_recipe_at_wt_percent.csv")
    assert wt["conversion_valid"].astype(bool).all()
    assert ((wt["wt_sum"] - 100.0).abs() < 1e-8).all()
    assert {"Fe_wt", "Co_wt", "Ni_wt", "Cr_wt", "Al_wt", "Ti_wt"}.issubset(wt.columns)


def test_batch_recipes_sum_after_rounding() -> None:
    for size in [50, 100]:
        recipe = pd.read_csv(f"reports/powder_batch_recipe_{size}g.csv")
        assert (recipe["batch_size_g"] == size).all()
        assert ((recipe["total_g"] - size).abs() < 1e-8).all()
        assert recipe["rounding_error_g"].abs().le(0.01).all()
    text = Path("reports/powder_weighing_instruction.md").read_text(encoding="utf-8")
    assert "Atomic weights used" in text
    assert "Nominal pure elemental powders are assumed" in text
    assert "dilution occurs" in text

