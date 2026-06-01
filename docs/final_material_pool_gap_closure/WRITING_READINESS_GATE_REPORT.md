# Writing Readiness Gate Report — HEA_v7

**Date:** 2026-05-28

## Per-Section Status

| Section | Status | Can write? | Required missing | Forbidden |
|---|---|---|---|---|
| S1 Introduction | **GO** | YES — already written | None | — |
| S2 Framework | **GO** | YES — already written | None | — |
| S3.1 Data curation | **GO** | YES — already written | None | — |
| S3.2 Descriptor/Feature | **GO** | YES — already written | None | — |
| **S3.3 Surrogate model** | **GO (revised)** | YES | Add Breiman/Geurts/Saito bib | Describe benchmark + selection; tuning was sensitivity check only; final params from model_space() defaults |
| **S3.4 Evidence/Prioritization** | **GO** | YES | Confirm config step size | No invented methods |
| **S3.5 Validation compositions** | **GO** | YES | All verified | No "best alloy" claim |
| **S3.6 Laser cladding** | **NO-GO** | NO | ALL experimental parameters missing | Cannot fabricate methods |
| **S4.1 Surrogate performance** | **GO** | YES | Extract per-fold metrics if needed | Only sealed metrics ready |
| **S4.2–S4.4 Results** | **GO** | YES | Generate derived plot CSVs | Use verified CSVs only |
| **S4.5–S4.7 Experimental** | **NO-GO** | NO | ALL experimental data missing | Cannot claim any result |
| S5 Conclusions | **PARTIAL** | Framework/methods conclusions only | Need experimental data for full conclusions | Cannot claim L1_2 confirmed |

## GO Sections (ready to write now)

S3.3, S3.4, S3.5, S4.1, S4.2, S4.3, S4.4 — all computational methods and results are verified against frozen artifacts.

## NO-GO Sections (blocked)

S3.6, S4.5, S4.6, S4.7 — zero experimental data exists. All laser cladding parameters, EDS/EPMA, XRD, SEM, TEM, hardness, crack data are UNVERIFIED.

## PARTIAL Sections

S5 Conclusions — can state framework and computational contributions; cannot state experimental confirmation.

## Required Bib Additions

| Key | Status | DOI |
|---|---|---|
| Breiman2001_RandomForests | NOT IN BIB | 10.1023/A:1010933404324 |
| Geurts2006_ExtraTrees | NOT IN BIB | 10.1007/s10994-006-6226-1 |
| Saito2015_PrecisionRecall | NOT IN BIB | 10.1371/journal.pone.0118432 |

## Source Files Ready

| Section | Key source |
|---|---|
| S3.3 | `02_final_model_composition.csv`, `final_hyperparameter_provenance_table.csv` |
| S3.4 | `08_PARETO_FRONT_ASSIGNMENT.csv`, `virtual_alloy_constraints.yaml`, `run_fullsearch.py` |
| S3.5 | Handoff log VC table, `09_REFERENCE_PROFILE_SCALARIZATION.csv` |
| S4.1 | `02_final_model_composition.csv`, `03_full_benchmark_results.csv` |
| S4.2–S4.4 | Same as S3.4–S3.5 (methods data used for results) |
