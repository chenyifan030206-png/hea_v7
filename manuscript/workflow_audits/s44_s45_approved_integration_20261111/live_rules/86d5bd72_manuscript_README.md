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

## Authoring rules confirmed 2026-11-10
- Before every manuscript writing or editing task, read the current GitHub root README, manuscript README and their referenced workflow rules on the relevant authorized branch. Record the branch/commit and rules read in the task audit. If GitHub cannot be reached, report this instead of claiming the live rules were checked.
- Keep all manuscript section, subsection and subsubsection titles in English, including during Chinese prose drafting.
- Edit and compile the official local manuscript first, then synchronize the authorized review branch. An unmerged Draft PR does not update the default branch; report the exact delivery branch and PDF commit. Never merge without explicit author authorization.
