# Unsafe or Not Recommended Components

## PaperCitationFormat excluded components
- `scripts/download_citation_assets.py`: network download script.
- `scripts/render_citation_previews.py`: preview rendering, not needed for local audit.
- `agents/*.yaml`: provider wrappers not needed and may encourage non-local citation rewriting.
- citation preview PDFs/PNGs/TeX files: large generated examples.
- upstream `source-discovery.md`: removed after scan because it includes citation insertion workflow.
- upstream `domain-search-templates.md`: removed because it includes non-hea_v7 query examples and risky generic wording.

## JournalManuscript excluded components
- scaffold scripts.
- official template packages.
- large `assets/official-templates/`.
- LaTeX examples and previews.
- full active skill install, because it is designed for drafting/revising/reformatting.

## Reason
The current hea_v7 task is audit and planning support only. Components that can write prose, edit LaTeX/BibTeX, scaffold manuscripts, download assets, or insert citations are excluded.
