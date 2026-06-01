# 02_HPO_EXCLUSION_POLICY.md — HPO Exclusion from Manuscript-Facing Workflow

## Current HPO status

Derived Optuna-style HPO was executed as a runtime-controlled derived audit under `_ml_hpo_gap_closure_v1`. It tuned 5 tasks (HV regression, HV-high, YS-high, UTS-high, EL-good) using a different CV protocol than the frozen baseline. Phase-risk was skipped. Outputs exist under `_ml_hpo_gap_closure_v1` and `reports/derived_ml_hpo_v1`.

## Policy: HPO is excluded from manuscript-facing workflow

### Forbidden uses

Do not use HPO to:
- claim model improvement over frozen baseline;
- refreeze models or replace mainline artifacts;
- change candidate or validation-composition ranking;
- support manuscript conclusions about model performance;
- appear in Methods section 3.2 (Feature-optimized surrogate modelling);
- appear in Results section 4.2 (Screening performance of feature-optimized models);
- appear in SI as mainline evidence.

### Allowed uses (with explicit user authorization only)

- Read-only historical audit reference;
- SI robustness note IF user explicitly authorizes, and ONLY with the explicit boundary: "derived HPO used a different CV protocol and does not replace frozen mainline results."

### If HPO folders are opened

They must be treated as historical audit material. Any output citing HPO must include the protocol-warning boundary from `_ml_hpo_gap_closure_v1/12_HPO_RESULT_INTERPRETATION_BOUNDARY.md`:
"Baseline sealed_metric and HPO CV metric are marked derived_not_same_protocol; comparison must be cautious."

### Rationale

1. HPO used a different CV protocol — not comparable to frozen baseline
2. HPO was a gap-closure audit, not a mainline replacement
3. Including HPO in manuscript would create a dual-mainline appearance
4. The frozen mainline is the single source of truth for manuscript model evidence
