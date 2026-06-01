from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_physics_audit_reports_exist():
    for rel_path in [
        "reports/physics_consistency_audit.csv",
        "reports/processing_context_dependence_audit.csv",
        "reports/phase_risk_physics_audit.csv",
        "reports/mechanism_proxy_audit.md",
    ]:
        assert (ROOT / rel_path).exists(), f"Missing {rel_path}"
    physics = pd.read_csv(ROOT / "reports" / "physics_consistency_audit.csv")
    assert set(physics["task"]) == {
        "performance_hv_regression",
        "performance_hv_high_cls",
        "performance_ys_high_cls",
        "performance_uts_high_cls",
        "performance_elong_good_cls",
        "phase_risk_internal",
    }
    assert physics["consistency_level"].isin(["consistent", "mixed", "contradictory", "insufficient"]).all()


def test_mechanism_proxy_audit_does_not_claim_l12_proof():
    text = (ROOT / "reports" / "mechanism_proxy_audit.md").read_text(encoding="utf-8")
    assert "not direct microstructural observations" in text
    assert "not mechanism proof" in text
    assert "L12 strengthening requires" in text
