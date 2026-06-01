# 06_INSTALLATION_BOUNDARY.md — What Was NOT Installed

## Not installed as active skill
- Full `PaperCitationFormat` repository → REJECTED

## Not copied into `.claude/skills/`
- No upstream SKILL.md copied
- No upstream agents/*.yaml copied
- No upstream scripts copied
- No upstream provider wrappers copied

## Not installed into `.codex/skills/`
- No Codex-specific skill directory created

## Not downloaded
- No citation assets (CSL, PDF, PNG) downloaded from upstream
- No `download_citation_assets.py` executed
- No `render_citation_previews.py` executed
- No insecure fallback downloads attempted

## static rules imported from v2 (already present, not duplicated)

The v2 partial install under `manuscript/skills/external/paper_citation_format_safe_audit_v2/` already contains:
- `citation-styles.md` — static reference
- `journal-profiles.md` — static reference
- `elsevier_profile.md` — static reference
- `gbt-7714-numeric.csl` — static CSL
- `ieee.csl` — static CSL
- `SAFE_NETWORK_SOURCE_DISCOVERY_PROTOCOL.md` — static protocol
- `HEA_V7_USAGE_BOUNDARY.md` — boundary document
- `README_HEA_V7_SAFE_USE.md` — usage guide

These are passive reference files only. They do not trigger active behaviors.

## Net result

| Component | Status |
|---|---|
| Full upstream install | NOT INSTALLED |
| Upstream scripts | NOT RUN |
| Upstream provider wrappers | NOT INSTALLED |
| v2 static CSL/profiles | RETAINED (passive) |
| New HEA_v7 evidence gate skill | INSTALLED (active, HEA_v7-specific) |
| New HEA_v7 metadata reconciler skill | INSTALLED (active, HEA_v7-specific) |
| New verify_citation_evidence command | INSTALLED |
