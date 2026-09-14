# Missing Data Acquisition Log

**Date:** 2026-07-20

## Experimental-feedback update

| Item | Status | Required next action |
|---|---|---|
| VC-1/VC-4 HV0.2 repeat hardness | PRESENT; candidate-level summaries registered | Audit original model HV load metadata before absolute error claims |
| FeCoNiCr pre-alloy COA | NOT FOUND | Obtain certified pre-alloy composition and recalculate recipes |
| VC-5/VC-6 fabrication and full measurements | PENDING | Execute fixed 100 g batches and return candidate-level metadata |
| AL-CAL1 | DRY-RUN ONLY | Resolve candidate-space constraint lineage and review scenario top three |
| XRD for VC-4/VC-1 | PRESENT; processed as preliminary FCC-dominant evidence | Confirm sample state/geometry and actual composition; obtain standards and microscopy before final phase claims |
| EDS/TEM/tensile/process metadata | PARTIAL/UNREVIEWED | EDS-related files are present but require a separate source audit; TEM, tensile and complete process metadata remain pending |

## Non-experimental data — traceable but not yet generated

| Item | Section | Can be generated? | Requires |
|---|---|---|---|
| — (all SHAP tasks generated) | S4.3 | Done | See s4_3_shap_completion_20260608 and s4_3_shap_formal_final_v4_20260609 |
| T1–T5 normalization bounds | S3.4 | Maybe | Need to search scripts for implementation |

## Non-experimental data — already available but needs verification

| Item | Section | Status |
|---|---|---|
| OOD scores | S4.3 | Available (deployment_ood_reference_summary.csv) |
| Calibration curves | S4.3 | Available (deployment_probability_calibration.csv) |
| Track B evidence | S4.3 | Available (track_a_track_b_integrated_table.csv) |
| Uncertainty/seed variance | S4.3 | Available (from benchmark std columns) |

## Experimental data — blocked

| Item | Section | Status |
|---|---|---|
| EDS/actual composition | S4.5 | NOT PRESENT |
| XRD phase constitution | S4.5 | VC-4/VC-1 PRESENT; preliminary FCC-dominant interpretation; no Rietveld phase fractions |
| TEM/SAED/HRTEM | S4.7 | NOT PRESENT |
| Hardness maps | S4.6 | NOT PRESENT |
| Tensile/YS/UTS/EL | S4.6 | NOT PRESENT |
| Laser cladding process details | S3.5 | NOT PRESENT |
