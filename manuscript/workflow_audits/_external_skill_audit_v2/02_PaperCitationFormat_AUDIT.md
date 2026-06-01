# PaperCitationFormat Audit

## Useful components
- Citation style references.
- Journal/style profile documentation.
- CSL files for format checking.
- Static source-discovery concept, if constrained to evidence logs only.

## Risky components
- `SKILL.md` includes active source discovery, citation insertion, bibliography cleanup, and rewriting citation/reference entries together.
- `scripts/download_citation_assets.py` can download external citation assets.
- `scripts/render_citation_previews.py` renders previews and is not needed for hea_v7 audit.
- Upstream source-discovery workflow can imply adding or inserting citations.
- Some AI-provider wrappers are designed for cross-provider prompt routing and are not needed for controlled local audit.

## Network use decision
After user clarification,联网检索 can be useful only as opt-in source-discovery evidence logging. It is not allowed to edit `references.bib`, insert citations, or rewrite manuscript text.

## Installation decision
Partial install.

Installed only:
- static citation style/reference files
- selected CSL files
- local HEA_v7 boundary
- safe network source-discovery protocol written specifically for hea_v7

Excluded:
- executable scripts
- previews
- generated assets
- auto citation insertion workflows
- auto BibTeX generation / metadata completion workflows
- provider wrappers

## Safety verdict
Useful for citation-format checking and controlled literature gap logging, but unsafe as a full skill because the upstream package is designed to search, cite, and rewrite.
