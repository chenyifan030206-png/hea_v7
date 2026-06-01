# Codex Section Drafting Protocol

## Purpose

This protocol defines the mandatory workflow before drafting any future hea_v7 manuscript section.

## Step 1. Read framework and section audit

Before drafting, read:

- `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md`
- `manuscript/latex/planning/final_section_title_map_vc_mainline.md`
- section-specific audit or writing package, if available
- relevant citation and claim-boundary files

## Step 2. Create paragraph cards before writing

Each paragraph card must include:

| Required field | Description |
|---|---|
| paragraph function | What the paragraph does in the section. |
| central claim | One defensible claim. |
| supporting data/literature | Exact source, figure, table or citation group. |
| citation keys and purpose | Each key's evidentiary role. |
| previous paragraph link | Why this paragraph follows the previous one. |
| next paragraph link | How it pushes forward. |
| forbidden claim risks | Overclaiming, old route terms, missing evidence. |

Hard rule: if a paragraph card cannot identify a precise claim and evidence, do not draft that paragraph.

## Step 3. Draft paragraph

Draft in manuscript style, not planning style. Use concise Chinese with only necessary English technical terms.

## Step 4. Citation discipline check

- Verify every citation key exists in `references.bib`.
- Verify each cluster supports one specific claim.
- Compile or inspect rendered citation order.
- Fix citation-order disorders such as `[4,5,3]`.

## Step 5. Claim-boundary check

Check:

- no optimum alloy language;
- no L1$_2$ proof before TEM;
- no SHAP mechanism proof;
- no phase fraction prediction;
- no nominal equals actual;
- no completed validation before data;
- no old-route manuscript-facing terms.

## Step 6. PDF rendering check if LaTeX was modified

Run the project build when possible. Inspect the rendered PDF for:

- citation order;
- awkward line breaks;
- English hyphenation;
- broken symbols;
- old-route leakage in surrounding sections.

## Step 7. Whole-manuscript consistency scan

After editing one section, scan the compiled PDF and adjacent sections for:

- title-map mismatch;
- old CAND / internal candidate IDs;
- outdated figure captions;
- table labels inconsistent with VC mainline.

## Reusable prompt templates

### Senior scientific editor prompt

Act as a senior scientific editor for Nature-style materials science. Identify whether this section has a field-level problem, a precise unresolved gap, a causal narrowing path, disciplined claims and non-decorative citations.

### Nature-style narrative prompt

Reconstruct the logical flow of this section so that each paragraph increases scientific pressure toward the contribution, without sounding like a planning note or audit checklist.

### Citation-discipline prompt

For every citation cluster, state the exact claim it supports, each key's role, whether the cluster is too broad, and whether rendered citation numbering is visually ordered.

### Reviewer-mode prompt

Act as a highly critical reviewer for Nature Materials. Identify overclaims, missing direct evidence, vague novelty, unsupported mechanism language and manuscript-consistency risks.

### AI-flavor removal prompt

Rewrite to sound like an experienced materials-science researcher. Remove repeated “不是...而是...” structures, stiff Chinese-English mixing, and audit-style defensive sentences while preserving claim boundaries.

