from __future__ import annotations

import pandas as pd


def test_virtual_shortlist_role_constraints() -> None:
    ranking = pd.read_csv("reports/virtual_alloy_ranking_full.csv")
    shortlist = pd.read_csv("reports/final_experimental_shortlist_v2.csv")

    assert int(ranking["gate_pass_strict"].sum()) == 0
    assert "C0_baseline" in set(shortlist["role"])
    c1 = shortlist[shortlist["role"].eq("C1_mechanism_centered_balanced")].iloc[0]
    c2 = shortlist[shortlist["role"].eq("C2_high_hardness_boundary")].iloc[0]
    c3 = shortlist[shortlist["role"].eq("C3_dilution_robust_fallback")].iloc[0]
    assert c1["virtual_pool"] == "A"
    assert c3["virtual_pool"] == "A"
    assert c2["virtual_pool"] == "B"
    assert c1["Ti"] <= 6 and c1["Cr"] <= 22 and c1["Al_over_Ti"] >= 0.8
    assert c3["Ti"] <= 6 and c3["Cr"] <= 22 and c3["Al_over_Ti"] >= 0.8
    assert c1["virtual_candidate_id"] != c3["virtual_candidate_id"]

