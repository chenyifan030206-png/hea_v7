# Consistency Check Summary

**Date:** 2026-06-08

## 1. Numeric consistency

| Check | Result |
|---|---|
| Task sample counts match across release CSVs, Fig4 source tables, and S4.1 text | PASS |
| Feature counts match across S3.2 text, 02_final_model_composition.csv, and Fig5a source | PASS |
| FS0 metrics match 03_full_benchmark_results.csv seed1 | PASS |
| Optimized metrics match 05_selected_models.csv | PASS |
| Tuning metrics match 04_tuning_results.csv | PASS |
| OOF metrics match S4_1_*_OOF_PREDICTIONS.csv (seed-averaged) | PASS |
| Phase-risk label prevalence matches phase_risk_internal.csv | PASS |
| Phase-risk macro vs micro: discrepancy documented (sealed 0.8585 vs OOF 0.714) | DOCUMENTED |

## 2. Figure consistency

| Check | Result |
|---|---|
| Fig.4 uses fig4.png, wrapper exists, label fig:data_task_role | PASS |
| Old Fig.4 → Fig.5, wrapper uses fig5.png, label fig:surrogate_performance_readiness | PASS |
| Fig.5a evidence bar uses same frozen numbers as source CSVs | PASS |
| Fig.S1 Spearman maps exist in si_spearman/ directory | PASS |

## 3. Method consistency

| Check | Result |
|---|---|
| Tuning described as "controlled sensitivity check" not "HPO" in handoff | PASS |
| Phase-risk described as "phase-compatibility risk" not "phase fraction" | PASS |
| EL-good described as "ductility-safety signal" not "experimental ductility" | PASS |
| T5 is boundary evidence, NOT Pareto objective | PASS |
| VC compositions are "role-defined validation compositions" not "best alloys" | PASS |

## 4. Citation consistency

| Check | Result |
|---|---|
| All S4.1 new citation keys (22) exist in references.bib | PASS |
| S4.1 keys [28]–[47] appear before S4.2 keys [48]–[55] | PASS |
| 0 undefined citations in last main build (15 pages) | PASS |
| SI build (2 pages) clean | PASS |

## 5. File consistency

| Check | Result |
|---|---|
| All figure paths in wrapper tex files point to existing images | PASS |
| All wrapper tex files exist | PASS |
| Main build: 0 errors, 0 undefined, 0 duplicates | PASS |

## 6. Issues found

1. **phase-risk sealed macro vs OOF macro**: The value 0.8585 from `02_final_model_composition.csv` (sealed_metric column) differs from OOF per-seed mean macro PR-AUC ≈ 0.71. This is a known pre-refreeze vs post-benchmark aggregation difference. The OOF value is reproducible; the sealed value is legacy. Both are documented in METRIC_DEFINITION_REGISTRY.md.

2. **Exact percentile bounds for T1–T5 robust normalization**: NOT documented in current S3.4 text. The text says "robust percentile normalization" without specifying exact bounds.

3. **Experimental data**: None present. S3.5, S4.5–S4.7 are placeholders.
