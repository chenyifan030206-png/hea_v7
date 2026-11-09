# Codex continuation — S4.4 literature-pool expansion and audit

**Repository**: `chenyifan030206-png/hea_v7`
**Branch to use**: `codex/s44-literature-pool-workflow-20261109` (already created and populated by ChatGPT)
**Pool**: `manuscript/material_pool_repository/literature_pools/s4_4_candidate_prioritization_20261109/`
**PR**: update existing unmerged draft PR for this branch; do not make a separate competing PR or merge it.

## Mandatory sequence

1. Check out the above exact branch. Read `AGENTS.md` and `manuscript/PROJECT_HANDOFF_LOG.md`, `README.md`, `manuscript/README.md`, `manuscript/material_pool_repository/MATERIAL_POOL_REPOSITORY_INDEX.md`, `manuscript/section_writing_protocol.md`, `manuscript/skills/literature_round_protocol.md`, `manuscript/latex/drafts/_writing_training/CODEX_SECTION_DRAFTING_PROTOCOL.md`, `CITATION_DISCIPLINE_RULES.md`, `HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md`, then the current ``3.3, 4.3, 4.4, bibliography and `manuscript/material_pool_repository/literature_pools/s4_4_candidate_prioritization_20261109/` files.
2. Before new papers, audit the **seven existing pool entries paper by paper**: DOI/URL/title/authors/year/journal/page range; accessible full text or abstract; alloy composition, fabrication, models/algorithms and actual results; whether each proposed **general claim** is supported; exact location in `4.4, non-duplicative use, and disallowed inferences.
3. Search additional high-quality, **relevant** publications specifically for uncovered points: Pareto role diversity and tradeoffs, screening under domain shift/extrapolation, representative near-neighbor perturbation experiments, distinct validation roles, material-specific multi-objective screening; prefer recent high-impact primary studies plus foundational methods where actually necessary. Do not pad the pool with decorative references. Search cited/citing papers of the verified core studies.
4. For every additional paper append a complete row to `REFERENCE_POOL.csv` and a detailed card to `CLAIM_EVIDENCE_MAP.md`: one key scientific point, actual material/method/outcome (quantitative only where verified), specific planned paragraph, whether to use summary statement + citation versus single-author case evidence, source pointer, claim limit and verification level.
5. Scan all `manuscript/latex/sections/*.tex` and `manuscript/latex/bib/references.bib` for previously cited DOIs/keys and whether the same argument has already been made. Deduplicate by DOI **and** key, not just author-year. Note previous paragraphs that would be repeated.
6. Reopen upstream frozen candidate screening and source figure generation before verifying `4.4 data, A–D versus seven upstream VCs, score/OD support and latest Fig. 8/9 labeling; record discrepancies only. Do not rerun or overwrite frozen scores. Explicitly investigate 75,885 source lineage, 30,271 review-window discrepancy and current `3.3 statement. No numerical evidence from the literature may stand in for our frozen data.
7. `references.bib` currently contains Git conflict markers. Propose a separate lossless repair diff and duplicate-key/DOI report, **but do not directly replace the live bibliography or edit official manuscript** without author approval. Bibliography candidates may be placed in the pool's draft-only .bib.
8. Deliver `CODEX_REFERENCE_DOI_AUDIT.csv`, `CODEX_CLAIM_SUPPORT_REPORT.md`, `CODEX_CITATION_DEDUP.md`, `CODEX_PARAGRAPH_CARDS.md`, `CODEX_FIG8_FIG9_SOURCE_QA.md`, `SOURCE_TRACE_MAP.csv`, `CODEX_REVIEW_SUMMARY.md` and any extended source BibTeX in this pool. At least each paper must have an evidence verdict and status, and each 4.4 paragraph needs concrete project/figure or literature support.
9. Push the additions **to this same branch**, update the unmerged PR and report branch commit SHA, PR URL, real CI state, exact files touched, remaining unresolved points, and all protected files confirmed unchanged.
10. **Stop before manuscript prose rewriting.** After reviewing the pushed evidence, ChatGPT will independently check your work and only then use the approved writing skills to produce the polished `4.4 draft. No change to `manuscript/latex/sections/04_results_discussion.tex` or `manuscript/latex/bib/references.bib` now.

## Prose citation style to apply to every claim card

- For a multiple-source regularity, write **a precise generalizable scientific conclusion followed by cited studies**.
- If citing a distinctive individual experiment, write **作者等 + the actual material/system + method + measured/predicted result**.
- Avoid sequences of “X et al. studied ... Y et al. studied ...”; avoid unsupported explanation, dense synthetic review paragraphs, generic significance claims, and past rejected phase-mechanism narratives.
- Remember A–D are the current experimental anchors, while seven upstream VCs must remain in provenance.

**Acceptance gate:** the task is *literature expansion + audit + GitHub PR push*, not final 4.4 manuscript promotion.
