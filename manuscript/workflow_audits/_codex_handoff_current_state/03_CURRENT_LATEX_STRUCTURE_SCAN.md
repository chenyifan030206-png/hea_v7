# Current LaTeX Structure Scan

## Main file

`manuscript/latex/main_elsevier.tex` is an Elsevier `elsarticle` main file using XeLaTeX and Chinese drafting support through `xeCJK`.

## Included sections

| File | Current status |
|---|---|
| `sections/01_introduction.tex` | Developed 5-paragraph Chinese Introduction. |
| `sections/02_collaborative_screening_framework.tex` | Placeholder only; current file is effectively empty except section heading. |
| `sections/03_materials_methods.tex` | Placeholder section with outdated subsection language. |
| `sections/04_results_discussion.tex` | Placeholder section with outdated CAND subsection residue. |
| `sections/05_conclusions.tex` | Placeholder only. |

## Included tables

| File | Current status |
|---|---|
| `tables/table1_task_role_claim_boundary.tex` | Placeholder. |
| `tables/table2_cand_shortlist.tex` | Outdated CAND placeholder; inconsistent with VC mainline. |

## Section title mismatches against final title map

- `03_materials_methods.tex` uses `Feature-optimized multi-task ML implementation`; title map expects `Feature-optimized surrogate modelling`.
- `03_materials_methods.tex` uses `Candidate-space construction and prioritization protocol`; title map expects `Validation-composition prioritization`.
- `04_results_discussion.tex` uses `Feature-optimized model performance`; title map expects `Screening performance of feature-optimized models`.
- `04_results_discussion.tex` uses `Descriptor interpretation and applicability evidence`; title map expects `Descriptor interpretation and applicability domain`.
- `04_results_discussion.tex` uses `Applicability-aware CAND discovery`; title map expects `Selection of validation compositions`.
- `04_results_discussion.tex` uses `Actual composition and phase constitution validation`; title map expects `Composition transfer and phase constitution`.
- `04_results_discussion.tex` uses `Mechanical response and strength--toughness validation`; title map expects `Mechanical response and crack resistance`.
- `04_results_discussion.tex` uses `Mechanism-informed design rule`; title map expects `Mechanistic interpretation and transferability criteria`.

## Build artifacts from this audit

The requested alternate jobname build produced:

- `manuscript/latex/main_elsevier_intro_final.pdf`
- `manuscript/latex/main_elsevier_intro_final.log`
- `manuscript/latex/main_elsevier_intro_final.blg`
- `manuscript/latex/main_elsevier_intro_final.bbl`

