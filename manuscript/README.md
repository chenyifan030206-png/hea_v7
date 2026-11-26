# hea_v7 manuscript workspace

This workspace contains the safe LaTeX skeleton and writing protocols for the hea_v7 manuscript. It is separate from scientific artifacts and must not modify datasets, releases, feature views, benchmarks, deployment outputs, or candidate-ranking files.

## Framework_v2_final
1. Introduction
2. Multi-objective collaborative screening framework
3. Materials and Methods
4. Results and Discussion
5. Conclusions

## Main storyline
The manuscript centers on a multi-objective collaborative screening framework for FeCoNiCrAlTi validation-priority composition discovery. Feature optimization supports implementation strength but is not the entire paper storyline.

## Workspace layout
- `latex/`: journal wrapper files, section placeholders, table placeholders, styles, and bibliography.
- `manuscript_guidelines.md`: writing scope and claim boundaries.
- `section_writing_protocol.md`: section-by-section drafting protocol.
- `figure_style_guide.md`: figure preparation rules.
- `forbidden_wording.md`: prohibited and replacement wording.
- `latex_build_rules.md`: safe build rules.

## Protection boundary
This folder is for manuscript preparation only. Scientific artifacts remain read-only unless the user explicitly authorizes a separate scientific workflow.

## Section 5 writing protocol

For Conclusions, use [hea-v7-conclusions-writing](../local_skills/hea-v7-conclusions-writing/SKILL.md). Follow the evidence-lock, five-part result-oriented structure, Chinese/English style and final-review checks. The preceding discussion must support every claim; B/C mechanisms remain pending at PR #58. The [stage draft and trace](workflow_audits/conclusions_writing_20261126/README.md) are review material only. Author approval is required before formal LaTeX integration; Codex does not rewrite or add scientific conclusions.
