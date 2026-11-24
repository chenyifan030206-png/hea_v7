# Claim-evidence alignment protocol

## Purpose

Ensure every manuscript claim is supported by local project evidence, verified literature, or clearly marked as a future-validation statement.

## When to use

Use after drafting a section, before adding citations, before finalizing figure captions, and before reviewer-response writing.

## Inputs

- draft text;
- reference map v2 or later;
- project reports and figure manifests;
- claim-boundary table;
- forbidden wording list.

## Outputs

- claim table;
- evidence source for each claim;
- citation status;
- required wording change;
- unsupported-claim list.

## Procedure

1. Extract sentence-level claims.
2. Classify each as background, project fact, interpretation, limitation, or future-validation route.
3. Link each claim to a verified citation or project evidence path.
4. Flag overclaims and unsupported statements.
5. Rewrite flagged claims using project-safe wording.

## Claim-boundary checks

Mandatory flags:

- "optimum alloy";
- "phase fraction prediction";
- "SHAP proves";
- "L1$_2$ proof";
- "actual coating composition" when only nominal powder composition is available;
- unverified coating validation claims.

## Citation checks

Use only BibTeX keys already present in `manuscript/latex/bib/references.bib` or entries explicitly marked verified in a local report.

## Human review step

Human review is required for all claims marked interpretation, limitation, or future-validation route.
