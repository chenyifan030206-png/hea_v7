# Source, precedence and release gates — HEA_v7 Section 4.1

## File precedence
1. `AUTHOR_APPROVED_SECTION_4_1.tex` (author's complete approved 4.1, immutable handoff baseline; SHA-256 expected from original attached artifact: `5e7db7253f5b1306ee42a7bc754d12e03a80c09b91e6d0549f32e494e8b13e4d`).
2. `CODEX_TASK_S41_FINAL.md` (specific authorized scope and full execution).
3. `BIBLIOGRAPHY_VERIFICATION.csv` (verified DOI/argument match and source fixes).
4. `local_skills/hea-v7-results-discussion-writing/SKILL.md` and existing project manuscript Skills.
5. Current local formal manuscript, prior PR-based revision branch and historical manuscript plans.

The standalone source is exactly **1903 Unicode code points, 4127 UTF-8 bytes**. It contains the 4.1 heading/label, five prose paragraphs, a SINGLE Figure 4 include, and seven citation keys organized into three cite groups. Its author-facing wording must not be overwritten by older drafts.

## Repository source and scientific audits
- Active manuscript insertion target: `manuscript/latex/sections/04_results_discussion.tex` (only 4.1; stop before 4.2).
- Original Figure 4 file: `manuscript/latex/figures/fig4/fig4.png`; LaTeX wrapper `manuscript/latex/figures/fig4/fig4_data_task_role.tex`; compiled Figure 4 reference visual `manuscript/workflow_audits/s34_final_integration_20261028/pdf_remote/page-10.png`.
- Figure generator: `manuscript/workflow_audits/s4_1_fig4_dataset_coverage_final_v4/plot_fig4_coverage_v4.py`.
- Tabular counts/limits: `manuscript/workflow_audits/s4_1_dataset_coverage_fig4_20260605/Fig4_source_task_counts.csv`; `Fig4_source_binary_label_balance.csv`; `Fig4_source_property_distributions.csv`; `Fig4_source_phase_label_prevalence.csv`.
- Prior review audit and repair plan: `manuscript/latex/drafts/ch04_s41_figure_led_review_20261028/REVIEW_AND_SOURCE_QA.md` and `FIG4A_PLOTTING_REPAIR_SPEC.md`.
- References source: `manuscript/latex/bib/references.bib`. Its historical Git conflict markers must not pass silently into a release.
- Never confuse six predictive tasks with five *displayed* Fig4a legend groups, or shared composition/indentation rows with independent experiments.

## Known unresolved science/formatting issues
- Figure4a v4 code makes a global distinct-composition selection before task-specific group assignment, potentially biasing curves for tasks sharing composition records. Full-nine-axis filtering may remove Ti=0 or undefined ratio cases. This problem must be checked against the final composite figure. **Do not silently modify frozen data or original figures**.
- The 27.5% elongation-threshold neighborhood concentration is not established by one global fraction. Audit the local distribution with an explicit window before asserting '较充分的样本密度'. Ask for author's explicit permission if the asserted phrase must change.
- Six task-specific models are not automatically a jointly trained multi-task learner; check the phrase '多目标任务学习' against Methods and implementation. Do not self-authorize a substantive rewrite.
- The legacy literal citation numbers [47–50] are NOT authoritative after BibTeX changes. The author baseline uses seven keys, with three verified alternatives in the phase paragraph. Never cite the unverified `CoFreeHEAPhaseML2025` key merely to restore four citations.
- Do not claim any new compilation, DOI corrections or figure repairs are completed merely by staging this handoff.

## Protected content
The author requested only Section 4.1; everything in 4.2–4.7, Methods 3.4/3.5, frozen ML artifacts, candidate scores/ordering, experiments, images and source data is protected. Bibliography edits must be minimal, fully source verified, and auditable. Keep all existing PRs unmerged until separately approved.

## QA report requirements for Codex
Report source diffs, per-DOI identity and whether each supports its actual sentence, actual resolved bibliography numbering, Figure4 physical page/legibility/adjacent sections, Table3/4 and Figure5/6 integrity, full XeLaTeX build status, warnings, and every unverified statement.
