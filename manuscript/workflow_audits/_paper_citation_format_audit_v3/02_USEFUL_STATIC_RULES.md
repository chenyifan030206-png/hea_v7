# 02_USEFUL_STATIC_RULES.md — Useful Static Ideas from PaperCitationFormat

## Rules imported into HEA_v7 skills

### 1. Claim-to-source mapping
For every citation, map the exact sentence claim to the exact source evidence. Never cite by topic proximity.

→ Adopted in `hea_citation_evidence_gate/SKILL.md`

### 2. Evidence classification levels
Classify each source by how directly its content was verified: full-text, abstract, title/metadata only, indirect, unsupported.

→ Adopted in `hea_citation_evidence_gate/SKILL.md`

### 3. No-fabrication policy
Never invent DOI, pages, authors, journal, year. Never fill missing metadata from AI summaries.

→ Adopted in both `hea_citation_evidence_gate` and `hea_reference_metadata_reconciler`

### 4. Missing-metadata visibility
Mark missing metadata fields explicitly rather than guessing or padding.

→ Adopted in `hea_reference_metadata_reconciler/SKILL.md`

### 5. Citation style / journal profile separation
Choice of citation style (numeric, author-year) is independent of evidence quality. Style formatting ≠ evidence verification.

→ Adopted as principle; Elsevier numeric style already configured in `main_elsevier.tex`

### 6. Do not pad citations
No mechanical three-reference clusters. Each citation must carry its weight.

→ Already in HEA_v7 writing rules, reinforced in `hea_citation_evidence_gate`

### 7. Do not cite based on title alone
A paper's title sounding related does not make it valid support for a specific claim.

→ Central rule in `hea_citation_evidence_gate/SKILL.md`

### 8. Cross-provider comparison
When searching for sources, compare metadata across providers and flag discrepancies.

→ Adopted in `hea_reference_metadata_reconciler/SKILL.md`

### 9. Evidence table for new sources
Every newly introduced source must be accompanied by an evidence table recording: claim, source, evidence level, verification method.

→ Adopted in `hea_citation_evidence_gate/SKILL.md` (Required output section)

## Rules already present in HEA_v7 (not imported — already native)

- No `.bbl` editing → `CLAUDE.md`, `check_references.md`
- No whole-bibliography reordering → `CLAUDE.md`
- Build after citation edits → `CLAUDE.md`, `check_references.md`
- Forbidden manuscript terms → `CLAUDE.md`
- Data lookup from audit packages → `hea_data_lookup/SKILL.md`
