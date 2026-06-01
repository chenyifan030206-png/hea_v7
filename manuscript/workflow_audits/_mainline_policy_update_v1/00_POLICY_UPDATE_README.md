# 00_POLICY_UPDATE_README.md — Mainline Policy Update v1

**Date:** 2026-05-19
**Task:** Update HEA_v7 project policy to formalize user decisions: HPO exclusion, old-route exclusion, unique VC mainline, hyperparameter recovery restrictions.

## User decisions codified

1. **HPO excluded** from manuscript-facing workflow — internal exploratory audit only
2. **Old route excluded** from manuscript-facing logic — no old vs new comparison
3. **One unique mainline** — multi-objective collaborative screening → VC → laser-cladding → coherent nanoprecipitation
4. **Hyperparameter recovery** — read-only provenance only; no training rerun without explicit approval

## Files updated

| File | Change |
|---|---|
| `CLAUDE.md` | Added: unique mainline policy, HPO exclusion, old-route exclusion, hyperparameter recovery policy |
| `manuscript/PROJECT_HANDOFF_LOG.md` | Added: mainline policy sections, updated Section 5 (ML status), recent action log |
| `.claude/skills/hea_claim_boundary_reviewer/SKILL.md` | Added: 5 new checks (HPO, old-route, multi-mainline, hyperparameter overreach) |
| `.claude/skills/hea_data_lookup/SKILL.md` | Added: HPO audit-only access, hyperparameter recovery rules |

## Audit files created (9)
Under `manuscript/workflow_audits/_mainline_policy_update_v1/`
