from __future__ import annotations

from pathlib import Path


def test_candidate_reports_preserve_required_caveats() -> None:
    final_report = Path("reports/final_candidate_report.md").read_text(encoding="utf-8")
    caveat = Path("reports/candidate_interpretability_caveat.md").read_text(encoding="utf-8")
    plan = Path("reports/candidate_experimental_plan_stub.md").read_text(encoding="utf-8")

    combined = "\n".join([final_report, caveat, plan])
    assert "computational screening only" in combined
    assert "L12 probability/readiness is not L12 precipitation evidence" in combined
    assert "ML ranking is not experimental validation" in combined
    assert "Final candidates require laser-cladding validation" in combined
    assert "No coating validation" in final_report

