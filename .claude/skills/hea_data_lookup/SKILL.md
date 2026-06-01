# HEA Data Lookup Skill

Use this skill whenever a task asks for numbers, metrics, feature names, model results, OOF values, OOD values, candidate scores, composition tables, or experimental quantities.

Rules:

1. Never answer from memory.
2. Open the relevant audit package.
3. Record exact file paths used.
4. If a value cannot be found, report missing. Do not infer.
5. Create `SOURCE_TRACE_MAP.csv` for every data-bearing task.

Primary sources:

- `manuscript/workflow_audits/_ml_manuscript_data_package_v1/`
- `manuscript/workflow_audits/_ml_workflow_fact_extraction_v1/`
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/`
- `reports/derived_ml_gap_closure_v1/`
- `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/` — **historical audit only; not manuscript-facing**
- `reports/derived_ml_hpo_v1/` — **historical audit only; not manuscript-facing**
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/`
- `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/`
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/`
- `manuscript/workflow_audits/_rep_cand_v1_2_l12_strike_generalization_fallback/`
- `reports/derived_rep_cand_v1/`
- `manuscript/latex/planning/`

## HPO access policy

HPO folders (`_ml_hpo_gap_closure_v1`, `reports/derived_ml_hpo_v1`) may be opened only as historical audit unless user explicitly requests HPO analysis. HPO outputs are not manuscript-facing and must not be cited as mainline model evidence.

## Hyperparameter recovery policy

Hyperparameter recovery must prioritize read-only extraction from:
- frozen artifacts
- training scripts
- config files
- saved model objects (load with `.get_params()`, do not fit)
- existing tuning provenance logs

Do not rerun training or HPO unless explicitly approved.
Do not write recovered parameters into mainline results unless classified as frozen-artifact provenance.
Any derived recovery outputs must go to `manuscript/workflow_audits/_ml_hyperparameter_provenance_recovery_v1/` and `reports/derived_ml_hyperparameter_provenance_recovery_v1/` and be labeled `derived_recovery_only_not_mainline`.
