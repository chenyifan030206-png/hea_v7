# S4.4 Table 3 Full-Width Context Repair Audit

Date: 2026-06-12

Scope: repair active manuscript Table 3 in S4.4 so it spans the two-column page width and carries the numerical context needed for candidate prioritization and validation-composition selection.

Permitted changes made:
- Converted active Table 3 to a full-width `table*` using `tabularx`.
- Added local S4.4 bridge prose that identifies Table 3 as the numerical companion for Pareto, applicability-domain, profile-pool, and validation-composition evidence.
- Added `tabularx` and `array` packages to the active Elsevier main preamble.
- Rebuilt the default `main_elsevier.pdf`.
- Created this audit package and updated the project handoff log.

Protected-artifact confirmation:
- No datasets modified.
- No model files or frozen pipelines modified.
- No candidate predictions, T1--T5 scores, Pareto ranks, reference profiles, VC selections, SHAP artifacts, or experimental raw data modified.
- No model retraining, HPO rerun, screening rerun, candidate ranking overwrite, figure redraw, or experimental claim addition performed.

Audit files:
- `SOURCE_TRACE_MAP.csv`
- `TABLE3_VALUE_LOCK.csv`
- `S4_4_TABLE3_REPAIR_REPORT.md`
- `PDF_BEFORE_AFTER_PAGE_CHECK.md`
- `BUILD_LOG_SUMMARY.md`
- `qa_page-12.png` through `qa_page-18.png`
