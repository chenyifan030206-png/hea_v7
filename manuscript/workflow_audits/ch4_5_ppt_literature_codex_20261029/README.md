# Section 4.5.1–4.5.4 supplemental literature and PPT evidence audit

Date: 2026-10-29. Planning only. Parent: `04eff0e07c6a45ebdc387dc5138adba188a4d68d`, branch `planning/ch45-ppt-four-subsections-20261029`, incorporating PR14's 37-paper pool.

## Scope and actual outcomes

- Read all five supplied handoff documents, project evidence/discovery rules, latest handoff, PR14's six required source tables, and original nine-slide `10.08.pptx` native text/tables.
- Independently checked the 16 supplied supplemental DOI identities against Crossref/publisher identities and the actual current Chapter1–3 bibliography. **16 distinct new candidate papers; zero overlap with either 34 Chapter1–3 papers or PR14's 37. No additional paper was added merely to increase the count.**
- **3/16** meet the year-explicit official 2025 JIF gate: N01 Nature Materials 38.0; N07 Nature Communications 18.1; N11 npj Computational Materials 13.1. **13 remain JIF-unverified, not rejected as low-impact.** ScienceDirect values lacking an explicit metric year and third-party lists were not counted.
- **4/16 new L3 claim-specific full-text reviews:** N01, N07, N08, N11. N11 is simulation, not experiment. N08 is a legal accepted manuscript and remains JIF-pending. Reused PR14 A04 is L3 but is not a new acquisition or new paper. External quantitative L4 approvals: zero.
- The requested priority-eight L3 target **was not met**: only N01/N07 of that subset passed. Partial publisher results, metadata-only API responses, restricted manuscripts and abstract-only pages were not relabeled full-text verification. Exact holds are in `FIGURE_LEVEL_EVIDENCE.csv` and `GAPS_AND_STOP_REASON.md`.
- Three unapplied, metadata-verified BibTeX proposals satisfy both the official-JIF and specific-L3 gates. They have not been added to the manuscript bibliography.
- One-hop references: 307 unique DOI edges, all backward. Bounded forward requests failed or yielded no usable response; this does not establish absence of citations. No bibliography expansion was inferred from graph edges alone.

## Read the outputs

1. `PPT_TO_FORMAL_OUTLINE.md`: PPT headings map only to **4.5.1–4.5.4**, not existing manuscript 4.1–4.4.
2. `NEW_CANDIDATES_JIF_AND_DOI.csv`: all authors, dates, journal/volume/pages, DOI, access/evidence/JIF gates, material/process and limitations.
3. `FIGURE_LEVEL_EVIDENCE.csv`: actual full-text locators and explicit unverified figure leads. Four rows are L3; the rest are holds, not eight claimed completed full-text audits.
4. `SECTION_4_5_CLAIM_SOURCE_MATRIX.csv`: internal observations versus external mechanism context and unsupported extensions.
5. `DATA_DEFINITION_MISMATCHES.csv`: original Jiangxi reports resolve the preliminary elongation-version mismatch; hardness selection remains partly unresolved.
6. `B2_RISK_CONDITIONALITY.md`, `GAPS_AND_STOP_REASON.md`: limitations and stop decisions.
7. `BIB_PROPOSALS_UNAPPLIED.bib`, `BIB_HELD.csv`: three cleared proposals and thirteen held candidates.
8. `SEARCH_LOG.csv`, `REFERENCE_GRAPH_SUPPLEMENT.csv`, `SUPPLEMENT_LOOKUPS.csv`, `LEGAL_ACCESS_ATTEMPTS.csv`: bounded search/access history.
9. `SOURCE_TRACE_MAP.csv`, `PROTECTED_BEFORE.csv`, `PROTECTED_AFTER.csv`, `PROTECTED_ARTIFACT_CHECK.md`: source identities and task-boundary protection.

`FULLTEXT_ACQUISITION.csv` records retrieval status before human claim review; the reviewed decisions are in `FIGURE_LEVEL_EVIDENCE.csv`. `METADATA_VERIFIED.csv` retains Crossref's generic publication date; the normalized issue year and online date are separated in the final candidate table (notably N01 online2017/issue2018, N11 issue2026).

## Data conclusions, without changing data

Jiangxi instrument report p.1 row1 for A/B/C/D gives fracture engineering strains 26.61/0.60/8.69/42.83%, matching PPT slide3. Old A strain75.59391% is from a different laboratory version previously marked invalid for quantitative comparison; it is not the final Jiangxi value. Each current report exposes one traceable valid specimen result. No extra replicate was invented.

A hardness376.77 in the PPT versus registered20-indent mean378.935 remains a selection/provenance question. B472.60 agrees with the existing ten-indent registration. C399.92 and D288.44 remain PPT-level values without cleared fixed-point statistics in the reviewed inventory. No hardness points were recounted, digitized or corrected.

## Permissions and protection

Only this new audit and an administrative handoff bullet were prepared. No formal LaTeX, BibTeX, PDF, figure, model, score, candidate rank, previous audit or original experiment was changed. No manuscript build, SHAP calculation, model fit, candidate selection, hardness recount, curve recomputation or repeat-experiment task occurred. All experiments are treated as completed; remaining gaps concern evidence access, definitions and mapping.

Legal article PDFs/HTML, extracted full text and article-page renderings stay in ignored `.local_sources/`; no licensed article bytes or article screenshots are committed. Article links and SHA256 allow local verification. Public literature requests use fresh unauthenticated requests and never receive GitHub credentials.

Submit as a separate Draft PR against the supplied planning branch. Do not merge, apply citations or write Section4.5 without author review. The evidence package is complete as a bounded audit, not a claim that every requested full-text gate is cleared.
