# AL-OPT1 method specification

AL-OPT1 is withheld prospective validation and is selected only after five complete candidate-level experimental rows are available. It must not be used in calibration fitting before testing.

## Calibration boundary

- Base surrogate models remain frozen.
- With n=5, no six-composition-variable black box, RF, boosted tree, deep model, or neural network is permitted.
- HV0.2 is auxiliary. Until the original HV load is verified, mappings are labelled cross-load calibration.
- YS, UTS, and EL use their corresponding frozen one-dimensional scores/probabilities as monotonic priors.
- Compare rank agreement, threshold-label agreement, regularized/linear calibration, leave-one-out error, and bootstrap uncertainty.
- A non-positive/nonphysical slope or excessive leave-one-out uncertainty forces rank-based acquisition fallback.

## Parallel acquisition routes

- Route A: calibrated strength--ductility Pareto front and knee point.
- Route B: conservative lower-confidence-bound balanced utility.
- Route C: robust rank aggregation over YS, UTS, EL, auxiliary HV0.2, phase compatibility, manufacturing feasibility, domain support, and powder feasibility.

## Lock protocol

After route consensus and before prospective testing, create `AL_OPT1_TOP10.csv`, `AL_OPT1_CONSENSUS_REPORT.md`, and `AL_OPT1_LOCKFILE.json`. The lockfile records candidate ID/composition, 100 g recipe, frozen and calibrated responses, uncertainty, expected Pareto location, rationale, timestamp, and source hashes. It is immutable after experimental results are observed.

Current status: `BLOCKED_PENDING_FIVE_COMPLETE_CANDIDATES`. No final AL-OPT1 artifact was created.

