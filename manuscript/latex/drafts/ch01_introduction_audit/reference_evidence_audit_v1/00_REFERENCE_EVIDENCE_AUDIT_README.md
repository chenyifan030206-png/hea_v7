# 00_REFERENCE_EVIDENCE_AUDIT_README.md — Introduction Reference Evidence Audit v1

**Date:** 2026-05-19
**Task:** Strict Introduction reference-evidence audit. Classify each citation by the level of source support it provides for the exact claim it is attached to.
**Scope:** Audit only. No LaTeX section edits, no references.bib edits.

## Method

For every `\cite{}` cluster in `01_introduction.tex`, we:
1. Extract the exact sentence and claim
2. Identify citation keys
3. Classify evidence support level based on title, abstract, known findings, and project audit history
4. Flag weak or overbroad uses
5. Recommend minimal citation revisions

## Evidence classification levels

| Level | Definition |
|---|---|
| **FULLTEXT_CONFIRMED** | Full paper read; exact claim confirmed by paper's results |
| **ABSTRACT_CONFIRMED** | Abstract/title strongly supports claim; full text not independently verified |
| **TITLE_METADATA_ONLY** | Only title/metadata/DOI supports association; content not verified |
| **INDIRECT_SUPPORT** | Paper is topically relevant but does not directly evidence the specific claim |
| **UNSUPPORTED_OR_OVERBROAD** | Current sentence overreaches what the paper can support |

## Important caveat

This audit is performed **without** independent full-text access to the cited papers. Classifications are based on:
- Paper titles, journal prestige, and known findings in the field
- BibTeX metadata (author, journal, year, DOI)
- Prior project audit findings (direct system reference audit)
- General materials science knowledge about these well-known papers

Where full-text verification is needed, this is flagged under `06_FULLTEXT_ACCESS_GAPS.md`.

## Files

| File | Content |
|---|---|
| `00_REFERENCE_EVIDENCE_AUDIT_README.md` | This file |
| `01_INTRO_CLAIM_CITATION_MAP.csv` | Every citation cluster mapped to exact claims |
| `02_REFERENCE_BY_REFERENCE_EVIDENCE_CHECK.md` | Per-reference evidence assessment |
| `03_TITLE_ABSTRACT_VS_FULLTEXT_STATUS.md` | Summary classification table |
| `04_WEAK_OR_OVERBROAD_CITATIONS.md` | Flagged citation uses |
| `05_RECOMMENDED_CITATION_REVISIONS.md` | Minimal prose/citation revision proposals |
| `06_FULLTEXT_ACCESS_GAPS.md` | Papers needing full-text verification |
| `07_PROTECTION_CHECK.md` | Protected artifact confirmation |
| `SOURCE_TRACE_MAP.csv` | Source trace |
