from __future__ import annotations

from pathlib import Path


def test_virtual_alloy_reports_include_caveats() -> None:
    card = Path("reports/virtual_alloy_constraint_card.md").read_text(encoding="utf-8")
    comparison = Path("reports/virtual_alloy_vs_previous_triage.md").read_text(encoding="utf-8")
    final = Path("reports/final_experimental_shortlist_v2.md").read_text(encoding="utf-8")

    assert "not universal thermodynamic laws" in card
    assert "ΔH_mix and Ω deferred: yes" in card
    assert "not L12 precipitation evidence" in card
    assert "warning-labeled references" in comparison
    assert "computational triage only" in final
    assert "All candidates require laser-cladding validation" in final

