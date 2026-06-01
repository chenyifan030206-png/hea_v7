# 00_AUDIT_README.md — PaperCitationFormat Audit v3

**Date:** 2026-05-19
**Task:** Audit external GitHub skill `PaperCitationFormat`, import useful static rules, and create HEA_v7-specific citation-evidence gate skills.

## Upstream repo access

**Failed.** Git is not available in this environment. WebFetch is blocked for `github.com` and `raw.githubusercontent.com`. WebSearch returned no results for `amine123max/PaperCitationFormat`. The upstream repo appears to be private, renamed, or removed.

## Audit basis

This audit is based on:
1. Task description of PaperCitationFormat's known contents and purpose
2. Existing v2 partial install (`manuscript/skills/external/paper_citation_format_safe_audit_v2/`)
3. HEA_v7 project requirements and citation-evidence audit history

## Previous v2 audit summary

The v2 audit:
- Performed a partial safe install of static references only
- Excluded executable scripts, provider wrappers, preview PDFs/PNGs
- Created HEA_v7 usage boundary
- Created safe network source discovery protocol
- Included CSL files (elsevier, gbt-7714-numeric, ieee)
- Included journal profiles and citation style cheatsheet

## v3 outcome

- Full upstream install REJECTED (repo inaccessible + task policy)
- Previous v2 partial install RETAINED (does not conflict)
- Two new HEA_v7-specific skills created: `hea_citation_evidence_gate` and `hea_reference_metadata_reconciler`
- `verify_citation_evidence` command created
- `check_references` command updated with evidence-gate reference
