# 04_HEA_V7_ADAPTATION_DECISION.md — Installation Outcome

## Decision: FULL UPSTREAM INSTALL REJECTED

### Rationale
1. **Repo inaccessible** — cannot inspect or verify upstream code
2. **Task policy prohibits full install** — active skill installation of PaperCitationFormat is explicitly forbidden
3. **HEA_v7 needs stricter rules** — upstream rules are general-purpose; HEA_v7 requires evidence-gated, full-text-verified, project-specific citation discipline
4. **Previous v2 partial install already covers static references** — no need to duplicate

## Decision: IMPORT STATIC IDEAS INTO LOCAL HEA_V7 SKILLS

Useful static concepts from PaperCitationFormat have been adapted into:
- `hea_citation_evidence_gate/SKILL.md` — stricter, HEA_v7-specific
- `hea_reference_metadata_reconciler/SKILL.md` — stricter, HEA_v7-specific

## Decision: RETAIN PREVIOUS v2 PARTIAL INSTALL

The existing `paper_citation_format_safe_audit_v2` static references (CSL files, journal profiles, citation style cheatsheet) remain available as passive reference material. They do not affect active manuscript workflow.

## Decision: NO CONFLICT WITH CURRENT SETUP

The previous v2 partial install and the new v3 skills are complementary:
- v2: static style/format references (passive)
- v3: active evidence-gate and metadata reconciliation skills (triggered on citation tasks)

## Future recommendation

If the upstream repo becomes accessible:
1. Inspect SKILL.md and agents/*.yaml for additional useful static rules
2. Evaluate any journal-specific profiles not yet in v2
3. Still do NOT install as active skill — only extract static ideas
