# Consistency Recheck After Registry

**Date:** 2026-06-08

## S4.1 — Data adequacy
- Task counts: PASS (all match release CSVs)
- Thresholds: PASS (586, 1170, 1344, 27.5 match source)
- Pos/neg counts: PASS
- Phase prevalence: PASS (match phase_risk_internal.csv)
- Fig.4 values: PASS (match source CSVs)
- Citation cluster: PASS (22 keys in references.bib)

## S4.2 — Surrogate performance
- FS0 metrics: PASS (match 03_full_benchmark_results.csv seed1)
- Optimized metrics: PASS (match 05_selected_models.csv)
- Tuning baseline/tuned: PASS (match 04_tuning_results.csv)
- OOF metrics: PASS (match S4_1_*_OOF_PREDICTIONS.csv)
- Fig.5a values: PASS (match source CSVs)
- Phase-risk macro/micro: PASS (distinguished correctly)
- Feature counts: PASS (match 02_final_model_composition.csv)

## S3.2 — Descriptors
- Feature counts: PASS
- Pruning thresholds: PASS (tau=0.95, 0.975)
- Spearman SI figure: PASS (source exists, wrapper exists, builds clean)

## S3.4 — T1–T5
- T1–T4 are Pareto objectives: PASS
- T5 is boundary evidence: PASS
- Candidate count 75,885: PASS
- Profile records 379,425: PASS
- VC count 7: PASS
- Robust percentile bounds: PENDING (not documented)

## Citation/Build
- All citation keys exist: PASS
- No undefined: PASS
- Fig.4 reference: PASS (fig:data_task_role)
- Fig.5 reference: PASS (fig:surrogate_performance_readiness)
- Main build: 15 pages, 0 errors
- SI build: 2 pages, 0 errors

## Overall: PASS with 1 PENDING (normalization bounds)
