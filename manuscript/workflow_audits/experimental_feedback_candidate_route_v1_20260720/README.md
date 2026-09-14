# Experimental-feedback candidate route v1

Date: 2026-07-20

## Objective

Register the available VC-1/VC-4 HV0.2 data, establish powder-constrained experimental bookkeeping, lock VC-5/VC-6 as the next fixed batches, and prepare auditable AL-CAL1/AL-OPT1 gates without changing the seven-VC manuscript mainline.

## Scope

- Base models, feature subsets, candidate predictions, T1--T5, Pareto ranks, reference profiles, and the original seven validation compositions are read-only.
- The AL-CAL1 output is a provisional dry-run only. No candidate is locked because the weighting scenarios disagree and the actual frozen grid constraints conflict with the narrower manuscript description.
- AL-OPT1 remains blocked until five complete candidate-level experimental rows exist.
- No manuscript LaTeX, formal figure, experimental image, model, or source CSV was modified.

## Claim boundaries

The present data support candidate-level HV0.2 summaries and future rank/trend comparison. They do not support global model accuracy, a global optimum, actual coating composition, or a confirmed strengthening mechanism. The original model hardness-load metadata remains unresolved, so absolute model-to-HV0.2 errors are not claimed.

## Main outputs

- `CURRENT_EXPERIMENTAL_DATA_V1.csv` and `CANDIDATE_LEVEL_EXPERIMENTAL_SUMMARY_V1.csv`
- `POWDER_INVENTORY_LEDGER.csv`, `POWDER_RECIPES_FIXED_QUEUE.csv`, and `POWDER_RECIPE_CALCULATOR.py`
- `VALIDATION_QUEUE_V1.csv` and two-level data-entry schema/template
- `DRY_RUN_CANDIDATE_SHORTLIST.csv` and `DRY_RUN_DECISION_REPORT.md`
- readiness-gated calibration and AL-OPT1 scripts under `scripts/`

## Candidate-space constraint provenance resolution

The follow-up audit under `constraint_provenance_resolution_20260720/` classifies the 75,885-versus-29,111 conflict as **B. manuscript-method wording defect**. The frozen 75,885-row broad grid is internally consistent across generation, nominal v2 scores, and REP ranking. The 29,111 rows are a retrospective intersection with the narrower active-S3.4 envelope, not a generated pool and not an approved experimental-eligibility mask. No mask was created, VC-5/VC-6 remain eligible to continue as fixed anchors, and AL-CAL1 remains blocked.
