# verify_citation_evidence command

Use this command before adding, changing, or defending manuscript citations.

Required steps:

1. Read `CLAUDE.md`.
2. Read `manuscript/PROJECT_HANDOFF_LOG.md`.
3. Use `.claude/skills/hea_citation_evidence_gate/SKILL.md`.
4. Extract citation-bearing sentences.
5. Classify evidence level per the evidence gate (FULLTEXT_CONFIRMED / ABSTRACT_CONFIRMED / TITLE_METADATA_ONLY / INDIRECT_SUPPORT / UNSUPPORTED_OR_OVERBROAD / NEEDS_FULLTEXT_BEFORE_USE).
6. Reject title-only overclaims.
7. Prepare an evidence table with: paragraph, sentence, claim, keys, evidence level, verdict, action.
8. Do not edit LaTeX unless explicitly authorized.
9. Do not edit `references.bib` unless metadata repair is explicitly authorized.
10. Update audit files and handoff log.
