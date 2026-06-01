from __future__ import annotations

from pathlib import Path


def test_triage_reports_include_required_caveats() -> None:
    final_report = Path("reports/final_triage_candidate_report.md").read_text(encoding="utf-8")
    plan = Path("reports/triage_experimental_plan_stub.md").read_text(encoding="utf-8")
    comparison = Path("reports/triage_vs_strict_gate_comparison.md").read_text(encoding="utf-8")

    combined = "\n".join([final_report, plan, comparison])
    assert "Strict gate-pass candidates were zero" in final_report
    assert "original strict gate result is preserved" in final_report
    assert "not L12 precipitation evidence" in final_report
    assert "Triage candidates are not experimental validation" in plan
    assert "scientifically safer than silently relaxing strict gates" in comparison
    assert "coating validation" in combined

