# S4.4 Table 3 Repair Report

## Scope

This audit covers a local repair to the active S4.4 Table 3 and its immediate introductory prose. The purpose was to make Table 3 a full-width two-column numerical companion to Fig.8 and Fig.9 without changing any underlying candidate data, scores, ranks, figures, or validation-composition selections.

## Source Verification

Values were verified from the latest S4.4 lineage audit package and cross-checked against the raw ranking source:

- Latest S4.4 lineage package: `manuscript/workflow_audits/s4_4_validation_composition_lineage_audit_20260610/`
- Raw candidate ranking source: `reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv`

Confirmed values:

- Candidate count: 75,885 constrained nominal candidates.
- Pareto rank 0/1/2/lower-priority counts: 978/1,217/1,401/72,289.
- Applicability-domain counts: 12,927 near-domain, 50,388 out-of-domain, 12,570 extreme-OOD.
- Rank-0 near-domain entries: 124, corresponding to 12.7%.
- Profile pool sizes: high-strength 27,687; ductility-safe 25,023; phase-safe 14,462; balanced strong-tough 1,060; boundary-exploration 7,653.
- Seven validation compositions and their T1--T5 evidence scores matched the 2026-06-10 S4.4 audit and raw candidate rows after manuscript rounding to three decimals.

No conflicts were found between the active S4.4 Table 3 values and the latest source/audit values.

## LaTeX Changes

Modified files:

- `manuscript/latex/main_elsevier.tex`
- `manuscript/latex/sections/04_results_discussion.tex`

Changes:

- Added `tabularx` and `array` packages to support full-width table layout.
- Converted Table 3 from a narrow table to a `table*` spanning `\textwidth`.
- Kept label `tab:validation_compositions`.
- Updated caption to: "Validation-composition summary and candidate-space context for applicability-aware prioritization."
- Added table note carrying candidate-space counts, Pareto counts, applicability-domain counts, rank-0 near-domain count, and profile-pool sizes.
- Added a local bridge sentence before Table 3 explaining that the table consolidates numerical context behind the prioritization step.

## Scientific Boundary Check

- VC rows are described as role-defined validation compositions, not best alloys or global optima.
- T5 remains applicability-boundary evidence and is not described as a Pareto objective.
- Phase-risk/phase-compatibility wording is not converted into phase fraction or phase content.
- EL-good/ductility-safety wording is not converted into actual coating elongation.
- No completed experimental validation claims were added.
- Internal audit terms were not inserted into manuscript-facing table, caption, or prose.

## Protected Artifacts

No datasets, model pipelines, frozen artifacts, candidate predictions, T1--T5 scores, Pareto ranks, reference profiles, validation-composition selections, SHAP artifacts, candidate artifacts, experimental raw data, old ML outputs, or previous screening outputs were modified.
