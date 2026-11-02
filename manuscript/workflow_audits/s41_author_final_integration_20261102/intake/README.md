# §4.1 Author-locked integration handoff (2026-11-02)

**Status:** CODEX_HANDOFF_PREPARED. Author explicitly requested the Codex formal writeback phase. This branch contains ONLY instructions, author text, TeX-ready copy, and unapplied BibTeX proposals. It does **not** integrate/compile the official manuscript.

**Source lineage:** The handoff branch is derived from PR #23 commit 450059eae8faf8579eb9b65fdcc84c1871b589ed, which provides six frozen data/release CSVs. PR #22 (writing README) is separate and unmerged. Latest local formal manuscript remains the source of truth when applying changes.

## Open files in order

1. [CODEX_IMPLEMENT_SECTION_4_1.md](CODEX_IMPLEMENT_SECTION_4_1.md) — complete executable instructions: skills, source-protection, claim/citation audit, §4.1 exact hunk, actual serial XeLaTeX/BibTeX, PDF page checks, LFS upload, new Draft PR and final deliverables.
2. [AUTHOR_4_1_AS_SUBMITTED.md](AUTHOR_4_1_AS_SUBMITTED.md) — user's five paragraphs copied as submitted. Do not replace with an earlier candidate.
3. [SECTION_4_1_TEX_PREPARED.tex](SECTION_4_1_TEX_PREPARED.tex) — accurate five-paragraph manuscript text with legitimate TeX labels and minimal technical/grammar corrections. Keep the existing single figure4 input.
4. [RICKMAN_NEW_BIB_PROPOSALS_NOT_APPLIED.bib](RICKMAN_NEW_BIB_PROPOSALS_NOT_APPLIED.bib) — two publisher-verified entries to add ONLY after all-bib DOI deduplication.

**Approved scope:** Active Section 4.1, 2 verified missing references when needed, genuine compiled PDF, audit and handoff log. Do not alter Section 4.2+, Section 1–3, images, raw data, ML, SHAP, Pareto, A–D measurements. Existing Figure 4 and its placement must be inspected, not blindly replaced by a newer chat screenshot.

**Audit gates:** 8 citation keys total; actual PDF reference numbers after BibTeX; current Figure4a must be checked for prior global task-membership dedup error; user's closing inference about improved model interpretability must be science-checked and documented without automatic author-text replacement.

**Next step:** Hand CODEX_IMPLEMENT_SECTION_4_1.md to Codex running on the LOCAL formal repository. Codex must carry out the actual changes, compile fresh PDF, inspect pages and submit a separate unmerged Draft PR. No compilation or QA is claimed by this preparation PR.
