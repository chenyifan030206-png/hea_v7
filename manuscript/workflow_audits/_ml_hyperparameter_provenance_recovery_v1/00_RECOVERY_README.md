# 00_RECOVERY_README.md — Hyperparameter Provenance Recovery v1

**Date:** 2026-05-19
**Task:** Execute prioritized hyperparameter provenance recovery for frozen mainline models.
**Result:** SUCCESS — all 6 manuscript-facing models recovered with HIGH confidence.

## Phases executed

| Phase | Action | Result |
|---|---|---|
| Phase 1 | Read-only inventory | Partial recovery — task/model IDs found, parameters from script defaults (MEDIUM confidence) |
| Phase 2 | Safe model loading + get_params() | **Full recovery** — all 6 models loaded, params extracted (HIGH confidence) |
| Phase 3 | Provenance table | Generated from Phase 2 data |
| Phase 4 | Isolated rerun plan | **NOT NEEDED** — stopped at Phase 2 |

## Key finding

6 `.joblib` model files exist under `models/feature_optimized_mainline_v2_refreeze_completion/`. Each contains a dictionary with a `pipeline` key holding the fitted scikit-learn Pipeline. `get_params(deep=True)` successfully extracted all hyperparameters.

## Confidence

**HIGH** for all 6 tasks — parameters extracted directly from saved model objects via `.get_params()` without any fitting.

## Files created

| File | Content |
|---|---|
| `00_RECOVERY_README.md` | This file |
| `01_PHASE1_READONLY_INVENTORY.md` | Phase 1 source inventory |
| `02_PHASE1_RECOVERED_HYPERPARAMETER_TABLE.csv` | Phase 1 script-level parameters |
| `03_PHASE1_STOP_DECISION.md` | Phase 1 was insufficient → proceed to Phase 2 |
| `04_PHASE2_SAFE_MODEL_EXTRACTION_LOG.md` | Phase 2 extraction log |
| `05_PHASE2_EXTRACTED_GET_PARAMS_TABLE.csv` | Phase 2 full params |
| `06_PHASE2_STOP_DECISION.md` | Phase 2 STOP — sufficient |
| `07_FINAL_PROVENANCE_TABLE.csv` | Final provenance for all 6 tasks |
| `08_UNRECOVERED_ITEMS_AND_CONFIDENCE.md` | Gaps documentation |
| `09_PHASE4_ISOLATED_RERUN_PLAN_IF_NEEDED.md` | Not needed (blank) |
| `10_PROTECTION_CHECK.md` | Protected artifact confirmation |
| `SOURCE_TRACE_MAP.csv` | Source trace |
| `phase2_extract_params.py` | Extraction script (audit artifact) |

## Derived report

`reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv`
