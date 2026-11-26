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

## Conclusions writing skill

For Section 5, use [hea-v7-conclusions-writing](../local_skills/hea-v7-conclusions-writing/SKILL.md) for evidence locking, the five-part structure, style and final-review checks. Section 4.5 retains its separate mechanism discussion rules. 作者已批准当前阶段正文回填，待B/C机制及4.5综合讨论完成后进行最终审核。The [stage draft and trace](workflow_audits/conclusions_writing_20261126/README.md) document provenance; any future formal revision requires author approval.

## Abstract writing skill

Use [hea-v7-abstract-writing](../local_skills/hea-v7-abstract-writing/SKILL.md) for the Abstract, including novelty and highlight selection, evidence tracing, a material-science-driven storyline, and Chinese/English style checks. See the [abstract review draft and audit](workflow_audits/abstract_writing_20261126/README.md). ChatGPT drafts and reviews scientific text; formal LaTeX integration requires author approval. Section 4.5 and Section 5 retain their own dedicated skills. Final review follows completion of B/C mechanisms.
