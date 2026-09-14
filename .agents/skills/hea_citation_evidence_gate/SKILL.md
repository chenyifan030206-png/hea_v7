---
name: hea-citation-evidence-gate
description: Strict HEA_v7 citation-evidence gate for manuscript references. Use when checking, adding, revising, or auditing citations in the HEA_v7 manuscript; when matching claims to papers; when deciding whether a reference can support a sentence; when verifying full-text, abstract, title, or metadata-level evidence; or when preparing citation patches. This skill prevents title-based citation guessing, metadata fabrication, automatic BibTeX edits, and unsupported manuscript claims.
---

# HEA_v7 Citation Evidence Gate

## Core rule

Every citation must support the exact nearby claim. Do not cite a paper because its title sounds related. Do not infer results from titles, abstracts, or field reputation.

## Evidence levels

Classify each source as:

- **FULLTEXT_CONFIRMED:** full paper or accepted manuscript was read; exact claim verified from Results, Methods, Discussion, figure, table, or conclusion.
- **ABSTRACT_CONFIRMED:** abstract or official publisher summary supports the broad claim, but full text was not read.
- **TITLE_METADATA_ONLY:** only title, DOI, journal, or BibTeX metadata supports association.
- **INDIRECT_SUPPORT:** paper is relevant but does not directly support the specific sentence.
- **UNSUPPORTED_OR_OVERBROAD:** manuscript claim exceeds what the source supports.
- **NEEDS_FULLTEXT_BEFORE_USE:** source may be useful but cannot support the current claim until full text is checked.

Never mark FULLTEXT_CONFIRMED unless full text was actually opened and checked.

## HEA_v7 citation workflow

For every citation-bearing edit:

1. Extract the exact sentence.
2. Extract the claim being supported.
3. List citation keys.
4. Assign claim type:
   - field background
   - direct example
   - mechanism claim
   - system-specific support
   - ML precedent
   - processing / laser-cladding precedent
   - internal project claim
5. Check whether each cited paper supports that claim.
6. If support is title/abstract only, keep language broad and cautious.
7. If support is indirect or overbroad, split the sentence, soften the claim, or request a better reference.
8. Do not add or change BibTeX unless the user explicitly asks and metadata is independently verified.
9. Leave an audit trace.

## HEA_v7 forbidden citation behavior

Do not:
- invent DOI, pages, authors, journal, issue, or year;
- rely on Gemini/Google Scholar summaries as full-text proof;
- copy metadata from unverified AI reports;
- use one citation cluster to support multiple unrelated claims;
- use citation padding (mechanical three-paper clusters without purpose);
- insert old CAND / REP-CAND terminology;
- cite audit-only HPO as mainline model evidence;
- cite SHAP as physical proof;
- cite adjacent Al-Co-Cr-Fe-Ni-Ti systems as direct proof for FeCoNiCrAlTi coatings;
- cite nominal composition claims as actual coating composition without EDS/EPMA or equivalent evidence.

## Required output for citation audits

For each claim, provide:

- paragraph / section
- exact sentence
- exact claim
- citation keys
- evidence level
- support verdict: KEEP_AS_IS_FULLTEXT_SUPPORTED / KEEP_BUT_SOFTEN_LANGUAGE / SPLIT_SENTENCE_AND_RECITE / REPLACE_CITATION / REMOVE_CITATION / NEEDS_FULLTEXT_BEFORE_USE
- recommended action
- source path or DOI/publisher page
- uncertainty note

## HEA_v7 Introduction-specific current status

Current Introduction citations passed build QA and have been conservatively patched, but full-text verification is still pending for at least:

- `Wen2019_HEAML` — target property specificity
- `He2016_PrecipitationHEA` — embrittlement mechanism coverage
- `Sohail2025_FeNiCoAlTaML` — methodological integration framing

Do not upgrade these to FULLTEXT_CONFIRMED without reading full text.

## Build/citation safety

If a LaTeX citation edit is made:
- run xelatex → bibtex → xelatex → xelatex;
- do not edit `.bbl`;
- do not reorder the whole `references.bib`;
- only reorder keys inside one `\cite{}` if the rendered numeric order is wrong.
