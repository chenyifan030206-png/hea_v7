# Material Pool Repository Index

**Repository root:** `manuscript/material_pool_repository/`
**Created:** 2026-06-08
**Status:** ACTIVE

## Snapshots

| Snapshot | Date | Files | Status |
|---|---|---|---|
| `snapshot_20260720/` | 2026-07-20 | 9 files | Current |
| `snapshot_20260608/` | 2026-06-08 | 9 files present | Frozen historical snapshot |

## Core Registry Files (snapshot_20260720/)

| File | Description |
|---|---|
| `MATERIAL_POOL_REPOSITORY_REGISTRY.csv` | Master item registry (~60 items) |
| `MATERIAL_POOL_COMPLETENESS_LEDGER.md` | Section-by-section data completeness |
| `MISSING_DATA_ACQUISITION_LOG.md` | What's missing and why |
| `DATA_SOURCE_PATH_REGISTRY.csv` | Every data source with full path |
| `METHOD_DETAIL_REGISTRY.csv` | Method chain with scripts and parameters |
| `FIGURE_ASSET_REGISTRY.csv` | Figure source, script, wrapper, label |
| `MANUSCRIPT_SECTION_READINESS_MATRIX.csv` | Per-section writing readiness |
| `CLAIM_BOUNDARY_REGISTRY.csv` | Allowed/forbidden wording per claim |
| `PENDING_DATA_AND_DECISION_LEDGER.csv` | Items needing user action |
| `RESTORE_AND_PROTECTION_NOTES.md` | Protection rules and restore guide |
| `CONSISTENCY_RECHECK_AFTER_REGISTRY.md` | Post-registry consistency check |
| `ACTIVE_TEX_DEPENDENCIES.csv` | Files required for build |
| `CLEANUP_PLAN.md` | Safe cleanup plan |

## Current snapshot updates

- 2026-07-23: Registered raw and processed XRD evidence for A = VC-4 and B = VC-1. The current interpretation is FCC-dominant at laboratory-XRD resolution; L12 confirmation remains blocked on TEM/SAED/HRTEM/STEM-EDS. Audit: `manuscript/workflow_audits/xrd_vc4_vc1_analysis_20260723/`.
- 2026-07-20: Registered the candidate-space constraint provenance resolution. The frozen 75,885-row space is the broad generator output; the 29,111 rows are a diagnostic active-text intersection, not an experimental eligibility mask. See `manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/constraint_provenance_resolution_20260720/`.

## Upstream sources merged

- `manuscript/workflow_audits/frozen_workflow_material_pool_20260608/` — full audit
- `manuscript/PROJECT_HANDOFF_LOG.md` — handoff log
- `reports/` — benchmark, tuning, SHAP, OOD data
- `scripts/` — generation scripts

## Cumulative literature pools (research review, not frozen snapshots)

| Section | Pool | Status | Record |
|---|---|---|---|
| 4.4 Candidate prioritization and A–D validation compositions | [`literature_pools/s4_4_candidate_prioritization_20261109/`](literature_pools/s4_4_candidate_prioritization_20261109/README.md) | Initial publisher-backed intake; **Codex expansion and independent review pending** | 7 papers; 4 keys preexisting, 3 candidate new; 7 claim cards; no formal manuscript changes |

New pools must accumulate rather than overwrite past literature records. After Codex audit, update each paper's verification status and append a dated review note. Do not label a reference “scientifically verified” on DOI metadata alone.


## S4.4 Codex audit — 2026-11-09

PR42 same-branch continuation: pool14 records (7 initial+7 additive),7 full-text checks/5 abstract checks/2 partial-text checks; independent review pending. Current formal source and older branch differ; detailed source QA in manuscript/material_pool_repository/literature_pools/s4_4_candidate_prioritization_20261109/CODEX_FIG8_FIG9_SOURCE_QA.md. Frozen snapshots, scientific artifacts and directory roles unchanged. No manuscript promotion.
