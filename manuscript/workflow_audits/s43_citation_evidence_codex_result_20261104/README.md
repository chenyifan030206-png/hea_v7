# Issue36 / PR37: Section4.3 citation research and author review

Date:2026-11-04. Status **WRITING_IN_REVIEW / CITATION_SCIENCE_PENDING**. Pinned handoff 51b2efbc6a5f6e52ea30e6543a1591924c359dab; author baseline PR33 3051ca2b90e9b0af4f4b2577fd0b5de53419c66d.

## Delivery and actual outcome
- [Complete author review](SECTION_4_3_FULL_AUTHOR_TEXT_WITH_VERIFIED_CITES.md): all10 prose paragraphs plus heading retained; no omitted body. The source contains11 blocks including heading, not11 natural prose paragraphs.
- All15 original published identities verified (14 DOI papers and one official NeurIPS paper); all29 appearances assessed individually. Ten original sources reviewed at L3; four remain primary/institutional abstract-only L2; An is identity plus secondary abstract, not primary fulltext. **Seven original citation appearances remain PENDING**.
- G01: Yin2020, DOI10.1038/s41467-020-16083-1, CONFIRMED_L3 within random-FCC misfit/elasticity scope.
- G02: Zhang2026, DOI10.1038/s41524-025-01942-6, CONFIRMED_L3 within modeled pinning/CRSS scope.
- G03: **PENDING**, explicitly retained in full text. Yue fulltext unavailable; Lu is a fully read but different feedstock/aging study, not silently substituted. [Author scope option](G03_SCOPE_REPAIR_OPTION_UNAPPLIED.md) remains unapplied.
-17 review citation keys/31 appearances;18 identity records including nonadopted Lu. Twelve identity-verified BibTeX proposals only; no formal bibliography write. Every JIF2025 check remains PENDING, no invented impact metric.

## Minimal edits and evidence
Seven localized evidence-scope repairs (Lee method, Liang BCC boundaries, Feng cyclic crack scope, PRX chemical scope, NiAl-rich B2 observation) are explicit in [diff](AUTHOR_ORIGINAL_TO_CITED_DIFF.patch) and [reasons](MINIMAL_EDIT_REASONS.md). No free polishing, data changes, new A-D mechanism claims or figure-label invention. [Every original occurrence](CLAIM_BY_CLAIM_CITATION_VERDICT.csv), [reference library](VERIFIED_REFERENCE_LIBRARY.md), [fulltext locations](FULLTEXT_FIGURE_EVIDENCE_INDEX.csv), [gaps](G01_G03_BRACKET_CLOSURE.csv), [pending issues](PENDING_VERIFICATION.md).

## Source and duplication
Local latest main-file input graph used for pre4.3 comparison, not older GitHub chapters. Existing DOI keys reused; Varvenne shares Intro general strengthening mechanism and this overlap is disclosed. Two inserted sources are absent from active pre4.3 citations. Source/read logs, actual network attempts, citation graph, independent metadata and SHA256 are provided. Fulltext PDFs/HTML remain only in external cache; no copyrighted papers uploaded.

## Protection and checks
See PROTECTED_ARTIFACT_CHECK.md and QA_RESULTS.md:1494 protected hashes, original HEAD and index checked unchanged. Only this new audit directory added; original dirty checkout not switched/staged/committed. Formal TeX/Bib/PDF/Figure7/models/scores/raw experiments untouched. No compilation, retraining, new SHAP or candidate rerun. Root handoff protected; AUDIT_HANDOFF_RECORD.md is the task-local action record.

## Stop gate
New independent Draft PR only; no merge. Author reviews evidence-scope changes and pending primary fulltexts before any later formal writeback. No claim that all references are fulltext closed, no actual PDF numbering delivered.
