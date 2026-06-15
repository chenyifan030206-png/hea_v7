# Project State Summary

## Active mainline

The repository mainline is a literature-derived Fe--Co--Ni--Cr--Al--Ti HEA/MPEA machine-learning workflow for validation-oriented laser-cladding study:

literature-derived task data -> task-wise descriptors and feature optimization -> frozen surrogate responses -> T1--T5 evidence-line system -> Pareto/profile/applicability review -> seven role-defined validation compositions -> planned laser-cladding validation.

## Current readiness

| Area | Status |
|---|---|
| S1 Introduction | Written, citation-bearing, but contains high-risk experimental closure wording that must be downgraded if true experimental evidence is unavailable |
| S2 Framework | Written and linked to Fig.1 |
| S3.1--S3.4 Methods | Written; S3.4 still has T1--T5 normalization-bound documentation pending |
| S3.5 Laser-cladding methods | Blocked by missing true process details |
| S4.1 Data adequacy | Written; material pool marks complete |
| S4.2 Surrogate performance | Written/near locked, but phase-risk macro/micro Fig.5 handling has audit conflict |
| S4.3 SHAP/applicability | SHAP package complete; T5 evidence available; citation/prose integration status must be verified against active TeX |
| S4.4 Candidate prioritization / VCs | 7-VC lineage resolved; active TeX contains prose, Fig.8, Fig.9, and Table; reconcile against 2026-06-10 source audits before edits |
| S4.5--S4.7 Experiments | Blocked; no real experimental data present |
| S5 Conclusions | Placeholder |

## Canonical boundaries

- VC means role-defined validation compositions, not best alloys or global optima.
- Seven validation compositions are mainline: VC-1 to VC-6 and VC-S1.
- Ten REP records are derived T5/audit representatives, not manuscript mainline.
- T1--T4 are Pareto objectives; T5 is applicability-boundary evidence only.
- EL-good is a computational ductility-safety signal, not coating elongation.
- Phase-risk is a phase-compatibility response/risk signal, not phase fraction.
- SHAP is post-hoc surrogate attribution, not causal proof.
- Nominal composition is not actual coating composition.
- Experimental conclusions are blocked until true experimental files exist.

## Conflicts and state drift to resolve

1. **Fig.5 phase-risk endpoint conflict:** `s4_2_metric_lock_phase_micro_20260609` locks macro PR-AUC for phase-risk feature-optimization gain, while later Fig.5 plotting-layer records and active caption use micro PR-AUC.
2. **Material-pool snapshot vs active S4.4:** snapshot_20260608 marks S4.4 figure/table/prose pending, while active `04_results_discussion.tex` now contains S4.4 prose, Fig.8, Fig.9, and Table.
3. **Root control-file paths:** several requested control files are not present at root but are present in `material_pool_repository/snapshot_20260608/`.
4. **Extra PDFs already exist:** `main_elsevier_audit.pdf` and `main_elsevier_build2.pdf` are present from earlier builds. This takeover did not generate or remove PDFs.

## Protection status

No protected artifact was modified during takeover. No build, retraining, HPO, ranking overwrite, figure redraw, or manuscript-facing claim addition was performed.
