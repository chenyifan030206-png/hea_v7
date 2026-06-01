from __future__ import annotations

import pandas as pd


def test_virtual_alloy_pool_constraints_and_baselines() -> None:
    pool = pd.read_csv("reports/virtual_alloy_pool.csv")

    assert {"A", "B", "C"} <= set(pool["virtual_pool"])
    assert int(pool["virtual_pool"].eq("C").sum()) == 3
    assert {"Fe", "Co", "Ni", "Cr", "Al", "Ti"}.issubset(pool.columns)
    assert ((pool[["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].sum(axis=1) - 100.0).abs() < 1e-8).all()

    pool_a = pool[pool["virtual_pool"].eq("A")]
    assert pool_a["Ti"].le(6).all()
    assert pool_a["Cr"].le(22).all()
    assert pool_a["Al_over_Ti"].ge(0.8).all()
    assert pool_a["Al_plus_Ti"].between(6, 12).all()


def test_virtual_descriptor_audit_marks_enthalpy_deferred() -> None:
    audit = pd.read_csv("reports/virtual_alloy_descriptor_audit.csv")
    status = dict(zip(audit["descriptor"], audit["computed"], strict=False))
    assert str(status["VEC"]).lower() == "true"
    assert str(status["atomic_size_mismatch_delta"]).lower() == "true"
    assert str(status["ideal_configurational_entropy_R_units"]).lower() == "true"
    assert str(status["delta_h_mix"]).lower() == "false"
    assert str(status["omega_parameter"]).lower() == "false"

