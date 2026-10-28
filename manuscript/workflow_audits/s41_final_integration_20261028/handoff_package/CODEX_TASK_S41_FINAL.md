# Codex execution — author's final Section 4.1, bibliography and full PDF

Repository: `chenyifan030206-png/hea_v7`
Read directly from branch: `handoff/s41-codex-final-20261028`
Parent: `review/s41-figure-led-20261028` (Draft PR #5; not merged).
This file is the instruction. All required source files are in this repository. Do not request attachments.

## Author-controlled input
The ONLY approved Section 4.1 text is `manuscript/latex/drafts/ch04_s41_codex_final_handoff_20261028/AUTHOR_APPROVED_SECTION_4_1.tex`.
This file includes the exact single requested English-to-Chinese translation and LaTeX conversions. Older Section 4.1 drafts are superseded. Preserve all five paragraphs, order, language, quantitative values, and scientific interpretations. Do not rewrite for style or add references.

## Read first
Read `AGENTS.md`, latest `manuscript/PROJECT_HANDOFF_LOG.md`, `.agents/skills/hea_manuscript_writer/SKILL.md`, `local_skills/hea-v7-results-discussion-writing/SKILL.md` and every relevant reference, `local_skills/hea-v7-literature-writing-audit/SKILL.md` and its low-AI/style/citation guides, `manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md` and `CODEX_SECTION_DRAFTING_PROTOCOL.md`. Read the full Section 3.4/3.5, current Section 4 and final local manuscript before changing active source.

## 1. Integrate exactly one subsection
Target: `manuscript/latex/sections/04_results_discussion.tex`.
Replace only the span between `\subsection{Data adequacy and task-role support}` and the next `\subsection{Feature-optimized surrogate performance and final out-of-fold diagnostics}`, excluding the latter heading. Preserve `\section{Results and Discussion}` and every byte in 4.2–4.7. Insert the author-approved text from the file above; ensure the Figure 4 `\input{figures/fig4/fig4_data_task_role}` occurs once and only once. Preserve the existing automatic `\label{subsec:data_task_role}` and `\ref{fig:data_task_role}`.
The author's local Windows formal manuscript is newer than older GitHub snapshots: compare and patch ONLY subsection 4.1; do not wholesale overwrite its other edits.

## 2. Bibliography: source identity, not presence of keys
Read `BIBLIOGRAPHY_VERIFICATION.csv` in this directory and independently confirm key claims at journal/publisher DOI pages. Keep keys in the author's body `SmallDataMaterialsML2023`, `Alvi2025_UncertaintyAwareHEA`, `CompositionHardnessHEA2023`, `Liu2025_MLCladdingStrengthDuctility`, `Guo2025MLPhaseFramework`, `Wu2025GANPhasePrediction`, `B2AnalyticalParameterHEA2025`. Correct inaccurate author/title/year/DOI metadata for the last four as needed, with a limited audited BibTeX diff.
Do not cite the unverified `CoFreeHEAPhaseML2025` entry. Previous local formal paper printed [47–50], but those are NOT stable citation IDs. Allow BibTeX to compute current numbers; report each final rendered citation number and DOI. Do not substitute a different article under an old key. Existing `references.bib` has historical conflict markers: back it up and resolve any required bibliography cleanup in a separate clear diff; do not call it a new PR regression.

## 3. Source/wording blockers: audit before deciding
The plotted Figure 4a shows FIVE legend groups for SIX surrogate tasks because two hardness tasks share input records. The v4 plotting script globally drops duplicate compositions before assigning plotting task; shared-membership medians/quantiles may be biased, and Ti=0 rows lack Al/Ti. Audit actual Figure 4a and script in `manuscript/workflow_audits/s4_1_fig4_dataset_coverage_final_v4/`. Do not claim the full-task distribution is verified until corrected. Record any proposed redraw separately; protect original releases/figures unless explicitly authorized.
For `27.5\% 的工作阈值附近具有较充分的样本密度`, check the actual Figure 4b neighborhood in raw EL data and report n/window; if unprovable, flag it rather than inventing counts. Check whether `多目标任务学习` might misleadingly suggest jointly trained multi-task models rather than separate surrogates and multiobjective screening. Do not silently rewrite the approved wording; propose the smallest evidence correction when needed.

## 4. PDF figure and table QA
Figure wrapper: `manuscript/latex/figures/fig4/fig4_data_task_role.tex` uses a full-width `figure*` and `figures/fig4/fig4.png`. Check panels (a,b,c), five-group legend, axes, percentile bands, strength/ductility thresholds, phase labels, chord links, Chinese layout and entire English caption. In two-column PDF, ensure the float appears near its first 4.1 mention and is not stranded in the middle of 4.2. Do not change `figure*` into single-column. Confirm unaffected Figure 5/6, 3.4 weight Table 3 and 3.5 composition Table 4, and unique references/labels.

## 5. Build / deliver
Run full formal LaTeX pipeline `xelatex -> bibtex -> xelatex -> xelatex` (or equivalent project latexmk). Open and visually inspect the PDF; log page count, physical Figure 4 location, Figure 5/6 and Table 3/4 locations, undefined citations, duplicate labels, new overfull/underfull boxes and blank pages. Preserve frozen models, candidate scores/rankings, experimental originals and all other manuscript sections. This task does not authorize merging any PR.
Write evidence and DOI audit, source-to-claim matrix, author-baseline textual diff, rendered image/page QA, and build logs in `manuscript/workflow_audits/s41_final_integration_20261028/`; update handoff; submit a reviewable PR. Report actual changed files, commit, PR link, true compiled reference numbers, build status and open evidence issues. Do not claim compilation, journal verification, or source repair if not done.
