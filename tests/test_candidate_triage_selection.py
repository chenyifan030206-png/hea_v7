from __future__ import annotations

import pandas as pd
import yaml


def test_triage_policy_and_selection_are_separate_from_strict_recommendations() -> None:
    strict = pd.read_csv("reports/final_recommended_candidates.csv")
    triage = pd.read_csv("reports/candidate_triage_ranking_full.csv")
    selected = pd.read_csv("reports/final_triage_recommended_candidates.csv")
    policy = yaml.safe_load(open("reports/candidate_triage_policy.yaml", encoding="utf-8"))

    assert policy["does_not_replace_strict_policy"] is True
    assert int(triage["strict_gate_pass"].sum()) == 0
    assert not selected.empty
    assert "not_strict_pass" in ";".join(selected["triage_caveat_flags"].astype(str))
    assert set(strict["candidate_id"]) <= set(triage["candidate_id"])
    assert "C0_baseline" in set(selected["role_assignment"])


def test_triage_selected_powders_stay_in_fecanicralti_space() -> None:
    selected = pd.read_csv("reports/final_triage_recommended_candidates.csv")
    elements = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]
    assert ((selected[elements].sum(axis=1) - 100.0).abs() < 1e-8).all()
    assert selected[elements].ge(0).all().all()
    assert "triage_level" in selected.columns
    assert not selected["role_assignment"].str.contains("strict", case=False).any()

