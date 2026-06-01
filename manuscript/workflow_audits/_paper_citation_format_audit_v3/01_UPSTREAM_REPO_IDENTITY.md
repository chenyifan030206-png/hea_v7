# 01_UPSTREAM_REPO_IDENTITY.md — Upstream Repository Identity

## Target

- **URL:** `https://github.com/amine123max/PaperCitationFormat`
- **Known purpose (from task description):** Codex skill package for active literature search, claim-to-source citation mapping, bibliography cleanup, and journal-aware reference formatting

## Access attempts

| Method | Result |
|---|---|
| `git clone` | Failed — git not installed |
| `WebFetch` (github.com) | Blocked — enterprise security policy |
| `WebFetch` (raw.githubusercontent.com) | Blocked — enterprise security policy |
| `WebSearch` | No results found |

## Conclusion

The upstream repository is **inaccessible** from this environment. It may be private, renamed, removed, or the username may differ.

## Known components (from task description)

- `README.md` / `README.zh-CN.md`
- `SKILL.md`
- `references/*.md` — citation profiles, style guides
- `agents/*.yaml` — agent configuration files
- `assets/` — CSL files, preview PDFs/PNGs
- `scripts/` — `download_citation_assets.py`, `render_citation_previews.py`
- Provider wrappers for AI-assisted citation workflows
- Citation preview/rendering infrastructure

## Known useful static ideas (from task description)

- Claim-to-source mapping
- Source inventory table
- No-fabrication policy
- Metadata normalization
- Citation style / journal profile separation
- Evidence table for newly introduced sources
- "Do not cite based on title alone"
- "Mark missing metadata visibly"
- "Do not pad citations"
- Cross-provider comparison focused on metadata accuracy

These ideas are already partially reflected in the v2 static references and are now formalized in the HEA_v7-specific skills.
