# Methods 3.1 Seal Audit

## Section Function

Methods 3.1 should explain the data foundation and task-role design that implement the conceptual framework from Section 2. It should describe record sources, harmonized task labels, task roles, and evidence boundaries without entering feature optimization, model training, candidate scoring, or experimental validation.

## Seal Status

**YELLOW**

## One-Sentence Judgment

Methods 3.1 is logically necessary and evidence-supported at the audit level, but it should not be prose-sealed until a compact task-role table and SI placement for release/label statistics are approved.

## Logic Validity

- Necessary after Section 2: yes.
- Section 2 defines conceptual signal roles; Methods 3.1 must explain how those roles are implemented through released task datasets and labels.
- Available evidence supports the section: performance release summary, phase release summary, release quality audit, model composition artifact, and verified bibliography.
- The section can safely state task-role design and screening-level label support.

## Weak Or Unreasonable Points

- The formal `08_CLAIM_BOUNDARY_AND_FORBIDDEN_WORDING.md` file is missing.
- `source_snapshots/references.bib` is missing, so `manuscript/latex/bib/references.bib` is the only verified bibliography source.
- A final main-text/SI decision is still needed for label counts, positive ratios, and release QA details.
- `reports/task_deployment_role_policy.csv` appears to reflect a deployment-policy artifact and should not override the current `feature_optimized_mainline_final_innovation_seal` model composition.

## Overlap With Section 2 / 3.2 / 4.1 / 4.2

- Overlap with Section 2: avoid repeating framework philosophy; Methods 3.1 should focus on data/task implementation.
- Overlap with 3.2: avoid feature subsets, feature optimization, model classes as training details, hyperparameters, and model fitting protocol.
- Overlap with 4.1: avoid presenting data adequacy as a result; keep counts and QA details concise or SI-bound.
- Overlap with 4.2: do not report performance metrics or compare models.

## Missing Evidence

- final approved Methods 3.1 task-role table.
- formal claim-boundary file if it exists elsewhere.
- paragraph-level citation map for Methods 3.1.
- SI table plan for full release counts, threshold QA, duplicate-group QA, and phase-label QA.

## Final Recommendation

Proceed to skeleton-level Methods 3.1 planning. Keep the main text limited to curated data foundation, task-label construction, and task-role mapping. Put full release/label statistics and QA details into SI or Results 4.1. Do not write final prose yet.
