from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_interpretability_reports_exist_and_have_rows():
    for rel_path in [
        "reports/interpretability_summary.md",
        "reports/shap_global_importance.csv",
        "reports/shap_group_importance.csv",
        "reports/permutation_importance_summary.csv",
        "reports/feature_group_ablation_audit.csv",
        "reports/interpretability_limitations.md",
    ]:
        assert (ROOT / rel_path).exists(), f"Missing {rel_path}"
    shap_global = pd.read_csv(ROOT / "reports" / "shap_global_importance.csv")
    shap_group = pd.read_csv(ROOT / "reports" / "shap_group_importance.csv")
    assert not shap_global.empty
    assert not shap_group.empty
    assert {"task", "feature", "mean_abs_shap", "feature_group"}.issubset(shap_global.columns)


def test_interpretability_limitations_are_explicit():
    text = (ROOT / "reports" / "interpretability_limitations.md").read_text(encoding="utf-8")
    assert "SHAP explains model behavior, not causal physics." in text
    assert "No candidate selection was performed" in text
    assert "Experimental validation remains mandatory" in text
