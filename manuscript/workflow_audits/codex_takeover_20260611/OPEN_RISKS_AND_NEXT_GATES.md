# Open Risks and Next Gates

## Immediate risks

1. **S4.2 Fig.5 metric conflict:** metric-lock report says phase-risk feature-optimization gain should use macro PR-AUC; later plotting-layer alignment and active caption use micro PR-AUC. Resolve before any S4.2/Fig.5 text or caption work.
2. **S4.4 active-TeX drift:** active `04_results_discussion.tex` contains S4.4 prose and active Fig.8/Fig.9/Table, while older material-pool snapshot marks S4.4 pending. Reconcile active TeX with 2026-06-10 S4.4 lineage/source audits.
3. **Experimental sections blocked:** S3.5 and S4.5--S4.7 cannot make real experimental claims until process details, actual composition, XRD, microscopy, hardness, and tensile data exist.
4. **T1--T5 normalization bounds:** exact robust percentile bounds remain undocumented in the material-pool pending ledger.
5. **Candidate-space implementation verification:** candidate count and constraints are reported as pass in registry/consistency checks, but script constraint logic still needs verification if S3.4 methods are challenged.
6. **Forbidden manuscript-facing terms:** active Fig.3 caption contains internal terms such as deconflicted, greenleaf, and dummy. This should be audited before final manuscript-facing polish.
7. **Extra PDFs:** `main_elsevier_audit.pdf` and `main_elsevier_build2.pdf` are present from earlier builds; final output policy allows only default `main_elsevier.pdf` to be retained after final cleanup.

## Recommended next task

Perform a focused S4.4 consistency audit against active `04_results_discussion.tex`, Fig.8, Fig.9, Table `tab:validation_compositions`, and the 2026-06-10 S4.4 lineage/source audit tables. The goal should be verification only first: confirm all numbers, VC labels, roles, Pareto/profile/domain statements, and captions match sources before any prose polishing.

## Gates before manuscript-facing edits

- Read relevant source/audit package immediately before editing.
- Write a task-specific audit and source trace map for any numerical or citation-bearing change.
- Update `PROJECT_HANDOFF_LOG.md` after the task.
- Do not compile unless explicitly authorized or required by the next task.
