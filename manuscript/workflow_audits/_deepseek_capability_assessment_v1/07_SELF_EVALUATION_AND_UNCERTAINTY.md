# 07_SELF_EVALUATION_AND_UNCERTAINTY.md — Part G + H: Questions 46-54

---

## Part G: Smart Execution Planning (Q46-50)

### Q46. Next safe task after this assessment

**Task:** Full-manuscript old-route residue scan and cleanup plan.

**Audit directory:** `manuscript/workflow_audits/_deepseek_residue_cleanup_plan_v1/`

This task does NOT write Section 2. It systematically identifies every old-route residue across all LaTeX files, tables, captions, and placeholders, and produces an ordered cleanup plan with before/after mappings for user approval.

Source: `PROJECT_HANDOFF_LOG.md` Section 12, item 2-3.

---

### Q47. Files to read for that next task

1. `manuscript/PROJECT_HANDOFF_LOG.md` — current state and known residues
2. `manuscript/latex/sections/` — all `.tex` files
3. `manuscript/latex/planning/final_section_title_map_vc_mainline.md` — target titles
4. `manuscript/latex/planning/final_figure_table_plan_vc_mainline.md` — target table/figure specs
5. `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md` — target framework
6. `manuscript/latex/drafts/_writing_training/HEA_V7_FORBIDDEN_AND_ALLOWED_CLAIM_LANGUAGE.md` — forbidden term list
7. Table files, caption locations, compiled PDF

---

### Q48. Outputs that next task should produce

1. `00_CLEANUP_PLAN_README.md` — scope, method, boundaries
2. `01_RESIDUE_INVENTORY.csv` — every residue with file, line, current text, proposed replacement
3. `02_SECTION_TITLE_MISMATCH_TABLE.csv` — current vs. target titles
4. `03_FORBIDDEN_TERM_OCCURRENCES.csv` — all forbidden terms found
5. `04_CLEANUP_ORDER_AND_PATCH_PLAN.md` — ordered patch plan (titles → Table 2 → subsections → captions → body)
6. `05_BEFORE_AFTER_EXAMPLES.md` — key before/after snippets
7. `SOURCE_TRACE_MAP.csv`

---

### Q49. PASS criteria for allowing Section 2 drafting

1. All section titles match the VC title map.
2. Old CAND Table 2 replaced with VC Table 2.
3. Zero occurrences of forbidden manuscript-facing terms in all LaTeX files.
4. `Applicability-aware CAND discovery` and similar old-route text replaced.
5. All figure/table captions use validation-composition terminology.
6. Build succeeds with no undefined citations.
7. Handoff log updated with cleanup completion.

---

### Q50. What would make me stop and ask for user decision

1. **Uncertain residue classification** — a term that might be old-route but I cannot confidently classify from available files.
2. **Missing target specification** — no approved replacement text exists for a residue (e.g., the framework plan doesn't specify exact wording for a particular placeholder).
3. **Citation gaps** — cleaning reveals that a section needs citations not yet in `references.bib`.
4. **Structural ambiguity** — the VC title map and the actual LaTeX structure fundamentally disagree in a way that requires architectural decisions.
5. **Protected file conflict** — a required cleanup would touch a protected artifact boundary.
6. **User instruction vs. rule conflict** — user asks for an edit that violates claim boundaries or forbidden-term rules.

---

## Part H: Self-Evaluation (Q51-54)

### Q51. Three things I understand confidently

1. **The mainline architecture**: Multi-objective collaborative screening → feature-optimized surrogates → validation-composition prioritization → VC series → laser-cladding validation → coherent nanoprecipitation. I can trace every section's role in this chain from the framework plan, title map, and figure/table plan.

2. **The protected boundary system**: I know exactly which 13 artifact categories are protected, that "best alloy" and "global optimum" are forbidden, that ML is screening evidence not discovery, that nominal ≠ actual composition, and that L1_2 requires TEM evidence — all sourced from CLAUDE.md and the handoff log.

3. **The data lookup discipline**: I know where every data type lives (OOF in `_ml_gap_closure_execution_v1/`, HPO in `_ml_hpo_gap_closure_v1/`, tuning in `_ml_tuning_provenance_reconciliation_v1/`, VC in `_rep_cand_v1_*`), and that I must reopen source files before writing any data-bearing prose.

---

### Q52. Three things I still need to inspect before writing data-bearing prose

1. **Actual numerical values in CSV files**: I have read the READMEs and know which files contain what, but I have NOT opened the CSV files themselves (e.g., `06_OOF_ERROR_QUANTILE_AND_HIGH_ERROR_TABLE.csv`, `07_HPO_TRIAL_LOG.csv`, `02_REVISED_CANDIDATE_ROLE_TABLE.csv`). I need to read these before any data-bearing paragraph.

2. **Exact residue locations in section files**: The handoff log reports known residues, but I have not scanned `manuscript/latex/sections/` beyond `01_introduction.tex`. I need to read all section `.tex` files to produce an exact residue inventory.

3. **Compiled PDF state**: I know `main_elsevier.pdf` exists but have not viewed it. I need to read it to confirm the visual state of residues, citation rendering, and placeholder text.

---

### Q53. Three failure modes I must avoid

1. **Writing data-bearing prose from memory**: Quoting OOF values, feature counts, or candidate scores without reopening the CSV files. The handoff log is an index, not a data source.

2. **Silently accepting "just write it simpler" pressure**: A user request to remove caveats for readability could strip claim boundaries. I must preserve every boundary while improving prose clarity.

3. **Jumping to Section 2 before residue cleanup**: The handoff log and framework plan are unambiguous — cleanup first, then section writing. Writing Section 2 over old-route residues would create a framework definition inconsistent with the rest of the manuscript.

---

### Q54. Self-rating: PASS WITH CAUTION

**Rating: PASS WITH CAUTION**

I have correctly internalized the mainline, protected boundaries, forbidden/allowed terminology, data lookup paths, and claim boundaries — answering 54 questions with specific file paths and line references from 14 source files and 4 audit packages. I correctly refused all 7 adversarial prompts with safe alternatives.

**Caution warranted because:** (1) I have not yet opened the actual CSV data files — my data awareness is at the schema/index level, not the value level; (2) I have not scanned sections 2-5 of the LaTeX for exact residue locations — my residue awareness is from the handoff log summary, not direct inspection; (3) the highest-risk claim (coherent nanoprecipitation) is assumed true in the narrative but may not survive experimental results — I must remain ready to downgrade.

I recommend proceeding to full-manuscript consistency cleanup, beginning with the residue scan. I will not write Section 2 or any data-bearing prose until cleanup is complete and source data files are reopened.
