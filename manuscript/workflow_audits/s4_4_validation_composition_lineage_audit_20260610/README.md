# S4.4 Validation Composition Version-Lineage Audit
## 2026-06-10

### Objective
Resolve whether the manuscript should use 7 VC (VC-1..VC-S1) or 10 REP (REP_01..REP_10) as the validation-composition mainline.

### Decision: USE_7_VC_MAINLINE

The 7 validation compositions (VC-1 to VC-6 and VC-S1) are the manuscript mainline. The 10 REP are a derived representative set from the T5 applicability-domain audit.

### Files Generated (10 files)

| File | Description |
|---|---|
| `S4_4_VERSION_LINEAGE_REPORT.md` | Full version lineage with evidence table |
| `S4_4_VALIDATION_SET_DECISION.md` | Decision: USE_7_VC_MAINLINE with justification |
| `S4_4_7VC_ROLE_TABLE.csv` | 7 VC with compositions, roles, candidate IDs |
| `S4_4_7VC_T1_T5_AND_DOMAIN_TABLE.csv` | 7 VC with T1-T5 scores and domain status |
| `S4_4_7VC_PARETO_PROFILE_SUMMARY.csv` | Pareto/profile aggregate statistics |
| `S4_4_7VC_FIGURE_TABLE_SOURCE_PLAN.md` | Fig.8 panel plan with data sources |
| `S4_4_METHODS_AND_TEXT_SYNC_PATCH.md` | Methods/text consistency verification |
| `S4_4_7VC_SOURCE_TRACE_MAP.csv` | Source file traceability |
| `BUILD_OR_READINESS_REPORT.md` | Readiness assessment |
| `README.md` | This file |

### Key Findings

1. **7 VC is the manuscript mainline** — confirmed by Methods 3.4 text, framework planning document, and experimental planning.
2. **10 REP = 7 VC + 3 reserves** — all 7 VC are a subset of the 10 REP.
3. **No evidence of 10 REP replacing 7 VC** in any manuscript section, figure, or registry.
4. **Manuscript is already 7-VC consistent** — no text changes needed.

### Protection Confirmation
No frozen models, feature selections, candidate predictions, T1-T5 scores, Pareto ranks, profiles, VC selections, or experimental data were modified. All VC data was extracted read-only from existing CSV files.
