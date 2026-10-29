# Literature identity and claim audit — Chapters 1–3

Based on PR #7 head 23141552ddb8424596dc549f417fad95ca05ec5a. Review date 2026-10-29. Scope is 27 distinct citation keys used across the three named chapters (not all 98 global entries).

- `AUDIT_REPORT.md`: verified source identity, exact DOI fixes, claim-support boundaries and separate structural science warnings.
- `CITED_REFERENCE_IDENTITY_MATRIX.csv`: one row for each of 27 actual cited keys, with DOI, title, use, and update status.
- `CODEX_BUILD_AND_RELEASE_CHECKLIST.md`: Codex local formal source sync, compilation, DOI and PDF layout checks.

Repair diff includes only `manuscript/latex/bib/references.bib` and `manuscript/latex/sections/01_introduction.tex` for active scientific sources; this audit folder and `manuscript/PROJECT_HANDOFF_LOG.md` are provenance metadata. Ch2/Ch3, Ch4–5, figures and datasets were untouched.

Status: sourced metadata-and-claim review completed; fresh xelatex/bibtex compile, current reference numbering and rendered-PDF QA **pending**. All PRs remain unmerged. Do not silently promote the old Chapter2 seven-VC storyline, which contradicts the latest four A–D policy.
