# hea_v7 manuscript workspace

This workspace contains the safe LaTeX skeleton and writing protocols for the hea_v7 manuscript. It is separate from scientific artifacts and must not modify datasets, releases, feature views, benchmarks, deployment outputs, or candidate-ranking files.

## Framework_v2_final
1. Introduction
2. Multi-objective collaborative screening framework
3. Materials and Methods
4. Results and Discussion
5. Conclusions

## Main storyline
The manuscript centers on a multi-objective collaborative screening framework for FeCoNiCrAlTi validation-priority composition discovery. Feature optimization supports implementation strength but is not the entire paper storyline.

## Workspace layout
- `latex/`: journal wrapper files, section placeholders, table placeholders, styles, and bibliography.
- `manuscript_guidelines.md`: writing scope and claim boundaries.
- `section_writing_protocol.md`: section-by-section drafting protocol.
- `figure_style_guide.md`: figure preparation rules.
- `forbidden_wording.md`: prohibited and replacement wording.
- `latex_build_rules.md`: safe build rules.

## Protection boundary
This folder is for manuscript preparation only. Scientific artifacts remain read-only unless the user explicitly authorizes a separate scientific workflow.

## Mandatory literature-pool-first collaboration workflow (author-approved 2026-11-09)

This workflow applies to **every future HEA_v7 manuscript section** and to major reference additions. The current active project handoff and user-approved scientific conclusions take precedence over historical examples or stale mechanism assumptions in old planning files.

**Stage 1 — ChatGPT initial research and GitHub intake**
1. Read `AGENTS.md`, `manuscript/PROJECT_HANDOFF_LOG.md`, current subsection, preceding/following subsection, reference library, and applicable `manuscript/skills/` plus `manuscript/latex/drafts/_writing_training/` before defining the scientific question.
2. Build the **scientific argument chain first**. Research genuine sources through publishers/DOI/Crossref/indexing services. Record actual materials, methods, measured/modelled findings, DOI, publication data, and evidence-reading level; do not manufacture specifics.
3. For **each paper**, record a concise, testable *key claim*, what exactly the paper supports, the planned paragraph/function, and the *claim boundary*. Distinguish specific author-study evidence from generalizable conclusions.
4. Deduplicate against all citations in preceding manuscript sections, by **DOI and citation key**. Prefer relevant unused papers for the new section, and justify unavoidable reuse.
5. **Push the initial literature pool and research findings to the corresponding GitHub `manuscript/material_pool_repository/literature_pools/<section>_<date>/` on a protected task branch.** Include `REFERENCE_POOL.csv`, `CLAIM_EVIDENCE_MAP.md`, `VERIFICATION_NOTES.md`, draft-only BibTeX (when justified), and a Codex handoff. Update the repository index. Do not yet modify official `sections/*.tex` or the official bibliography.

**Stage 2 — Codex expansion and audit**
6. Provide a **one-copy, self-contained Codex instruction** pointing at the exact repository, branch and pool directory. Codex first reads project `AGENTS.md`/handoff, this README, `manuscript/skills/literature_round_protocol.md`, `manuscript/latex/drafts/_writing_training/CODEX_SECTION_DRAFTING_PROTOCOL.md`, `CITATION_DISCIPLINE_RULES.md` and `HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md`.
7. Codex searches additional papers to close concrete claim gaps; verifies titles, authors, years, DOI, journal, experimental/model context, quantitative outcomes, and exact support; rechecks keys and DOI duplicates; writes a row-level source/citation audit and paragraph-level evidence map. Entries based only on abstracts must remain labelled **abstract_checked**, not **full_text_checked**. Metadata verified does not equal a verified scientific claim.
8. Codex **pushes its additions, checks and review outputs to the same GitHub task branch and updates an unmerged PR**. Preserve initial research, change logs and disagreement notes; do not silently replace claims or edit frozen models, data, figures, outputs, rankings, or official manuscript.

**Stage 3 — ChatGPT independent scientific and citation review**
9. After Codex uploads, ChatGPT fetches the actual branch/PR, checks **every paper and core claim independently**, reassesses argument flow, citations against the whole manuscript, source-to-claim alignment, and unresolved disagreements. Return a precise correction list to Codex if needed. No prose-finalization gate until scientific claims and bibliography are confirmed.
10. Mark each paper and claim as `pending` / `metadata_checked` / `abstract_checked` / `full_text_checked` / `claim_verified` / `rejected`, and record exact source URLs, relevant source passages or methods/results location, and reviewer verdict.

**Stage 4 — prose improvement and promotion**
11. **Only after the Codex pool passes independent review**, re-read the applicable writing skills and the author's approved Introduction language exemplar, build **paragraph cards** (function → concrete claim → figure/data → literature support → transition), then refine the **complete Chinese subsection** in `manuscript/latex/drafts/`, preserving its scientific argument and approved surrounding text.
12. Prefer **a specific general scientific conclusion + citation(s)** when summarizing several papers; use “author et al. + exact alloy/method/result” when a single study's distinctive evidence matters. Do **not** make every paragraph a list of who did what. Keep Chinese academic prose natural and restrained, with necessary technical detail and no formulaic translations, empty summary, or speculative mechanism claims.
13. Run BibTeX/LaTeX checks, rendered citation-order QA, figure/table/units and whole-section consistency audits; provide full draft first, then concise substantive changes and unresolved checks.
14. **Author approval is required before promoting the reviewed draft to official `manuscript/latex/sections/*.tex`, updating the live `references.bib`, merging a PR, or changing any protected artifact.** A green CI is repository hygiene, not proof of scientific validity.

### Literature pool locations and statuses

- Repository index: [`manuscript/material_pool_repository/MATERIAL_POOL_REPOSITORY_INDEX.md`](material_pool_repository/MATERIAL_POOL_REPOSITORY_INDEX.md)
- Current 4.4 pool: [`s4_4_candidate_prioritization_20261109`](material_pool_repository/literature_pools/s4_4_candidate_prioritization_20261109/README.md)
- The material-pool repository and frozen research snapshots remain distinct: **new literature-review files are additive and must not overwrite historical snapshots or frozen experimental evidence**.

### Mandatory source and writing rules

- `manuscript/skills/literature_round_protocol.md`
- `manuscript/section_writing_protocol.md`
- `manuscript/latex/drafts/_writing_training/CODEX_SECTION_DRAFTING_PROTOCOL.md`
- `manuscript/latex/drafts/_writing_training/CITATION_DISCIPLINE_RULES.md`
- `manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md`
- `manuscript/PROJECT_HANDOFF_LOG.md` (current active A–D and experimental-feedback rules)
