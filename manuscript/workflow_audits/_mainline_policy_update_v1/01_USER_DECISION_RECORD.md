# 01_USER_DECISION_RECORD.md — User Decisions Codified

## Decision 1: Remove HPO as manuscript-facing workflow line

**Rationale:** HPO was only an internal attempt at hyperparameter optimization using a different CV protocol. It cannot replace the frozen mainline. HPO outputs must not appear in manuscript Methods, Results, Discussion, or SI.

**Policy:** HPO folders are historical audit material only. Open only for read-only reference. Do not cite HPO results as mainline evidence.

## Decision 2: Remove old mainline / old candidate route completely

**Rationale:** The old route was an internal trial only. The manuscript must not discuss old mainline vs new mainline or use the old route as a comparator. The manuscript should read as if the current unique mainline is the only designed workflow.

**Policy:** Old CAND, REP-CAND, benefit-forward comparator, and any prior candidate-ranking experiments are internal exploration history. Forbidden from manuscript-facing prose, figures, tables, captions, section titles, and SI.

## Decision 3: Preserve only one active manuscript-facing mainline

**The unique mainline:**
Multi-objective collaborative screening framework → feature-optimized surrogate evidence from frozen artifacts → validation-composition prioritization → validation compositions → laser-cladding validation → coherent nanoprecipitation-mediated strengthening path

**Policy:** All future manuscript writing must follow this single mainline. No alternative paths, no historical comparisons, no "we also tried X."

## Decision 4: Investigate hyperparameter recovery as read-only provenance

**Rationale:** Original tuning hyperparameters are not fully preserved as a clean final artifact. Recovery is needed for documentation (SI robustness), but must not change results or trigger retraining.

**Policy:** Read-only inspection only. No training, no HPO rerun, no model saving, no ranking changes without explicit user approval. Any future recovery outputs go to dedicated audit directories labeled `derived_recovery_only_not_mainline`.
