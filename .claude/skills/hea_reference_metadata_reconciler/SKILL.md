---
name: hea-reference-metadata-reconciler
description: HEA_v7 reference metadata reconciliation skill. Use when checking or repairing BibTeX metadata, DOI accuracy, journal names, pages, volume, issue, duplicate keys, or discrepancies between project references.bib and AI-generated literature reports. This skill requires publisher/Crossref/DOI verification and prevents copying metadata from unverified Gemini, Google Scholar, or LLM summaries.
---

# HEA_v7 Reference Metadata Reconciler

## Core rule

Do not modify `references.bib` unless metadata has been independently verified through publisher page, DOI resolver, Crossref, PubMed/NCBI when relevant, or an official journal page.

## Never trust these as final metadata

- AI-generated literature reports
- Gemini / ChatGPT / DeepSeek summaries
- Google Scholar snippets alone
- citation manager auto-fill without DOI verification
- paper titles alone
- unverified arXiv metadata when a journal version exists

## Reconciliation workflow

1. Extract current BibTeX entry from `manuscript/latex/bib/references.bib`.
2. Extract suspected discrepancy from audit/report.
3. Verify against official source:
   - publisher landing page
   - DOI resolver
   - Crossref
   - PubMed/NCBI if biomedical
   - official arXiv only if no journal version exists
4. Record:
   - current project value
   - external report value
   - verified value
   - verification source
   - action: KEEP_AS_IS / REPAIR / NEEDS_USER_DECISION
5. Only then edit `references.bib`, and only with user approval unless the task explicitly authorizes metadata repair.

## HEA_v7 known warning

The user-provided Gemini/GScholar-style report contained useful citation-risk suggestions but had multiple metadata errors. Do not copy its DOI, pages, or journal fields into BibTeX without verification.

Known suspect items to audit if needed:
- `Jiang2017_UltrastrongSteel` — pages conflict
- `Li2023_Ductile2GPaSteels` — DOI/page conflict
- `Liang2018_CoherentNanoprecipitates` — DOI suffix conflict
- `MaLiu2024_ChemicalInhomogeneity` — publication status conflict
- `Xu2022_CoCrFeNiAlTiPrecipitation` — journal conflict
- `Rao2022_MLHEADiscovery` — DOI/page conflict
- `Sohail2025_FeNiCoAlTaML` — journal conflict
- `Gong2023_LaserCladdingOverview` — journal/DOI conflict
- `Kaspar2023_LaserCladdedAlCoCrFeNiTi` — journal conflict

## Output

For every metadata repair audit, create:
- suspect item table
- verified metadata table
- before/after BibTeX if repair is authorized
- build QA if BibTeX was modified
- protection check
