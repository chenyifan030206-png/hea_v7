# Final Material Pool Overview — HEA_v7

**Date:** 2026-05-28
**Scope:** Complete read-only audit of all manuscript-facing material: data, models, figures, tables, citations, claims.
**Existing pools integrated:** `docs/feature_engineering_audit/`, `manuscript/PROJECT_HANDOFF_LOG.md`, `manuscript/latex/PROJECT_WORKFLOW_SUMMARY.md`, `manuscript/FORMAT_GOVERNANCE_ELSEVIER.md`

## Current Manuscript State

| Section | Content | Figures | Tables | Status |
|---|---|---|---|---|
| 1 Introduction | Chinese draft, 5 paragraphs, citation-clean | None | None | **DONE** |
| 2 Framework | Chinese draft v3 | Fig. 1 (PNG) | None | **DONE** |
| S3.1 Data curation | Chinese draft, 4 paragraphs | None | Table 1 | **DONE** |
| S3.2 Descriptor/Feature | Chinese draft, 5 paragraphs | Fig. 2 (PNG) | None | **DONE** |
| S3.3 Surrogate model | PLACEHOLDER ONLY | None | None | **NOT STARTED** |
| S3.4 Evidence/Prioritization | PLACEHOLDER ONLY | None | None | **NOT STARTED** |
| S3.5 Validation compositions | PLACEHOLDER ONLY | None | None | **NOT STARTED** |
| S3.6 Laser cladding | PLACEHOLDER ONLY | None | None | **NOT STARTED** |
| S4 Results | PLACEHOLDER ONLY | None | None | **NOT STARTED** |
| S5 Conclusions | PLACEHOLDER ONLY | None | None | **NOT STARTED** |

## Material Readiness by Section

| Section | Real data available | Writing ready? | What's missing |
|---|---|---|---|
| S3.3 | YES — model families, hyperparameters, metrics, CV protocol | **YES** | Needs performance metrics table + benchmark summary |
| S3.4 | YES — candidate space, Pareto CSV, evidence definitions | **YES** | Needs evidence mapping documentation |
| S3.5 | YES — VC compositions, roles, profile consensus data | **YES** | All data verified |
| S3.6 | **NO** — no experimental data exists | **NO — BLOCKED** | All laser cladding parameters, powder data, characterization unverified |
| S4.1 | YES — model metrics (PR-AUC, R², etc.) | **YES** | Needs metric table + benchmark comparison |
| S4.2–S4.4 | YES — Pareto data, consensus data | **YES** | Data exists; needs figure generation |
| S4.5–S4.7 | **NO** — no experimental data | **NO — BLOCKED** | EDS/EPMA, XRD, SEM, TEM, hardness, crack data all missing |

## Verified Claims vs. Unverified

| Category | Verified | Unverified |
|---|---|---|
| Feature counts | 50/120/135/137/62/148 | — |
| Model families | ET ×1, RF ×4, MultiOutput ×1 | — |
| Model metrics | R²=0.818, PR_AUC 0.870–0.950 | Detailed per-fold metrics not extracted |
| Candidate count | 75,885 | — |
| VC compositions | 7 VCs, at.% verified, sum=100 | — |
| Profile scores | 7×5 matrix verified | — |
| Laser parameters | — | ALL UNVERIFIED |
| Experimental results | — | ALL UNVERIFIED |
