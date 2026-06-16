# S3.3 phase-risk micro-PR-AUC and Fig.3 update audit

Date: 2026-06-15

Scope:
- Updated S3.3 phase-risk primary metric wording from macro PR-AUC to micro-averaged PR-AUC.
- Updated only the Fig.3 phase-risk panel to the micro-PR-AUC metric.
- Preserved the existing Fig.3 visual template, layout, colors, fonts, sizing and the other five task panels.
- Per user instruction, computed audit-only micro-PR-AUC values for the previous six phase-risk model comparators when complete six-model micro values were not found in the existing source summaries.

Protection statement:
- No datasets were edited.
- No frozen model pipelines or saved model files were edited.
- No candidate predictions, T1--T5 scores, Pareto ranks, reference profiles or validation compositions were edited.
- No model refreeze or candidate screening rerun was performed.
- The audit-only phase-risk comparison used transient cross-validation fits and did not save fitted models.

Main outputs:
- `PHASE_SIX_MODEL_MICRO_PRAUC_SUMMARY.csv`
- `PHASE_SIX_MODEL_MICRO_PRAUC_PER_SEED.csv`
- `PHASE_SIX_MODEL_LABEL_PRAUC_PER_SEED.csv`
- `FIG3_PHASE_MICRO_VALUE_LOCK.csv`
- `FIG3_PHASE_MICRO_UPDATED_DATA.csv`
- `FIG3_PANEL_QA_CHECKLIST.csv`
- `rebuild_fig3_phase_micro_prauc.py`
- Updated formal Fig.3 files in `manuscript/latex/figures/fig3/`.

