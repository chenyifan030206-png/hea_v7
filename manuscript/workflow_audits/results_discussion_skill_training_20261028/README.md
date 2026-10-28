# Results and Discussion quantitative writing Skill — evidence and handoff, 2026-10-28

## Task
User requested a reusable skill for HEA_v7 Section 4, combining prior project Skills, actual user-uploaded papers (prefer MSEA), official publisher requirements, the author's confirmed Chinese prose, and the current manuscript logical framework.

## Read / evidence
- Current repository: `AGENTS.md`, `manuscript/PROJECT_HANDOFF_LOG.md` (latest §§1A,1E), `manuscript/latex/sections/04_results_discussion.tex`, planning document `final_manuscript_framework_vc_mainline.md`, and user-approved 3.4/3.5 PR drafts.
- Existing Codex `hea_manuscript_writer`, `local_skills/hea-v7-literature-writing-audit/SKILL.md` with low-AI and quantitative Methods references, `NATURE_STYLE_NARRATIVE_RULES.md`, `CITATION_DISCIPLINE_RULES.md`, `CODEX_SECTION_DRAFTING_PROTOCOL.md`.
- Installed style skill `skills://plugins/writing-style/write-like-me/skill.md`: use supplied user-authored prose preferentially to match style; do not substitute assistant-sounding prose. No extra user documents were retrieved.
- Publisher sources: official Elsevier MSEA scope https://shop.elsevier.com/journals/materials-science-and-engineering-a/0921-5093 ; generic Elsevier author guide https://www.elsevier.com/subject/next/guide-for-authors ; Elsevier science-writing advice https://www-prod.elsevier.com/connect/11-steps-to-structuring-a-science-paper-editors-will-take-seriously .
- Eight distinct user-uploaded English benchmark papers from 2019–2026 (two MSEA, others Acta, JAC, Materials Chemistry and Physics, npj Comput. Materials, Nature). Exact filenames/DOIs and examples: `BENCHMARK_PAPER_MATRIX.csv`; one same-publisher PDF duplicated and counted only once.

## Findings
The writing practice consistently makes critical *reported values* visible and links them to comparator/test state, then separates data-based observations from interpretation. The selected paper sample shows useful reporting pairs (MSEA EL: R² 0.938 / RMSE 4.76%; YS: R² 0.858 / RMSE 184.82 MPa; another MSEA alloy UTS 1058.1 MPa / El 18.5%; JAC UTS 728±3 MPa / El 13.9±0.2%). These are external examples, **not HEA_v7 outcomes**.

An exploratory 4-PDF token-scan was also calculated to quantify display density; results are subject to two-column PDF extraction and should NOT be used as writing quotas (see `BENCHMARK_PAPER_MATRIX.csv` and `journal_benchmark_analysis.md`).

## Chinese-language source boundary
Current accessible attached PDF articles are in English. No matching *Chinese-language journal article* was found among these mounts. The user-requested Chinese style was grounded in their actual approved 3.4/3.5 and already drafted Section4 text; this is accurately labeled “project Chinese prose”, not fictitious Chinese-journal excerpts.

## New outputs
- `local_skills/hea-v7-results-discussion-writing/SKILL.md` and four detailed references.
- Mirrors `.agents/skills/hea_results_discussion_writer/SKILL.md` and `.claude/skills/hea_results_discussion_writer/SKILL.md`.
- `manuscript/latex/drafts/_writing_training/HEA_V7_RESULTS_DISCUSSION_RULEBOOK.md`.
- Audit: this README, `BENCHMARK_PAPER_MATRIX.csv`, `SOURCE_TRACE_MAP.csv`.

## Protected project state and pending checks
No active manuscript 04/03, source citations, reference bibliography, figures, experimental raw data, frozen models, T1–T5 scores/ranks, or candidate selection was changed. The skills branch stacks above unmerged PR #2; a separate draft PR is expected, no automatic merging of PR #1/#2. Full LaTeX compilation is not relevant for skill-only Markdown changes and has **not been run**. Known issues outside task: parent bibliography conflict markers and uncorrected existing Section4 historical text. Any Section4 chapter writing in future must reopen current raw result data and obey the GO/PROVISIONAL gate.
