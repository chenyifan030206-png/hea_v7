# HEA_v7 Methods standard + Section 3.4 rewrite — audit (2026-10-28)

## Objective and boundaries
Synchronize the user-authorized quantitative Methods rule into GitHub skills and prepare an unpromoted Chinese Section 3.4 draft. No direct update to manuscript/latex/sections/* or frozen candidates, models, SHAP, figure, experimental files or rankings.

## Files read
- manuscript/PROJECT_HANDOFF_LOG.md (latest mainline: A--D anchors; 2026-09-07 exclusion of coherent nanoprecipitation)
- manuscript/latex/sections/01_introduction.tex; 02_collaborative_screening_framework.tex; 03_materials_methods.tex; 04_results_discussion.tex; 05_conclusions.tex
- manuscript/latex/bib/references.bib
- configs/candidate_space.yaml
- src/hea_v7/candidate_space.py
- manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/run_rep_cand_v1.py
- manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/rep_cand_utils.py
- manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/{01_METHOD_DESIGN_AND_RATIONALE.md,06_FEASIBLE_POOL_AND_FILTERING_SUMMARY.md,15_ROLE_ASSIGNMENT_RULES_AND_DECISIONS.md,17_REMAINING_GAPS_AND_RISKS.md}
- manuscript/workflow_audits/_ml_gap_closure_execution_v1/09_CANDIDATE_SPACE_CONSTRAINT_SCORE_FORMULA_AUDIT.md
- Three manuscript-writer/literature-writing skill files and HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md

## Edited / created
- New: local_skills/hea-v7-literature-writing-audit/references/methods_quantitative_reproducibility_standard.md
- Updated: .agents/skills/hea_manuscript_writer/SKILL.md
- Updated: .claude/skills/hea_manuscript_writer/SKILL.md
- Updated: local_skills/hea-v7-literature-writing-audit/SKILL.md
- Updated: manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md
- New: this audit and 03_CANDIDATE_PRIORITIZATION_DRAFT.md

## Source-to-claim map
| Reported fact | Source implementation |
|---|---|
| Original grid 1 at.%, ranges and baseline handling | configs/candidate_space.yaml; src/hea_v7/candidate_space.py |
| 75,885 candidate input/eligible rows | 06_FEASIBLE_POOL_AND_FILTERING_SUMMARY.md; run_rep_cand_v1.py |
| T1--T4 empirical rank objectives and T5 mapped support | run_rep_cand_v1.py group_scores; rep_cand_utils.py robust_percentile_high/low |
| Pareto fronts rank 0/1/2 only and higher pooled | run_rep_cand_v1.py pareto_assignment; rep_cand_utils.py assign_first_k_fronts |
| Five profile weights, scalarization and penalties | run_rep_cand_v1.py PROFILES; chemistry_audit; profile_scores |
| 200 weight perturbations, seed=20260514 | run_rep_cand_v1.py sensitivity |
| 379,425 profile rows | 75,885 candidates x 5 profiles |
| A--D mappings and latest project boundaries | manuscript/PROJECT_HANDOFF_LOG.md sections 1A and 1E |
| Revised Ni 23--36 at.% | current user instruction |
| Tight-window 30,271 group count | independent arithmetic enumeration only, not frozen downstream candidate result |
| “20,000+” reviewed candidate estimate | current user instruction; exact additional elimination rule NOT VERIFIED |

## Claim boundaries
- No claim of full downstream filter replay; don't equate a tighter arithmetic window with frozen rank counts.
- No numerical uncertainty from a categorical ‘unavailable_single_model’ label.
- No experimental phase or coherent precipitate conclusions.
- No duplicate broad HEA/MPEA metallurgy citations in Methods 3.4.
- No direct editing of active .tex.
## QA
- Mirror skills to remain text-identical.
- Verified historical count by arithmetic: original hard-grid 75,884 + distinct outside baseline 1 = 75,885.
- Verified tightened (Fe18--28, Co15--25, Ni23--36, Cr14--24, Al4--10, Ti2--8 plus listed ratio constraints) arithmetic grid count 30,271; *not* the asserted >20k post-priority count.
- GitHub skill commit hashes are recorded in the current response.
