# Literature round protocol

## Purpose

Run a controlled literature support round for one manuscript section without fabricating citations or polluting `references.bib`.

## When to use

Use before drafting a new section, when a paragraph-level citation map has gaps, or when reviewer-style checking identifies weak literature support.

## Inputs

- section ideation tree;
- existing `reference_map_v2.csv` or later;
- current `references.bib`;
- list of citation gaps;
- target literature categories.

## Outputs

- candidate reference table;
- verified DOI/BibTeX status;
- paragraph-level citation insertion plan;
- unresolved BibTeX TODO list.

## Procedure

1. Define the claim categories needing support.
2. Search publisher, DOI, Crossref, or reputable indexing pages.
3. Record only metadata that can be verified.
4. Add no BibTeX until DOI/title/year/journal are checked.
5. Insert no manuscript citation until BibTeX compiles.
6. Keep unresolved references as TODOs.

## Claim-boundary checks

Literature cannot be used to imply that the current project has completed experiments or validated coating performance unless the project has direct evidence.

## Citation checks

Do not cite metadata-pending rows. Do not reuse a DOI across different papers without explicit verification.

## Human review step

The user should confirm whether each newly verified source is worth citing in the main text, Supplementary, or neither.
