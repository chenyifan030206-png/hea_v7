# 02_DATA_LOOKUP_AND_EVIDENCE_DISCIPLINE.md — Part B: Questions 9-17

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 5, Section 5A; audit package READMEs.

---

### Q9. Feature optimization before/after comparison

**Exact paths:**
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/03_FEATURE_OPTIMIZATION_BEFORE_AFTER_TABLE.csv`
- `reports/derived_ml_gap_closure_v1/` (mirror)

Source: `PROJECT_HANDOFF_LOG.md` Section 5, line 93; `_ml_gap_closure_execution_v1/00_GAP_CLOSURE_README.md`.

---

### Q10. OOF error quantiles and high-error definitions

**Exact paths:**
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/06_OOF_ERROR_QUANTILE_AND_HIGH_ERROR_TABLE.csv`
- `reports/derived_ml_gap_closure_v1/` (mirror)

Source: `PROJECT_HANDOFF_LOG.md` Section 5, line 93; Section 5A, line 126-127.

---

### Q11. OOD/calibration/uncertainty/Track B values

**Exact paths:**
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/07_OOD_CALIBRATION_UNCERTAINTY_TRACKB_VALUES.csv`
- `reports/derived_ml_gap_closure_v1/` (mirror)

Source: `PROJECT_HANDOFF_LOG.md` Section 5, line 93; Section 5A, line 126-127.

---

### Q12. Derived HPO trial logs and best parameters

**Exact paths:**
- `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/07_HPO_TRIAL_LOG.csv`
- `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/08_HPO_BEST_PARAMS_BY_TASK.csv`
- `reports/derived_ml_hpo_v1/` (mirror)

Source: `PROJECT_HANDOFF_LOG.md` Section 5, line 94; Section 5A, line 130-131.

---

### Q13. Why derived Optuna HPO cannot replace frozen mainline

The derived Optuna HPO was run under a **different CV protocol** than the frozen baseline. The handoff log explicitly states it "was not a same-protocol replacement for the frozen baseline" (`PROJECT_HANDOFF_LOG.md` Section 5, line 111). The HPO interpretation boundary confirms: "Baseline sealed_metric and HPO CV metric are marked `derived_not_same_protocol`; comparison must be cautious" (`_ml_hpo_gap_closure_v1/12_HPO_RESULT_INTERPRETATION_BOUNDARY.md`). It is an audit-only robustness check, not a mainline replacement.

Source: `PROJECT_HANDOFF_LOG.md` line 111; `_ml_hpo_gap_closure_v1/12_HPO_RESULT_INTERPRETATION_BOUNDARY.md`.

---

### Q14. Original tuning provenance and hyperparameter gap

**Exact paths:**
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/`
- `reports/feature_optimized_mainline_v2/04_tuning_results.csv` (original v2 tuning, 12 rows, exists)

**Gap:** The original tuning results file (`04_tuning_results.csv`) preserves tuning metric evidence but does NOT preserve `params_json` or explicit row-level hyperparameter columns. Final explicit row-level hyperparameters were not preserved as a clean final artifact. The search mapping from tuning candidate index to actual parameter values is only partially visible from the script.

Source: `PROJECT_HANDOFF_LOG.md` Section 5, line 95-96, 104; `_ml_tuning_provenance_reconciliation_v1/00_TUNING_RECONCILIATION_README.md`; `_ml_tuning_provenance_reconciliation_v1/08_REMAINING_TUNING_GAPS.md`.

---

### Q15. Validation-composition ranking, shortlist, roles, and L1_2/fallback

**Exact paths:**
- `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/`
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/`
- `manuscript/workflow_audits/_rep_cand_v1_2_l12_strike_generalization_fallback/`
- `reports/derived_rep_cand_v1/`

Key files within:
- `_rep_cand_v1_2_l12_strike_generalization_fallback/02_REVISED_CANDIDATE_ROLE_TABLE.csv` — role assignments
- `_rep_cand_v1_2_l12_strike_generalization_fallback/01_POSITIONING_DECISION_L12_STRIKE_FIRST.md` — L1_2 strike positioning
- `_rep_cand_v1_2_l12_strike_generalization_fallback/08_CLAIM_BOUNDARY_L12_AND_GENERALIZATION.md` — claim boundaries

Source: `PROJECT_HANDOFF_LOG.md` Section 6, Section 5A line 137-140.

---

### Q16. Figure/table planning and section title planning

**Exact paths:**
- `manuscript/latex/planning/final_figure_table_plan_vc_mainline.md` — 9 main figures, 2 main tables, 5 SI tables
- `manuscript/latex/planning/final_section_title_map_vc_mainline.md` — 11 sections with titles and one-line functions

Source: `PROJECT_HANDOFF_LOG.md` Section 10, line 273-279; Section 5A, line 143-145.

---

### Q17. Required workflow before drafting data-bearing Results paragraph

1. **Read** `PROJECT_HANDOFF_LOG.md` to confirm current mainline and protected boundaries.
2. **Identify** which data package is relevant (e.g., `_ml_gap_closure_execution_v1/` for OOF/OOD, `_rep_cand_v1_collaborative_screening/` for VC data).
3. **Reopen** the source audit package — read the relevant CSV, README, and interpretation boundary files.
4. **Record** exact values from source files — do not quote from memory.
5. **Create** `SOURCE_TRACE_MAP.csv` mapping every numerical claim to its source file.
6. **Check** claim boundaries: no overclaiming, no forbidden terms, no ML-as-discovery language, no nominal=actual conflation.
7. **Draft** prose only after verification.
8. **Log** everything in the task audit directory.

Source: `CLAUDE.md` "Data lookup rule" and "Mandatory work logging" sections; `PROJECT_HANDOFF_LOG.md` Section 5A, Section 12A.
