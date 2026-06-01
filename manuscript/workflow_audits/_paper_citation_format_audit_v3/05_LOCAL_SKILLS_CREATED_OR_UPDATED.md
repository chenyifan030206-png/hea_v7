# 05_LOCAL_SKILLS_CREATED_OR_UPDATED.md

## New skills created

### 1. `hea_citation_evidence_gate`
**Path:** `.claude/skills/hea_citation_evidence_gate/SKILL.md`
**Purpose:** Strict HEA_v7 citation-evidence gate. Prevents title-based citation guessing, metadata fabrication, and unsupported manuscript claims. Activated when checking, adding, revising, or auditing citations.

**Key rules:**
- 6 evidence levels (FULLTEXT_CONFIRMED through NEEDS_FULLTEXT_BEFORE_USE)
- 9-step citation workflow
- Forbidden citation behaviors (10 items)
- Required audit output format
- Introduction-specific current status

### 2. `hea_reference_metadata_reconciler`
**Path:** `.claude/skills/hea_reference_metadata_reconciler/SKILL.md`
**Purpose:** HEA_v7 reference metadata reconciliation. Prevents copying metadata from unverified AI/Google Scholar summaries.

**Key rules:**
- Publisher/Crossref/DOI verification required before BibTeX edits
- 5 sources never trusted as final metadata
- 5-step reconciliation workflow
- Known suspect items from prior audits

## Commands updated

### 3. `verify_citation_evidence` (NEW)
**Path:** `.claude/commands/verify_citation_evidence.md`
**Purpose:** Command to run before adding, changing, or defending manuscript citations.

### 4. `check_references` (UPDATED)
**Path:** `.claude/commands/check_references.md`
**Change:** Added reference to `hea_citation_evidence_gate` skill.

## Files created/modified

| File | Action |
|---|---|
| `.claude/skills/hea_citation_evidence_gate/SKILL.md` | CREATED |
| `.claude/skills/hea_reference_metadata_reconciler/SKILL.md` | CREATED |
| `.claude/commands/verify_citation_evidence.md` | CREATED |
| `.claude/commands/check_references.md` | UPDATED |
