# Section 3.4 Codex authoring handoff — 2026-10-28

## Objective
Prepare a concrete, reproducible, journal-standard Chinese Section 3.4 with two verified new method references, author-approved formulas, booktabs table, and four A–D current validation anchors. Codex is delegated the final edit, source reconciliation, bibliography addition, compile and audit.

## Files supplied
- \`USER_APPROVED_BASELINE_3_4.tex\`: complete working text for Codex to integrate, not yet accepted as active manuscript.
- \`CODEX_TASK_S34_FULL_WRITING.md\`: instructions Codex should run.
- This \`README.md\`: handoff/protection note.

## Files read for this handoff
- \`AGENTS.md\`, \`manuscript/PROJECT_HANDOFF_LOG.md\`
- \`.agents/skills/hea_manuscript_writer/SKILL.md\`
- \`local_skills/hea-v7-literature-writing-audit/{SKILL.md,references/low_ai_academic_style.md,references/methods_quantitative_reproducibility_standard.md}\`
- \`manuscript/latex/drafts/_writing_training/{HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md,CODEX_SECTION_DRAFTING_PROTOCOL.md}\`
- \`manuscript/latex/sections/03_materials_methods.tex\`, \`manuscript/latex/bib/references.bib\`
- \`manuscript/workflow_audits/methods_quantification_and_s34_draft_20261028/03_CANDIDATE_PRIORITIZATION_DRAFT.md\`
- \`configs/candidate_space.yaml\`, \`src/hea_v7/candidate_space.py\` (previously verified in conversation and codex must reopen)
- Earlier local author baseline \`hea_v7_section_3_4_revised.tex\` (read-only), latest author instructions and revisions in conversation.

## Known boundaries / unresolved issues
- Source grid count: 75,884 + one out-of-window quaternary reference = 75,885 unique rows.
- Independently computed tightened review-window count: 30,271. Does not imply rescoring frozen 75,885 candidate ranking.
- D composition exceeds tightened Ni/(Al+Ti) = 5.0; source role must be checked.
- GitHub AGENTS.md has historical coherent nanoprecipitation language, superseded by current handoff §1E. Never revive it.
- Source reference verification of two new DOI records is delegated to Codex before BibTeX edits.

## Source / build / protected artifact confirmation
This handoff **only adds a draft and task instructions**; active manuscript, bib, data, model, frozen ranking, SHAP, figures and experimental originals remain unchanged. No model training or ranking run; no LaTeX build in this handoff. Codex must perform build as part of its task.
