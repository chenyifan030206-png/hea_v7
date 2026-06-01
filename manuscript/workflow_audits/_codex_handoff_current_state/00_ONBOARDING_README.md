# Codex Handoff Current State

## Scope

This onboarding audit reconstructs the current manuscript state from repository files only.

Created for manuscript QA before the next writing stage. No datasets, model files, candidate artifacts, SHAP artifacts, figures, experimental files, or frozen ML outputs were modified.

## Source files checked

- `manuscript/latex/main_elsevier.tex`
- `manuscript/latex/sections/01_introduction.tex`
- `manuscript/latex/bib/references.bib`
- `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md`
- `manuscript/latex/planning/final_section_title_map_vc_mainline.md`
- `manuscript/latex/planning/final_figure_table_plan_vc_mainline.md`
- `manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md`
- `manuscript/latex/drafts/_writing_training/CITATION_DISCIPLINE_RULES.md`
- `manuscript/latex/drafts/_writing_training/NATURE_STYLE_NARRATIVE_RULES.md`
- `manuscript/latex/drafts/_writing_training/HEA_V7_FORBIDDEN_AND_ALLOWED_CLAIM_LANGUAGE.md`
- `manuscript/latex/drafts/ch01_introduction_audit/`
- `manuscript/workflow_audits/_rep_cand_v1_2_l12_strike_generalization_fallback/`
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/`

## Missing requested files

No requested source file or directory was missing.

## Build command used

From `manuscript/latex/`:

```text
xelatex -interaction=nonstopmode -jobname=main_elsevier_intro_final main_elsevier.tex
bibtex main_elsevier_intro_final
xelatex -interaction=nonstopmode -jobname=main_elsevier_intro_final main_elsevier.tex
xelatex -interaction=nonstopmode -jobname=main_elsevier_intro_final main_elsevier.tex
```

## Build status

The PDF was produced as `manuscript/latex/main_elsevier_intro_final.pdf`, but the build is not citation-clean because four Introduction citation keys are missing from `references.bib`.

