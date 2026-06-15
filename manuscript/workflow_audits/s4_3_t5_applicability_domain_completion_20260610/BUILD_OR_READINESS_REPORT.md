# S4.3 T5 Build and Readiness Report
## 2026-06-10

### Readiness Checklist

| Gate | Status | Evidence |
|---|---|---|
| SHAP all 6 tasks | COMPLETE | `s4_3_fig7_source_package_20260610/` |
| OOD summary | COMPLETE | `S4_3_T5_OOD_DOMAIN_SUMMARY.csv` |
| Calibration summary | COMPLETE | `S4_3_T5_CALIBRATION_SUMMARY.csv` |
| Track A/B convergence | COMPLETE | `S4_3_T5_TRACK_A_B_CONVERGENCE.csv` |
| VC domain table | COMPLETE | `S4_3_T5_VC_DOMAIN_TABLE.csv` |
| T5 claim boundary report | COMPLETE | `S4_3_T5_CLAIM_BOUNDARY_REPORT.md` |
| Fig.7 wrapper | COMPLETE | `manuscript/latex/figures/fig7/fig7.tex` |
| Fig.7 composite image | COMPLETE | `manuscript/latex/figures/fig7/fig7.png` |
| Registry updated | COMPLETE | material pool snapshot files |
| Citation plan | **PENDING** | Need 6-8 references for S4.3 |
| S4.3 prose | **PENDING** | Source data complete; writing can begin |
| AD text/SI table | **PENDING** | Decision: main-text table recommended |

### S4.3 Readiness: S4.3_WRITING_READY (was SHAP_READY/AD_PARTIAL)

**All data and figures for S4.3 are now available.** The remaining tasks are:
1. Plan citations (6-8 references covering SHAP, OOD, calibration, applicability domain)
2. Write S4.3 prose integrating SHAP interpretation + T5 applicability evidence
3. Create main-text compact table for T5 summary (or SI table)
4. Add `\input{figures/fig7/fig7}` into S4.3 text

### Remaining Gaps

| Gap | Severity | Resolution |
|---|---|---|
| Citation plan for S4.3 | MEDIUM | User-author decision on which references to cite |
| S4.3 prose writing | HIGH | Out of scope for this audit; all source data is ready |
| T5 table LaTeX | LOW | Template provided in FIGURE_OR_TABLE_PROPOSAL.md |
| AD simplified for SI | LOW | OOD + calibration data already available |

### LaTeX Build Status

Current manuscript builds cleanly (15 pages, 0 errors, 0 undefined) without the S4.3 Fig.7 `\input` active. When S4.3 prose is written:
1. Add `\input{figures/fig7/fig7}` at appropriate location
2. Add T5 summary table
3. Build and verify no new errors

### S4.3 Status: PROMOTED TO WRITING-READY

Previous: SHAP_READY / AD_PARTIAL → New: **S4.3_WRITING_READY**

Blocker removed. Remaining work items are writing (prose + citations) and table creation, not data or figure readiness.
