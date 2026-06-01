import pandas as pd

from hea_v7.contracts import REPORTS


def test_hv_high_suspicious_metric_audit_has_structural_checks():
    text = (REPORTS / "performance_hv_high_suspicious_metric_audit.md").read_text(encoding="utf-8")
    assert "Exact row leakage" in text
    assert "Forbidden active feature" in text
    assert "Target leakage active feature" in text
    assert "Conclusion:" in text


def test_hv_high_suspicious_warning_is_visible_in_registry_if_present():
    registry = pd.read_csv(REPORTS / "final_candidate_config_registry_v3.csv")
    hv = registry[registry["task"] == "performance_hv_high_cls"].iloc[0]
    assert hv["leakage_audit_status"] in {"pass", "warning", "fail"}
    assert hv["suspicious_high_metric_flag"] in {"yes", "no"}
