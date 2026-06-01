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

## hea_v7 manuscript framework and writing rules

### Final manuscript structure
1. Introduction
2. Multi-objective collaborative screening framework
3. Materials and Methods
   - 3.1 Data foundation and task-role design
   - 3.2 Feature-optimized multi-task ML implementation
   - 3.3 Candidate-space construction and prioritization protocol
   - 3.4 Laser cladding and characterization
4. Results and Discussion
   - 4.1 Data adequacy and task-role support
   - 4.2 Feature-optimized model performance
   - 4.3 Descriptor interpretation and applicability evidence
   - 4.4 Applicability-aware CAND discovery
   - 4.5 Actual composition and phase constitution validation
   - 4.6 Mechanical response and strength-toughness validation
   - 4.7 Mechanism-informed design rule
5. Conclusions

### Core novelty hierarchy
1. Multi-objective collaborative screening framework.
2. Feature-optimized implementation.
3. Validation-priority CAND output.
4. Laser-cladding validation route.

### Figure 1 logic
Use Figure 1 as the narrative anchor for Section 2:
- knowledge-guided data foundation;
- multi-task collaborative screening engine;
- validation-priority CAND route;
- quality-assurance layer.

### Required wording
Use:
- validation-priority compositions;
- collaborative prioritization;
- phase-compatibility support;
- applicability-domain indicators;
- data-informed candidate space;
- descriptor interpretation;
- laser-cladding validation route.

### Forbidden wording
Avoid:
- optimum alloy;
- warning-labeled;
- risky candidate;
- failed gate;
- poor generalization;
- phase fraction prediction;
- L12 proof;
- SHAP proves mechanism;
- nominal equals actual coating composition.

### Writing style
Write in a concise, confident, top-journal style. Avoid method-list narration. Do not overemphasize routine split, model-pool, and tuning details in Section 2. Treat Section 2 as the framework section, not as Methods or Results.
