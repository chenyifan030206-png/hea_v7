from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_deployment_risk_policy_contains_required_penalties_and_gates():
    path = ROOT / "reports" / "deployment_risk_policy.yaml"
    assert path.exists()
    policy = yaml.safe_load(path.read_text(encoding="utf-8"))
    penalties = policy["risk_penalty_components"]
    assert "phase_risk_penalty" in penalties
    assert "ood_penalty" in penalties
    assert "uncertainty_penalty" in penalties
    assert "dilution_instability_penalty" in penalties
    assert "no_extreme_ood" in policy["required_gates"]
    assert "dilution_robust_under_AlSi10Mg" in policy["required_gates"]


def test_deployment_risk_policy_forbidden_claims():
    policy = yaml.safe_load((ROOT / "reports" / "deployment_risk_policy.yaml").read_text(encoding="utf-8"))
    claims = set(policy["forbidden_claims"])
    assert "direct coating validation" in claims
    assert "alloy-family extrapolation proof" in claims
    assert "validated L12 nanoprecipitation strengthening" in claims
    assert "replacement for target laser-cladding experiments" in claims
