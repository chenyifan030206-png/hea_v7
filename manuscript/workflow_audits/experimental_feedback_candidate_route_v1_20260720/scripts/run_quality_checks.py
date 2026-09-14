from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

AUDIT = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[4]


def check(name: str, condition: bool, detail: str) -> tuple[str, str, str]:
    return name, "PASS" if condition else "FAIL", detail


def main() -> None:
    results = []
    before = pd.read_csv(AUDIT / "PROTECTED_ARTIFACT_HASHES_BEFORE.csv")
    after = pd.read_csv(AUDIT / "PROTECTED_ARTIFACT_HASHES_AFTER.csv")
    merged = before.merge(after, on="path", suffixes=("_before", "_after"), how="outer")
    hashes_equal = (
        len(before) == len(after)
        and merged["sha256_before"].eq(merged["sha256_after"]).all()
        and merged["bytes_before"].eq(merged["bytes_after"]).all()
    )
    results.append(check("protected hashes", hashes_equal, f"{len(merged)} locked files compared"))

    grid = pd.read_csv(ROOT / "reports/candidate_grid.csv")
    results.append(check("candidate count", len(grid) == 75885, f"rows={len(grid)}"))
    screen = grid.loc[~grid["baseline_flag"]]
    integer_step = np.allclose(screen[["Fe", "Co", "Ni", "Cr", "Al", "Ti"]].to_numpy() % 1, 0)
    results.append(check("screening grid step", integer_step, "all screening compositions lie on integer at.% coordinates"))
    narrow = (
        grid.Fe.between(18, 28) & grid.Co.between(15, 25) & grid.Ni.between(24, 36)
        & grid.Cr.between(14, 24) & grid.Al.between(4, 10) & grid.Ti.between(2, 8)
        & grid.Al_plus_Ti.between(6, 14) & grid.Al_over_Ti.between(0.5, 4.0)
        & grid.Ni_over_AlTi.between(2.0, 5.0) & grid.FeCoNiCr_sum.between(86, 94)
    )
    results.append(check("constraint lineage quantified", int(narrow.sum()) == 29111, f"documented-window rows={int(narrow.sum())}; conflict remains open"))

    current = pd.read_csv(AUDIT / "CURRENT_EXPERIMENTAL_DATA_V1.csv")
    excluded = pd.read_csv(AUDIT / "EXCLUDED_MEASUREMENTS_V1.csv")
    summary = pd.read_csv(AUDIT / "CANDIDATE_LEVEL_EXPERIMENTAL_SUMMARY_V1.csv").set_index("candidate_id")
    results.append(check("valid hardness rows", len(current) == 30, f"rows={len(current)}; candidate samples={current.candidate_id.nunique()}"))
    results.append(check("excluded rows retained", len(excluded) == 5 and set(excluded.value) == {380.5, 413.1, 475.7, 439.5, 430.0}, f"rows={len(excluded)}"))
    results.append(check("VC-4 statistics", np.isclose(summary.loc["VC-4", "HV0p2_mean"], 378.935) and np.isclose(summary.loc["VC-4", "HV0p2_sample_SD"], 8.324236965189762), "mean=378.935; sample SD=8.324236965"))
    results.append(check("VC-1 statistics", np.isclose(summary.loc["VC-1", "HV0p2_mean"], 472.6) and np.isclose(summary.loc["VC-1", "HV0p2_sample_SD"], 3.186778240724561), "mean=472.600; sample SD=3.186778241"))

    recipes = pd.read_csv(AUDIT / "POWDER_RECIPES_FIXED_QUEUE.csv")
    results.append(check("recipe mass balance", np.allclose(recipes.calculated_total_g, 100.0, atol=1e-7), f"max error={float((recipes.calculated_total_g - 100).abs().max()):.3e} g"))
    ledger = pd.read_csv(AUDIT / "POWDER_INVENTORY_LEDGER.csv")
    exact_remaining = ledger[(ledger.sequence == 4) & ledger.transaction.eq("CONSUME_VC-6_100G")]
    results.append(check("non-negative inventory", (exact_remaining.remaining_g >= -1e-8).all(), f"minimum={exact_remaining.remaining_g.min():.4f} g"))
    rounded = ledger[ledger.transaction.eq("USER_EXPECTED_ROUNDED_SNAPSHOT")]
    results.append(check("expected inventory reconciliation", rounded.status.eq("verified_within_0p02g_rounding_tolerance").all(), "all powders within 0.02 g"))

    shortlist = pd.read_csv(AUDIT / "DRY_RUN_CANDIDATE_SHORTLIST.csv")
    results.append(check("AL-CAL1 look-ahead", shortlist.lookahead_feasible_count.fillna(0).ge(1).all(), f"minimum remaining count={int(shortlist.lookahead_feasible_count.min())}"))
    results.append(check("shortlist recipe balance", np.allclose(shortlist.recipe_total_g, 100.0, atol=1e-7), f"max error={float((shortlist.recipe_total_g - 100).abs().max()):.3e} g"))
    results.append(check("no final AL-CAL1 lock", shortlist.decision_status.str.contains("DRY_RUN_ONLY").all(), "all shortlist rows provisional"))
    results.append(check("no final AL-OPT1 output", not (AUDIT / "AL_OPT1_TOP10.csv").exists() and not (AUDIT / "AL_OPT1_LOCKFILE.json").exists(), "readiness template only"))

    failed = [row for row in results if row[1] == "FAIL"]
    lines = ["# Quality check report", "", "| Check | Status | Detail |", "|---|---|---|"]
    lines.extend(f"| {name} | {status} | {detail} |" for name, status, detail in results)
    lines.extend(["", f"Overall: **{'PASS' if not failed else 'FAIL'}**.", "",
                  "No output was written to manuscript/latex/figures/; no LaTeX build was run."])
    (AUDIT / "QUALITY_CHECK_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if failed:
        raise SystemExit("Quality checks failed: " + ", ".join(row[0] for row in failed))


if __name__ == "__main__":
    main()
