# AL-CAL1 method specification

## Purpose

AL-CAL1 is an information/calibration point, not a performance winner. It is selected after VC-1, VC-4, VC-5, and VC-6 are the fixed anchors. Base models and all frozen candidate artifacts remain unchanged.

## Frozen response vector

The dry-run uses nominal (`dilution_level=0`) frozen HV regression, HV-high, YS-high, UTS-high, and EL-good responses, together with frozen T1--T5 fields. Values are converted to within-pool percentile coordinates solely for distance calculation. Pareto rank, best profile, and domain status remain separate attributes.

## Components

1. Response-space maximin distance from the four anchors.
2. Composition-space maximin distance after fixed range scaling.
3. Profile coverage gain relative to anchor profile counts.
4. Domain-status coverage gain relative to anchor domain counts.
5. 100 g powder feasibility and remaining-inventory margin.
6. Exact two-step look-ahead for scenario finalists: at least one additional 100 g candidate must remain feasible.
7. Redundancy penalty based on composition proximity.
8. Frozen phase-gate manufacturing-risk penalty when `phase_gate_status` is not `controlled`.

## Weight scenarios

| Scenario | Response | Composition | Profile | Domain | Powder | Look-ahead | Risk penalty |
|---|---:|---:|---:|---:|---:|---:|---:|
| model-validation-heavy | 0.45 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.05 |
| composition-coverage-heavy | 0.20 | 0.40 | 0.15 | 0.10 | 0.05 | 0.05 | 0.05 |
| powder-safety-heavy | 0.20 | 0.10 | 0.05 | 0.05 | 0.30 | 0.25 | 0.05 |

A fixed 0.03 redundancy penalty is also applied. Weights are explicit audit choices, not learned parameters.

## Decision rule

Report full-pool, original-VC, powder-conservative, and documented-window sensitivity results. If scenario leaders differ, stop at top-3 review. The current dry-run stops at that gate and does not create an AL-CAL1 lockfile.

