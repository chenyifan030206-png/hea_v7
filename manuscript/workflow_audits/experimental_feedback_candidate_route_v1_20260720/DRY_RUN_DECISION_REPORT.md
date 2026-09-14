# AL-CAL1 dry-run decision report

## Status

This is a provisional information-gain dry-run. It does not lock AL-CAL1 and does not select AL-OPT1.
Scenario top-candidate disagreement: **YES**.
Because the scenario leaders are not unanimous, the route stops at a top-3 review gate.

## Scenario leaders

- `model_validation_heavy`: `CAND_01168`
- `composition_coverage_heavy`: `CAND_71939`
- `powder_safety_heavy`: `CAND_70921`

## Documented-window sensitivity leaders

- `model_validation_heavy`: `CAND_01168`
- `composition_coverage_heavy`: `CAND_06751`
- `powder_safety_heavy`: `CAND_55146`

## Required comparison outputs

- Best full-pool aggregate dry-run: `CAND_05852`.
- Best remaining original-VC dry-run: `CAND_00002` (VC-2).
- Best powder-conservative candidate among exact-lookahead scenario finalists: `CAND_18810`.
- Best documented-manuscript-window sensitivity candidate: `CAND_60357`.
- Candidate-source constraint mismatch prevents treating either list as a final AL-CAL1 recommendation.

## Method boundary

Frozen nominal-response columns and frozen T1--T5/Pareto/profile/domain fields were read only.
Response and composition distances are maximin distances from VC-1/VC-4/VC-5/VC-6 anchors.
Exact two-step look-ahead was evaluated for the union of scenario finalists and reported shortlist; it requires at least one remaining 100 g feasible candidate.
Response-space coverage is summarized by the median and 90th percentile nearest-anchor distance among remaining feasible candidates.
No final calibration was fitted because five complete candidate-level experimental rows are not available.
