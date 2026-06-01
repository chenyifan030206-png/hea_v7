from __future__ import annotations

from pathlib import Path

import pandas as pd


def test_journal_strategy_outputs() -> None:
    targets = pd.read_csv("reports/journal_strategy/journal_target_list.csv")
    positioning = pd.read_csv("reports/journal_strategy/manuscript_positioning_matrix.csv")
    lit = pd.read_csv("reports/journal_strategy/literature_map_all_targets.csv")
    assert len(targets) == 11
    assert len(positioning) == 11
    assert len(lit) == 11
    assert lit["verification_status"].eq("manual_search_required").all()
    assert Path("reports/journal_strategy/manual_literature_search_plan.md").exists()


def test_top20_templates_and_readiness_decision() -> None:
    top20 = list(Path("reports/journal_strategy/top_20_per_journal").glob("*_top20.csv"))
    assert len(top20) == 11
    for path in top20:
        frame = pd.read_csv(path)
        assert "DOI" in frame.columns
        assert frame.empty
    text = Path("reports/final_review/final_report_readiness_decision.md").read_text(encoding="utf-8").lower()
    assert "r9 can start: yes" in text
    assert "submit a coating-performance paper before experiments: no" in text
