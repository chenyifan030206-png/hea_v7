# S4.3 T5 Applicability-Domain Evidence Completion
## 2026-06-10

### Objective
Complete the T5 applicability-domain evidence source package to move S4.3 from SHAP_READY/AD_PARTIAL to S4.3_READY.

### Files Generated

| File | Description |
|---|---|
| S4_3_T5_OOD_DOMAIN_SUMMARY.csv | OOD statistics by candidate group (all, Pareto, profile, VC) |
| S4_3_T5_VC_DOMAIN_TABLE.csv | 10 validation compositions with T1-T5 scores and domain assessment |
| S4_3_T5_CALIBRATION_SUMMARY.csv | Isotonic calibration Brier scores for all tasks |
| S4_3_T5_TRACK_A_B_CONVERGENCE.csv | Track A vs Track B convergence for top candidates + VCs |
| S4_3_T5_MANUSCRIPT_NUMERIC_SUMMARY.md | Paragraph-ready prose summaries with exact citeable numbers |
| S4_3_T5_CLAIM_BOUNDARY_REPORT.md | What T5 can/cannot support in manuscript prose |
| S4_3_T5_FIGURE_OR_TABLE_PROPOSAL.md | Recommendation for main-text table vs Fig.8 |
| BUILD_OR_READINESS_REPORT.md | Readiness assessment and remaining gaps |
| README.md | This file |

### Files Read (Read-Only)
- `reports/deployment_ood_reference_summary.csv`
- `reports/deployment_ood_thresholds.csv`
- `reports/deployment_probability_calibration.csv`
- `reports/track_a_track_b_integrated_table.csv`
- `reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv`
- `reports/derived_rep_cand_v1/12_REP_CAND_SHORTLIST.csv`
- `reports/derived_rep_cand_v1/09_REFERENCE_PROFILE_SCALARIZATION.csv`
- `reports/derived_rep_cand_v1/08_PARETO_FRONT_ASSIGNMENT.csv`

### Key T5 Numbers
- Near-domain fraction: 17.0% (12,927/75,885)
- Pareto-0 near-domain: 12.7% (124/978)
- HV-high Brier: 0.058 | EL-good Brier: 0.146
- Track A/B drops: 0.110 (YS, moderate) to 0.226 (HV reg, severe)
- VCs: 5 near_domain, 5 out_of_domain

### Protection Confirmation
No frozen models, feature selections, candidate predictions, T1-T5 scores, Pareto ranks, reference profiles, validation compositions, or experimental artifacts were modified.

### Status: T5 COMPLETE — S4.3 can move to WRITING-READY
