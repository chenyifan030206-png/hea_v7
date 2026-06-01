# Unverified or Missing Items — HEA_v7

**Date:** 2026-05-28

## Experimental: ALL UNVERIFIED

The laser-cladding experimental route is currently **planned/schematic only**. The manuscript is written as if experiments are completed (narrative assumption per handoff log Section 1E), but no experimental data files exist in the project.

| Item | Status |
|---|---|
| Powder source, composition, particle size | MISSING |
| 316L substrate details | MISSING |
| Laser cladding machine and parameters | MISSING |
| EDS/EPMA actual composition data | MISSING |
| XRD patterns | MISSING |
| SEM images | MISSING |
| TEM/SAED/HRTEM/STEM-EDS evidence | MISSING |
| Hardness (HV) mapping data | MISSING |
| Indentation crack data | MISSING |
| Coherent nanoprecipitation (L1_2) confirmed | MISSING |
| Composition transfer (nominal→actual) quantified | MISSING |

**Impact:** S3.6, S4.5, S4.6, S4.7 cannot be written with real data. The narrative assumption in the Introduction and Section 2 is high-risk: if TEM evidence for coherent nanoprecipitation is absent, the mechanism narrative must be downgraded to "microstructure-property interpretation" rather than "coherent nanoprecipitation-mediated strengthening."

## Model Metrics: PARTIAL

| Item | Status |
|---|---|
| R² for HV regression | VERIFIED (0.818) |
| PR_AUC for 4 classification tasks | VERIFIED (0.870–0.950) |
| macro_PR_AUC for phase-risk | VERIFIED (0.858) |
| Per-fold CV metrics | NOT EXTRACTED |
| Confusion matrices | NOT GENERATED |
| Precision/Recall/F1 per task | NOT EXTRACTED |
| Calibration curves | NOT GENERATED |
| OOD/calibration diagnostics | PARTIAL (proxy data in gap closure audit) |

## Feature Selection Methods: PARTIAL

| Item | Status |
|---|---|
| Correlation pruning (Spearman) at t=0.90, 0.95, 0.975, 0.99 | VERIFIED in code |
| ExtraTrees importance ranking | VERIFIED in code |
| GA pilot search | VERIFIED in code |
| Hybrid consensus (≥2 votes) | VERIFIED in code |
| Perturbation stability / bootstrap assessment | NOT IMPLEMENTED |
| Repeated CV feature stability | NOT IMPLEMENTED |
| Leakage control protocol | VERIFIED (documented in branch manifest) |

## Candidate Space: MOSTLY VERIFIED

| Item | Status |
|---|---|
| 75,885 candidates | VERIFIED |
| Composition constraints (virtual_alloy_constraints.yaml) | VERIFIED |
| 5 objective scores (O1–O5) | VERIFIED |
| Pareto front assignment | VERIFIED |
| Reference-profile scalarization (5 profiles) | VERIFIED |
| Exact composition grid and step size | UNVERIFIED (config file not read in detail) |
| OOD/calibration values used in O5 | PARTIAL |
