from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_experimental_shortlist_v3_is_fixed_and_ordered() -> None:
    df = pd.read_csv("reports/final_experimental_shortlist_v3.csv")
    expected_roles = [
        "C0_baseline",
        "C1_mechanism_centered_balanced",
        "C3_dilution_robust_fallback",
        "C2_high_hardness_boundary",
        "R1_optional_reserve",
    ]
    assert df["role"].tolist() == expected_roles
    assert df["candidate_id"].tolist() == [
        "C0_FeCoNiCrAlTi_balanced",
        "VA_00004",
        "VA_00797",
        "VB_07999",
        "VA_00062",
    ]
    must_do = set(df[df["must_do_flag"].eq("yes")]["role"])
    assert must_do == {"C0_baseline", "C1_mechanism_centered_balanced", "C3_dilution_robust_fallback"}
    assert "coating validation" in df["forbidden_claims"].iloc[0]


def test_experimental_shortlist_report_has_caveats() -> None:
    text = Path("reports/final_experimental_shortlist_v3.md").read_text(encoding="utf-8")
    assert "ML ranking is computational screening only" in text
    assert "No coating validation" in text
    assert "Mandatory minimum set" in text

