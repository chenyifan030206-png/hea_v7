# AGENTS.md for hea_v7 manuscript workspace

## Scope
These instructions apply to files under `manuscript/`. They are stricter than generic writing guidance because this project has sealed scientific artifacts and explicit claim boundaries.

## Required behavior
1. Preserve scientific claim boundaries at all times.
2. Write section-by-section only; do not draft the full manuscript unless explicitly requested.
3. Perform a literature audit before drafting each section.
4. Use confident manuscript-safe wording.
5. Avoid self-weakening wording.
6. Avoid unsupported claims.
7. Keep LaTeX compilable.
8. Never modify scientific artifacts outside `manuscript/` and `reports/manuscript_setup/`.

## Protected artifacts
Do not modify:
- `dataset/`
- `data/releases/`
- `data/features/`
- sealed benchmark artifacts
- sealed deployment artifacts
- sealed candidate artifacts
- candidate-ranking outputs

## Manuscript-safe terms
Prefer:
- multi-objective collaborative screening
- validation-priority compositions
- applicability-domain indicators
- prediction-confidence evidence
- phase-compatibility filter
- held-out applicability assessment

## Avoid
Avoid self-weakening or unsupported terms such as:
- warning-labeled
- risky candidate
- failed gate
- poor generalization
- optimum alloy
- phase fraction prediction
- SHAP mechanism proof

## Drafting protocol
Before writing a section:
1. Read the relevant section plan and current project evidence.
2. Check the literature map for that section.
3. Identify allowed claims, forbidden claims, and missing evidence.
4. Draft only the requested section or subsection.
5. Keep placeholders explicit where evidence is pending.

## LaTeX protocol
- Preserve labels, macros, and section file boundaries.
- Do not delete placeholders unless replacing them with approved manuscript text.
- Keep figures and tables referenced by labels.
- Do not introduce journal-specific commands into shared section files unless wrapped by macros.
