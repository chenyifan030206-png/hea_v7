# HEA_v7 Project Handoff Log

## 0. Purpose of this file

This file is the durable handoff log for future Codex/assistant chats working on the HEA_v7 manuscript. Future assistants should read this file first before doing any manuscript, LaTeX, citation, ML-summary, validation-composition, figure, or audit work.

This file summarizes the current manuscript state, protected boundaries, active terminology, citation status, and next gates. It is not manuscript prose and should not be copied into the paper.

Source status for this update: all requested source files/folders were found. `manuscript/PROJECT_HANDOFF_LOG.md` itself was not found before this creation.

## 1A. Current manuscript-facing mainline policy

The manuscript has exactly ONE active mainline. No alternative paths, no historical comparisons, no old-route vs. new-route discussion. The manuscript should read as if this is the only designed workflow.

The only manuscript-facing mainline is:

Multi-objective collaborative screening framework  
-> feature-optimized surrogate evidence **from frozen artifacts**  
-> validation-composition prioritization  
-> validation compositions  
-> laser-cladding validation  
-> coherent nanoprecipitation-mediated strengthening path

All future manuscript writing must follow this single mainline.

## 1B. HPO exclusion policy

Derived HPO / Optuna / tuning experiments under `_ml_hpo_gap_closure_v1` and `reports/derived_ml_hpo_v1` are internal exploratory audits only. They are excluded from manuscript-facing Methods, Results, Discussion, and SI unless the user explicitly re-authorizes their use.

Do not use HPO to: claim model improvement over frozen baseline; refreeze models; replace mainline results; change candidate or VC ranking; support manuscript conclusions. HPO folders may be opened only as historical audit material.

## 1C. Old-route exclusion policy

Old CAND route, REP-CAND route, benefit-forward comparator, and previous candidate-ranking experiments are internal exploration history. They must not appear in manuscript-facing prose, figures, tables, captions, section titles, or SI. Do not write old-route vs. new-route comparisons. The manuscript must not discuss old mainline vs. new mainline or use the old route as a comparator.

## 1D. Hyperparameter provenance recovery policy

Recovering original model hyperparameters is allowed only as read-only provenance. The goal is documentation (SI robustness), not changing results. Allowed: inspect scripts/configs/logs/model objects in read-only mode. Forbidden: no training run, no HPO rerun, no saving new models into mainline directories, no ranking overwrite without explicit user approval. Any future recovery outputs must go to `manuscript/workflow_audits/_ml_hyperparameter_provenance_recovery_v1/` and be labeled `derived_recovery_only_not_mainline`.

## 1E. Narrative assumption

Official narrative is now written as if experiments have been completed and coherent nanoprecipitation-mediated strengthening is observed. This is a high-competition narrative assumption. If future experimental results differ, the Results/Discussion and the final paragraph of the Introduction must be downgraded accordingly.

## 2. Protected boundaries

Codex must not modify:

- datasets
- model files
- candidate artifacts
- SHAP artifacts
- figures
- experimental files
- old ML outputs
- rankings
- frozen artifacts
- previous screening outputs

Additional boundaries:

- no model retraining
- no rerun candidate screening
- no candidate ranking overwrite
- no old-route terms in manuscript-facing sections
- no replacement of frozen artifacts with derived audit outputs

## 3. Forbidden manuscript-facing terms

The following terms may appear only in internal audit/forbidden-term lists or historical status sections, not manuscript prose:

- old CAND
- REP-CAND
- final innovation seal
- benefit-forward comparator
- old route
- global optimum
- best alloy
- optimum alloy
- AI-discovered alloy
- bridge data
- NanoIndent
- trial-only
- DISMA
- CALPHAD prior-only
- DFT prior-only
- OQMD
- AFLOW

## 4. Preferred manuscript-facing terms

Use:

- validation compositions
- 验证成分
- role-defined validation compositions
- 多目标协同筛选框架
- evidence lines / 证据线路
- phase compatibility / 相兼容性
- applicability-domain boundary / 适用域边界
- coherent nanoprecipitation / 纳米共格析出
- laser-cladding validation / 激光熔覆验证
- composition transfer / 成分转移
- reference-profile consensus / 参考剖面共识

## 5. Machine-learning workflow status

Existing audit folders confirm that the ML workflow has already been extensively packaged for manuscript use:

- `_ml_workflow_fact_extraction_v1`: ML workflow fact extraction package was created.
- `_ml_manuscript_data_package_v1`: manuscript data package for the ML section was created.
- `_ml_gap_closure_execution_v1`: feature optimization before/after comparison, OOF error quantile/high-error table, OOD/calibration/uncertainty/Track B values, SHAP alignment QA, and candidate-space score formula audits were derived.
- `_ml_hpo_gap_closure_v1`: derived Optuna-style HPO gap closure was run only as a runtime-controlled derived audit, not as a frozen mainline replacement.
- `_ml_tuning_provenance_reconciliation_v1`: original tuning provenance was reconciled. Original v2 tuning results existed, but final explicit row-level parameters were not preserved as a clean final artifact.

Current ML status:

- ML workflow fact extraction package exists.
- Manuscript data package for ML section exists.
- Feature optimization before/after comparison exists.
- OOF error quantile/high-error table issue was resolved.
- OOD/calibration/uncertainty/Track B values were extracted.
- **Final explicit hyperparameter artifact: RECOVERED (2026-05-19).** All 6 manuscript-facing tasks have HIGH-confidence hyperparameter provenance recovered from saved Pipeline objects via `get_params(deep=True)` under `models/feature_optimized_mainline_v2_refreeze_completion/`. See `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv`. This is frozen-model provenance recovery, not HPO. It does not change models, results, or rankings.
- Derived HPO outputs are audit-only.
- Original tuning provenance was reconciled; original v2 tuning results existed but final explicit row-level params were not preserved.
- No retraining, no mainline artifact overwrite, and no candidate ranking overwrite were performed by these audits.

This handoff log does not reproduce all ML metrics, benchmark values, selected feature lists, OOF tables, OOD values, or HPO trial logs. Future section-writing tasks must reopen `_ml_manuscript_data_package_v1`, `_ml_gap_closure_execution_v1`, `_ml_hpo_gap_closure_v1`, and `_ml_tuning_provenance_reconciliation_v1` before writing any ML Methods/Results claims.

Derived Optuna HPO was not a same-protocol replacement for the frozen baseline. Per HPO exclusion policy (Section 1B), HPO is internal exploratory audit only and must not be used to refreeze the mainline or appear in manuscript-facing prose.

## 5A. Detailed data lookup rule

This handoff log is an index, not the complete data source. When writing any section with concrete values, tables, feature names, model metrics, candidate scores, OOF errors, OOD/calibration/uncertainty values, SHAP interpretation, or experimental quantities, future Codex/assistant sessions must reopen the relevant audit/data package before writing.

Primary lookup locations:

- Overall ML manuscript data:
  `manuscript/workflow_audits/_ml_manuscript_data_package_v1/`

- ML workflow fact extraction:
  `manuscript/workflow_audits/_ml_workflow_fact_extraction_v1/`

- Feature optimization before/after, OOF error quantiles, OOD/calibration/uncertainty/Track B, candidate-space derived QA:
  `manuscript/workflow_audits/_ml_gap_closure_execution_v1/`
  `reports/derived_ml_gap_closure_v1/`

- Derived HPO audit:
  `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/`
  `reports/derived_ml_hpo_v1/`

- Original tuning provenance:
  `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/`

- Collaborative screening / validation-composition route:
  `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/`
  `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/`
  `manuscript/workflow_audits/_rep_cand_v1_2_l12_strike_generalization_fallback/`
  `reports/derived_rep_cand_v1/`

- Manuscript framework/title/figure-table planning:
  `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md`
  `manuscript/latex/planning/final_section_title_map_vc_mainline.md`
  `manuscript/latex/planning/final_figure_table_plan_vc_mainline.md`

- Introduction/citation QA:
  `manuscript/latex/drafts/ch01_introduction_audit/`
  `manuscript/latex/bib/references.bib`

- Writing rules and claim boundaries:
  `manuscript/latex/drafts/_writing_training/`

Rule: do not quote numerical values, model rankings, selected features, candidate scores, or experimental quantities from memory or from this handoff log alone. Always reopen the relevant source/audit package and cite the exact source path in the new task audit.

## 6. Candidate / validation-composition route status

Existing route audits confirm:

- `_rep_cand_v1_collaborative_screening` generated a derived multi-objective route over 75,885 candidates.
- `_rep_cand_v1_1_mainline_readiness` decided the derived route can be used as the manuscript candidate-prioritization logic.
- `_rep_cand_v1_2_l12_strike_generalization_fallback` revised the narrative to "L1_2-strike first + experimental generalization fallback".

Manuscript-facing naming should not use REP-CAND; use validation compositions / VCs.

VC numbering caveat: VC-1, VC-2, etc. are manuscript-facing validation-composition labels and role/order labels. They must not be described as global ranking, best-to-worst order, or proof of optimality.

Current narrative prioritizes L1_2 / gamma-prime targeted validation and coherent nanoprecipitation mechanism. If the L1_2 outcome fails later, the alternative framing is generalization / transferability fallback through actual composition, phase constitution, mechanical response, and role-dependent trends.

Representative validation composition roles from audit files:

- algorithmic primary
- L1_2-strike / cross-route confirmation
- chemistry-balanced L1_2-friendly strike
- phase-safe
- ductility-safe generalization fallback
- center reference in SI

Current VC planning table in `final_manuscript_framework_vc_mainline.md`:

| Manuscript ID | Nominal at.% composition | Validation role |
|---|---|---|
| VC-1 | Fe25Co19Ni23Cr23Al4Ti6 | Pareto-prioritized validation composition |
| VC-2 | Fe18Co15Ni29Cr24Al7Ti7 | L1_2-targeted validation composition |
| VC-3 | Fe22Co15Ni35Cr18Al5Ti5 | Precipitation-targeted validation composition |
| VC-4 | Fe22Co21Ni32Cr16Al4Ti5 | Phase-conservative validation composition |
| VC-5 | Fe24Co20Ni23Cr23Al4Ti6 | Local-perturbation validation composition |
| VC-6 | Fe20Co16Ni34Cr24Al4Ti2 | Ductility-preserving validation composition |
| VC-S1 | Fe19Co16Ni28Cr23Al6Ti8 | Composition-space reference |

## 7. Experiment narrative status

Current manuscript prose is being written as if laser-cladding experiments are completed. The Introduction currently claims an experimental closure linking composition transfer, phase constitution, mechanical response, and coherent nanoprecipitation-mediated strengthening.

This is a high-competition narrative assumption. If experimental evidence changes, Results/Discussion and the final paragraph of the Introduction must be adjusted.

Highest-risk Introduction claim: the current final paragraph states that experiments reveal a coherent nanoprecipitation-mediated strengthening path. This must be supported later by direct microscopy evidence such as TEM/SAED/HRTEM/STEM-EDS. If evidence changes, the Introduction final paragraph and Results/Discussion mechanism narrative must be downgraded.

Experiment narrative boundaries:

- Laser cladding is used as the validation route, not the opening motivation.
- Nominal composition must not be equated with actual coating composition.
- L1_2/gamma-prime mechanism must eventually be supported by TEM/SAED/HRTEM/STEM-EDS or equivalent direct evidence.
- If L1_2 is not observed, the fallback path is composition transfer, phase constitution, coating integrity, mechanical response, and transferability/generalization evidence.

## 8. Introduction status

Current file:

- `manuscript/latex/sections/01_introduction.tex`

Latest version is a 5-paragraph Chinese Introduction:

- P1: ultra-high-strength alloys, advanced steels around 2 GPa, microstructural strengthening, plastic stability challenge.
- P2: HEA platform, local chemical fluctuations, short-range order, variable stacking-fault energy, FeCoNiCrAlTi as Al/Ti-regulated system.
- P3: Al/Ti opportunity-risk, L1_2/gamma-prime window, B2 competing phase, phase compatibility.
- P4: ML for HEA screening, limitation of single-target ranking, multi-objective collaborative screening framework, evidence lines.
- P5: laser-cladding validation, non-equilibrium processing, composition transfer, coherent nanoprecipitation-mediated strengthening path.

Latest citation/build status:

- Missing citation repair completed.
- `references.bib` was updated by appending four verified entries:
  - `Jiang2017_UltrastrongSteel`
  - `Li2023_Ductile2GPaSteels`
  - `Yang2021_BifunctionalNanoprecipitates`
  - `MaWu2019_HeterogeneityStrengthDuctility`
- DOI sources:
  - https://doi.org/10.1038/nature22032
  - https://doi.org/10.1126/science.add7857
  - https://doi.org/10.1038/s41586-021-03607-y
  - https://doi.org/10.1038/s41467-019-13311-1
- Build succeeded as `main_elsevier_intro_refcheck.pdf`.
- Undefined citations resolved.
- Citation order QA clean.
- Forbidden-term scan clean for Introduction.
- `01_introduction.tex` was not changed during missing-reference repair.

Clarification: "structurally sealed and citation-clean" means the Chinese logical draft and citation QA are accepted for now. It does not mean final English translation, final journal-language polishing, or final submission-ready prose.

## 9. references.bib status

`manuscript/latex/bib/references.bib` currently contains the Introduction-required keys.

Rules:

- Do not manually reorder the whole `references.bib`.
- Citation order should be controlled by BibTeX/style and by ordering keys inside each `\cite{}` only when necessary.
- Do not invent BibTeX metadata.
- Do not add arXiv-only references unless explicitly approved.
- Preserve the current style where possible.

Backup from the missing-reference repair:

- `manuscript/latex/bib/references.bib.bak_before_missing_intro_refs_repair`

## 10. LaTeX / manuscript structure status

Introduction is structurally current and citation-clean.

The full manuscript still contains old placeholder residues outside Introduction. Previous scan found:

- old `CAND` Table 2 placeholder
- `Applicability-aware CAND discovery`
- candidate-space wording
- section-title mismatches versus VC title map
- future/result placeholders needing conservative rewriting

These have not yet been cleaned unless later files prove otherwise.

Before Section 2 writing, scan not only section files but also table files, captions, figure references, and later placeholders for old-route residues. Old residues may appear outside `02_collaborative_screening_framework.tex`.

Target title map exists in:

- `manuscript/latex/planning/final_section_title_map_vc_mainline.md`

Final figure/table plan exists in:

- `manuscript/latex/planning/final_figure_table_plan_vc_mainline.md`

### 10A. Confirmed manuscript structure (2026-05-27)

| Section | Title | Status |
|---|---|---|
| 1 | Introduction | Chinese draft, citation-clean, 5 paragraphs |
| 2 | Multi-objective collaborative screening framework | Chinese draft v3, Fig. 1 inserted |
| 3 | Materials and Methods | Subsection structure confirmed; body placeholders only |
| 4 | Results and Discussion | Subsection structure proposed; body placeholders only |
| 5 | Conclusions | Placeholder only |

### 10B. Section 3 subsection structure

Confirmed LaTeX subsections (in `03_materials_methods.tex`):
- 3.1 Data foundation and task-role definition
- 3.2 Feature-optimized surrogate modelling
- 3.3 Validation-composition prioritization
- 3.4 Laser-cladding validation and characterization

### 10C. Section 4 subsection structure

Proposed subsections:
- 4.1 Task-wise surrogate performance
- 4.2 Feature-subset behaviour and evidence-line responses
- 4.3 Pareto-guided candidate-space prioritization
- 4.4 Reference-profile consensus and validation-composition selection
- 4.5 Composition transfer and phase constitution of laser-cladded coatings
- 4.6 Mechanical response and microstructure-property correlation

### 10D. Section responsibility boundaries

| Section | Responsibility | Must NOT include |
|---|---|---|
| S2 (Framework) | 框架动机和总体逻辑 | 样本数、模型性能、特征筛选细节、VC 角色 |
| S3 (Methods) | 方法实现 | 结果性指标、性能优势、VC 选择结论 |
| S4 (Results/Discussion) | 结果与讨论 | 首次出现的新方法描述 |

### 10E. Writing conventions

- 中文正文，英文图注和表注
- 避免双引号
- 避免"首先、其次、值得注意的是"等生硬连接词
- 不使用分号串联长句
- 框架图标题在图下方；复杂大图可放页面顶部

### 10F. Claim boundaries

- VC-1 至 VC-S1 是 validation compositions，不是最佳合金或全局最优
- EL-good 是计算筛选阶段的延性安全信号，不是激光熔覆涂层延伸率预测
- phase-risk 是相兼容性风险信号，不是相含量预测
- 名义成分不等于实际涂层成分
- 实验数据未确认前不得写 confirmed L1_2 nanoprecipitates
- SHAP 值表示模型敏感性，不表示因果机制

### 10G. S3.1 table specification

Table caption (English): "Task-wise data releases and screening roles used for surrogate modelling."
Table columns: Task/Stream | Records | Target definition | Data type | Screening role

## 11. Writing training status

Writing training docs exist under:

- `manuscript/latex/drafts/_writing_training/`

Important rules:

- Do not write planning notes as manuscript prose.
- Citations must support specific claims.
- No mechanical "three references per paragraph" pattern.
- Use Nature-style logic: field problem -> specific gap -> mechanism opportunity/risk -> framework necessity -> experimental closure.
- Claim boundary must be natural, not audit-style.
- Avoid overclaiming optimum alloy or ML discovery.
- ML is screening evidence, not experimental fact.
- VC compositions are validation compositions, not optimum alloys.
- Laser cladding is the validation route, not the opening motivation.

## 12. Immediate next tasks

Recommended order:

1. Final verify Introduction in PDF one more time after any local rebuild.
2. Create full-manuscript consistency cleanup plan.
3. Clean old-route residues in LaTeX placeholders:
   - Table 2
   - later section titles
   - old CAND/candidate route text
   - figure/table captions inconsistent with validation-composition mainline
4. After cleanup, begin Section 2 rewrite/update, likely titled around multi-objective collaborative screening framework.
5. Then proceed section by section:
   - Methods data/task definition
   - feature optimization / model construction
   - validation-composition prioritization
   - laser-cladding and characterization
   - Results sections

## 12A. Mandatory work logging rule

Every future Codex task must leave a trace.

For every substantive task, Codex must:

1. Create a task-specific audit directory under either:
   - `manuscript/workflow_audits/`
   - or `manuscript/latex/drafts/`
   depending on task type.
2. Write a short task README or edit log describing:
   - task objective;
   - files read;
   - files modified;
   - source data used;
   - assumptions;
   - claim boundaries;
   - build/check results if relevant;
   - protected-artifact confirmation.
3. Create or update a `SOURCE_TRACE_MAP.csv` when data, citations, ML metrics, candidate scores, or experimental quantities are used.
4. Update `manuscript/PROJECT_HANDOFF_LOG.md` after finishing the task:
   - add a bullet to `Recent action log`;
   - update `Immediate next tasks` if the next gate changes;
   - update status sections if manuscript/citation/data state changes.
5. If no source or protected files were modified, explicitly state that in the audit and final response.
6. Never rely only on chat history for project state; use repository files and this handoff log.

## 13. Current status label

- Introduction Chinese draft: structurally sealed and citation-clean.
- Manuscript as whole: not yet consistency-clean.
- Next gate: full-manuscript old-route residue cleanup before Section 2 rewrite.

## 14. Recent action log

- 2026-06-01: S3.4 formulas removed (Pareto dominance vector + reference-profile vector — all vector equations now inline). FloatBarrier between S3.3 and S3.4 removed to let S3.4 text flow naturally after Table 2. Build: 10 pages, 0 errors, 0 overfull hbox. No protected artifacts modified.
- 2026-06-01: S3.4 second layout repair. Added `\brhy` breakable-hyphen macro + `\emergencystretch=1.5em` in preamble. Removed two low-information displayed vector equations (Pareto objective vector, reference-profile response vector); retained Pareto dominance equation. Inserted safe breakpoints throughout S3.4 English compounds. Table 2 `bootstrap=false` → `no bootstrap`. Build: 10 pages, 0 errors, 0 overfull hbox, 0 undefined, 0 duplicates. No protected artifacts modified.
- 2026-06-01: S3.3--S3.4 layout/formula/text repair. Table 2 moved before frozen-model paragraph + compacted to `tabular*` to fix float congestion. Long sklearn names rewritten to manuscript-friendly English. S3.4 Eq. (10)/(12) compacted to row-vector transpose. Eq. (11) rewritten with aligned dominance condition. Profile/VC text cleaned for English term line-breaking. Build: 10 pages, 0 errors, 0 undefined, 0 duplicates. No protected artifacts modified.
- 2026-06-01: S3.4 LaTeX format repair. Table 2 float crossing fixed with `\FloatBarrier` between S3.3 and S3.4. 3 equations converted to `bmatrix` column vectors — no more inline math fragments or bare English in formulas. All `\texttt{}` long names replaced with readable short names (e.g., ``hardness-benefit evidence''). Build: 10 pages, 0 errors, 0 undefined, 0 duplicate. No scientific content modified.
- 2026-06-01: S3.4 Candidate prioritization and validation-composition selection written. T1–T5 evidence-line notation used. Candidate space constraints (1 at.% step, 6 element ranges, hard ratio constraints, 75,885 candidates) included. 3 equations numbered: evidence objective vector, Pareto dominance, reference profile vector (eq:evidence_objective_vector through eq:reference_profile_vector). 2 bib entries added: Merchant2023 (Nature, DOI verified), Emmerich2018 (Natural Computing, DOI verified). Joseph2021/2022/Xu2022 citation keys corrected to full bib keys. Build: 10 pages, 0 errors, 0 undefined, 0 duplicate labels. No model/data/candidate/Pareto/VC artifacts modified.
- 2026-05-29: External skill audit corrected. GitHub was inaccessible — local skills customized from user-provided repo intent and HEA_v7 project rules (no claim of direct external SKILL.md audit). Both skills expanded: all 15 reference/agent files now present (7 per figure skill + 8 per literature skill). SKILL.md updated with figure-contract confirmation rule and GO/NO-GO writing gate rule. No external text copied. No scientific content modified.
- 2026-05-29: External skill audit completed. Two repos reviewed (academic-research-skills, nature-skills). Two local HEA_v7 skills created: `hea-v7-figure-style` (figure contract, provenance, typography) and `hea-v7-literature-writing-audit` (reference verification, claim mapping, low-AI style) at `local_skills/`. No external text copied. Audit at `docs/skill_governance/`. No scientific content modified, no protected files changed.
- 2026-05-29: Complete Overleaf/Elsevier/elsarticle system learning completed. 7 learning documents created at `docs/latex_governance/`: OVERLEAF_FULL_LEARNING_NOTES.md (16 topics, full coverage), OVERLEAF_ELSEVIER_SOURCE_INVENTORY.md (32 sources), OVERLEAF_WRONG_RIGHT_EXAMPLES.md (14 examples), PROJECT_LATEX_EXECUTION_RULES.md (9 rules), CURRENT_MANUSCRIPT_LATEX_ISSUE_MAP.md (15 items). FORMAT_GOVERNANCE_ELSEVIER.md updated: Section 5.2 serif conflict fixed, Section 6C hyperlink policy simplified. Hyperref toggle removed — simple `hidelinks` restored. Build: 9 pages, 0 errors. No scientific content modified.
- 2026-05-29: Hyperlinks switched to default hidden mode (`\reviewlinksfalse`). Blue QA mode available via `\reviewlinkstrue` toggle. FORMAT_GOVERNANCE_ELSEVIER.md updated: Section 5.2 serif/sans-serif conflict resolved (serif unified), Section 6C hyperlink policy revised (default hidden, QA blue optional). Build: 9 pages, 0 errors, all links clickable. PDF locked by viewer — rebuild with jobname `main_elsevier_hidden` confirmed clean. No retraining, no protected files modified.
- 2026-05-29: Hyperlink color policy established. Blue-link review mode enabled via `\reviewlinkstrue` toggle in preamble; switch to `\reviewlinksfalse` for submission. Section 6C added to FORMAT_GOVERNANCE_ELSEVIER.md. All Fig/Table/Eq/Citation/DOI links verified clickable in 9-page build. Build clean, 0 errors. No retraining, no protected files modified.
- 2026-05-29: Two-stage LaTeX governance completed. Stage 1: Overleaf/Elsevier learning document at `docs/latex_governance/OVERLEAF_FULL_LEARNING_NOTES.md` (12 topic sections). Stage 2: hyperref enabled with `hidelinks`, clickable cross-references active via `\Eqref`/`\Figref`/`\Tabref` macros in `styles/journal_macros.tex`. Caption style confirmed as "Fig. N." / "Table N." via caption package. All inline math `\mathrm` verified inside `\(...\)`. Build: 9 pages, 0 errors. Table 2 placement deferred to final layout pass. No retraining, no protected files modified.
- 2026-05-28: Formatting governance extended. FORMAT_GOVERNANCE_ELSEVIER.md updated: Section 6A (table caption/legend policy) and 6B (displayed equation numbering/annotation). Table 2 caption shortened to one-sentence summary; abbreviation legend moved to `\footnotesize` table note below. S3.2 Spearman pruning formula converted to numbered equation (`eq:spearman_pruning`) with variable annotation. S3.3 parsimony bonus defined as separate equation (`eq:parsimony_bonus`); selection score rewritten using \(B_{\mathrm{parsimony}}\). 8 equations now sequentially numbered (eq:spearman_pruning through eq:seed_stability). Table 2 placement deferred to final layout pass. Build: 9 pages, 0 errors. No retraining, no protected files modified.
- 2026-05-28: Caption/table/equation governance applied. `caption` package added with `name=Fig.,labelsep=period` for figures and `name=Table,labelsep=period` for tables — all captions now Elsevier-style "Fig. N." / "Table N." (not "Figure N:"). Table 2 headers shortened (6 columns with compact labels). Table 2 placement changed to `[!htbp]`. Build: 9 pages, 0 errors. `caption` package confirmed compatible with elsarticle. No retraining, no protected files modified.
- 2026-05-28: S3.3 Surrogate-model development and evaluation written (Chinese body, ~6 paragraphs, 8 equations). Fig. 3 inserted as `figure*[t]` at `figures/fig3/`, caption updated (HGB removed). Table 2 inserted as `table*[t]` summarizing 6 frozen models. Three bib entries added: Breiman2001_RandomForests, Geurts2006_ExtraTrees, Saito2015_PrecisionRecall (DOIs verified). Build: 9 pages, 0 errors. Preflight: 0 FAIL, 1 WARN (3 CJK overfull hbox). No retraining, no protected files modified.
- 2026-05-28: Figure/table typography harmonization rule added to FORMAT_GOVERNANCE_ELSEVIER.md Section 5.3A (10 rules). Fig. 3 redrawn v2: serif fonts (Times New Roman), upright roman axis labels, clean two-tone styling, selected model highlighted with muted red fill. HGB excluded from bars (all 130 benchmark rows status=failed; listed in model pool Table 2). 18 bars across 6 panels. PDF vector + PNG preview. Fig. 3 tex file at `figures/fig3/fig3_model_benchmark.tex`. No retraining, no protected files modified.
- 2026-05-28: S3.3/S4.1 pre-writing closure completed. Selection score formula verified term-by-term: S = primary_mean - 0.15×σ_across_seeds + 0.02×(1/N_feat). Fig. 3 benchmark selection score 2×3 panel generated at `manuscript/latex/figures/fig3/` (PDF+PNG, 18 models across 6 tasks). Table 2 data source at `docs/final_material_pool_gap_closure/table2_frozen_surrogate_models.csv`. Per-sample OOF predictions not saved — PR curves and confusion matrices need OOF recomputation from frozen Pipelines (read-only). S3.3 GO for writing. No retraining, no protected files modified.
- 2026-05-28: Benchmark model space extraction and writing guide completed. model_space() verified: 5 regression models (Ridge, ElasticNet, RF, ET, HGB), 4 binary models (LogReg-L2, RF, ET, HGB), 2 multilabel models (ovr_ET, ovr_RF). NOT tree-only — linear models included and outperformed by trees at selection. All 6 tasks selected tree-based models. Selection score formula verified: S = primary_mean - 0.15×stability + 0.02×parsimony. Per-sample OOF predictions NOT saved — need recomputation for PR curves/confusion matrices. Outputs at `docs/final_material_pool_gap_closure/S3_3_MODEL_SPACE_EXTRACTION.md` and `S3_3_S4_1_BENCHMARK_WRITING_GUIDE.md`. No retraining, no protected files modified.
- 2026-05-28: S3.3 tuning audit completed. Definitive finding: (1) Benchmark WAS done — full (subset × model) comparison. (2) Controlled sensitivity check WAS done — compares baseline vs ExtraTrees with higher n_estimators, not true HPO. (3) Final frozen Pipeline parameters come from `model_space()` defaults, NOT from the sensitivity sweep. (4) For 3 tasks the sweep found a better config but saved models use baseline. (5) S3.3 can describe benchmark + selection + sensitivity check, but must NOT claim HPO or "tuned parameters." S3.3 remains GO. Output at `docs/final_material_pool_gap_closure/S3_3_TUNING_GAP_CLOSURE.md`. No retraining, no protected files modified.
- 2026-05-28: Writing readiness gate audit completed. GO: S3.3 (surrogate model), S3.4 (evidence/prioritization), S3.5 (VC selection), S4.1 (model performance), S4.2–S4.4 (results). NO-GO: S3.6 (laser cladding methods), S4.5–S4.7 (experimental results) — zero experimental data exists. Breiman2001, Geurts2006, Saito2015 not in bib — DOIs verified, pending user approval to add. Output at `docs/final_material_pool_gap_closure/`. No model retraining, no SHAP recomputation, no candidate screening changes, no protected files modified.
- 2026-05-28: Final material pool audit completed. 12 output files at `docs/final_material_pool/`. Integrated existing pools: feature_engineering_audit, PROJECT_HANDOFF_LOG, FORMAT_GOVERNANCE_ELSEVIER, SHAP interpretation protocol. Verified: S1/S2/S3.1/S3.2 content. S3.3–S3.5 have model/candidate/VC data ready. S3.6 and S4.5–S4.7 BLOCKED — no experimental data exists. 11 claim boundaries verified. 22 citations verified; 3–5 additional recommended. No model retraining, no SHAP recomputation, no candidate screening changes, no protected files modified.
- 2026-05-27: S3.2 Descriptor construction and feature subset optimization written (Chinese body, 5 paragraphs). Fig. 2 inserted from `figures/fig2/fig2.png` via `\input{figures/fig2/fig2_descriptor_feature}`. English caption with O1–O5 notation and frozen feature counts. Qi2022_HEAIntermetallicML bib entry added (High Entropy Alloys & Materials, 2023, DOI verified). Duplicate `\label{fig:framework}` in fig1_framework.tex fixed. Build: 8 pages, 0 errors. Preflight: 0 FAIL. No model retraining, no protected files modified.
- 2026-05-27: Feature engineering read-only audit completed. 180 active features catalogued across 5 verified descriptor groups (composition=50, physical_descriptor=113, active_thermo=5, mechanism_proxy=6, context=6). 8 feature selection methods (FS0–FS7) verified in `run_fullsearch.py`. All 6 frozen feature counts (50/120/135/137/62/148) confirmed against `02_final_model_composition.csv`. S3.2 claim audit: 4/9 claims SUPPORTED, 4 PARTIALLY SUPPORTED, 1 NEEDS REPHRASING. Audit outputs at `docs/feature_engineering_audit/`. No model retraining, no protected files modified.
- 2026-05-27: S3.1 Data curation and task definition written (Chinese body, 4 paragraphs). Task release table inserted as `table*[t]` with English caption and 6 rows covering HV regression through phase-risk. Table label `tab:task_releases` resolved as Table 1 on page 3. Alvi2025 citation checked — already exists in references.bib. Build: 6 pages, 0 errors. Preflight: 0 FAIL, 1 WARN (CJK overfull hbox). No model retraining, no protected files modified.
- 2026-05-27: Chapter structure, writing conventions, claim boundaries, and S3/S4 subsection planning added to handoff log (Sections 10A–10G). Comprehensive project workflow summary written to `manuscript/latex/PROJECT_WORKFLOW_SUMMARY.md`. No model retraining, no protected files modified.
- 2026-05-26: Format governance confirmed as binding standard. Internal consistency verified across FORMAT_GOVERNANCE_ELSEVIER.md, FORMAT_PREFLIGHT_CHECKLIST.md, format_preflight.py, and FORMAT_AUDIT_PROMPT.md. Preflight re-run: 0 FAIL, 1 WARN (3 CJK overfull hbox). Fig. 1 currently PNG-only in `manuscript/latex/figures/fig1.png` — acceptable for internal draft; vector PDF/SVG recommended before submission. Target journal and final class options remain pending. No model retraining, no SHAP recomputation, no candidate screening changes, no protected files modified.
- 2026-05-26: PDF artifact cleanup: (1) Stray "11" between Section 2 paragraphs — caused by literal "11" prefix before `\begin{figure*}` in `figures/fig1/fig1_framework.tex` line 1. Removed. (2) `\usepackage{placeins}` + `\FloatBarrier` added after Section 2 to keep Fig. 1 before Section 3. Build: 7 pages, clean. Preflight: 0 FAIL. Fig. 1 confirmed at page 3. No protected files modified.
- 2026-05-26: Format cleanup: (1) Placeholder Tables 1/2 commented out — no longer overlap References in draft PDF. (2) Section 2 typo fixed: "性能s数据" → "性能记录". (3) Section 2 wording harmonized: "从文献和数据库中" → "从文献来源的 HEA/MPEA". Build: 6 pages, clean. Preflight: 0 FAIL, 1 WARN (overfull hbox down to 1). No model retraining, no protected files modified.
- 2026-05-26: Figure file organization convention established. Fig. 1 extracted to standalone `figures/fig1/fig1_framework.tex` (containing only `figure*` + caption + label), image at `figures/fig1/fig1.png`. Section 2 now uses `\input{figures/fig1/fig1_framework}`. Convention added to FORMAT_GOVERNANCE_ELSEVIER.md Section 5.1A. Build: 6 pages, clean. Preflight: 0 FAIL. No model retraining, no protected files modified.
- 2026-05-26: Format governance confirmed as binding standard. Section 2 text revised (6 paragraphs, Chinese body + English Fig. 1 caption). Fig. 1 inserted as `figure*[t]` with updated caption. Caption uses "validation route"; no L1_2 confirmation claimed. Build: 6 pages, 0 errors. Preflight: 0 FAIL, 1 WARN (3 CJK overfull hbox). Fig. 1 currently PNG; vector PDF/SVG recommended before submission. No model retraining, no SHAP recomputation, no candidate screening changes, no protected files modified.
- 2026-05-26: Elsevier format governance package created. Documents: `FORMAT_GOVERNANCE_ELSEVIER.md` (binding format standard), `FORMAT_AUDIT_REPORT.md` (current-state audit), `FORMAT_PREFLIGHT_CHECKLIST.md` (pre-export checklist). Preflight script: `scripts/format_preflight.py` (PASS — 0 FAIL, 3 overfull hbox from CJK fonts). CC prompt: `docs/cc_prompts/FORMAT_AUDIT_PROMPT.md`. Template inspected: project-local elsarticle bundle (2024). Real papers consulted: Acta Materialia 2024 ML/HEA papers. Current status: `final,5p,times`, xelatex, elsarticle-num, Chinese body + English captions. 3 overfull hbox (CJK SimSun, expected), no undefined citations/refs, no duplicate labels. No model retraining, no SHAP recomputation, no candidate screening changes, no protected files modified.
- 2026-05-26: Section 2 framework text replaced and Fig. 1 integrated into `main_elsevier.tex`. Section body rewritten (Chinese, 6 paragraphs + revised opening), `figure*` environment inserted after paragraph 2 using existing file `figures/fig1.png`. English caption added. Build: 6 pages, no warnings, Fig. 1 resolved as page-3 wide float. Label `fig:framework` cross-referenced in Chinese as 图~\ref{fig:framework}. No new citations added. No model retraining, no SHAP recomputation, no candidate screening changes, no protected files modified.
- 2026-05-22: Framework inset plots v4 final. 5 refined insets at `manuscript/figures/framework_insets_v4_final/` (15 files): feature subset bullet tracks (legend removed, 148 label shifted left, x-label darkened), Pareto density-front (labels retuned, background more visible, no formal legend), profile consensus heatmap (narrower colorbar, smaller labels), radar glyph (backup only), VC composition ribbon (tighter, darkened x-label). Task card discarded per user decision. No retrain, no HPO, no protected files modified.
- 2026-05-22: Framework inset plots v4 QC revised. 7 plots at `manuscript/figures/framework_insets_v4_revised/` (21 files): task-release card (compact table), feature subset bullet tracks (legend fixed), Pareto density-front (manual label offsets, no clipping), profile fingerprint matrix (no-number, high-contrast purple, vmin=0.45 vmax=0.86), radar glyph (backup, cleaned), VC composition ribbon (legend above, no overlap), composition matrix (backup). No retrain, no HPO, no protected files modified.
- 2026-05-22: Framework inset code pool v4 complete. 9 compact real-data insets at `manuscript/figures/framework_insets_v4/` (27 files): task-release dataset card, feature subset bullet tracks, Pareto density-front map (7/7 VCs, real 75,885 CSV), profile consensus radar glyph + fingerprint matrix (numbered + nonumber), VC composition ribbon + matrices (blue + diverging). Reusable code at `scripts/framework_inset_code_pool/`. No retrain, no HPO, no fake data, no protected files modified.
- 2026-05-22: Figure 1 framework assets v2 generated. 10 modular publication-quality assets at `manuscript/figures/framework_assets_v2/` (36 files): task release table, element space hexagon, feature subset chart, Pareto projection (7/7 VCs, real 75,885-candidate CSV), profile consensus heatmap + radar, VC composition heatmap + stacked bars, laser cladding schematic, mechanical methods, phase methods, evidence line mapping flow. Script at `scripts/figure_framework_assets/generate_framework_assets.py`. All real data, no retrain, no HPO, no protected files modified. Used "version-controlled" / "release bundle" / "preserved pipeline" terminology (no "frozen" in labels). No fake spectra, no unverified L1_2 images.
- 2026-05-22: S2 real-data inset assets v3 generated. 7 asset types × 2 versions (embed + standalone) at `manuscript/figures/s2_real_data_insets_v3/`: data release count table, feature subset, Pareto projection (7/7 VCs matched, coral non-dominated front), profile consensus (radar + heatmap, heatmap recommended), VC composition matrix (blue + contrast, contrast recommended). All VC row sums verified = 100 at.%. Image2 handoff note provides exact asset list. No retrain, no HPO, no candidate screening changed, no protected files modified.
- 2026-05-22: S2 real-data inset visual refinement v2 completed. 4 insets × 2 versions (embed + standalone) = 24 files at `manuscript/figures/s2_framework_refinement_v2/`. Distinct palettes per inset: feature subset (multi-evidence colors), Pareto (grey/teal/gold), profile consensus (lavender-purple), VC composition matrix (restrained blue). Embed versions: no title, compact axes, tiny colorbars; standalone: readable for audit. No retrain, no HPO, no candidate screening changed, no protected files modified.
- 2026-05-22: S2 screening framework refinement v1 completed. Content/layout audit + 4 real-data insets generated: feature subset thumbnail, Pareto projection thumbnail, profile consensus thumbnail, VC composition matrix thumbnail. All insets use real project data (Pareto CSV, profile scalarization CSV, VC compositions, Methods source pack). No editable S2 master found; insets output as standalone assets at `manuscript/figures/s2_framework_refinement_v1/`. Main-text overlap risk managed (S2 thumbnails use compact/minimal versions). VC role labels confirmed from handoff log. No retrain, no HPO, no protected files modified. S2 full figure integration deferred pending user-provided editable master.
- 2026-05-22: SHAP code pool refactor v1 completed. Refactored finalized HV-high advanced intrinsic SHAP workflow into reusable code pool under `scripts/shap_code_pool/` (12 modules + README). Example runner with YAML config reproduces finalized HV-high SHAP panel at `manuscript/figures/shap_code_pool_examples/hv_high/`. Audit at `manuscript/workflow_audits/_shap_code_pool_v1/`. No retrain, no HPO, no protected files modified. Extensible to YS/UTS/EL-good (config-ready, context-caveat required); phase-risk needs multi-output SHAP design; applicability domain rec. non-SHAP visualization.
- 2026-05-19: Figure 1 real-data subfigure assets v2 regenerated with publication-quality styling (DejaVu Sans, 6-8 pt, cividis colormap, thin 0.5 pt spines, no giant titles). 6 panels × 3 formats = 18 files under `manuscript/figures/fig1_framework_assets_v2/`. All 7 VCs matched in Pareto projection and profile consensus (now from real `09_REFERENCE_PROFILE_SCALARIZATION.csv` data). Asset 5 dataset coverage uses real `02_TASK_STATISTICS_FINAL_TABLE.csv`. Experimental panels and laser schematic deferred. No composite generated. No protected artifacts modified.
- 2026-05-19: Figure 1 real-data-driven framework draft v1 generated. Composite figure (18×10.5 in, 5 rows: design constraint → data preprocessing → surrogate modelling → Pareto prioritization → experimental validation) with real data from Pareto CSV (75,885 candidates, 5 objectives), model hyperparameter provenance (6 models, HIGH confidence), and VC composition matrix. 23 assets under `manuscript/figures/fig1_framework_v1/` (SVG/PDF/PNG). R3A Pareto scatter uses real project Pareto data; R3B profile consensus is schematic (no real consensus matrix). Experimental panels are schematic only. No HPO, no old-route terms, no fake data. No protected artifacts modified.
- 2026-05-19: Section 2 framework draft v1 inserted into `02_collaborative_screening_framework.tex` (2 paragraphs, Chinese). Two new references added to references.bib: Alvi2025 (npj Comput. Mater. 2025, DOI verified) and Solomou2018 (Mater. Des. 2018, DOI verified). Build passed: 5 pages, 20 citations resolved, 0 undefined, 0 forbidden terms. Backups created. Section 2 now structurally drafted following unique VC mainline.
- 2026-05-19: Methods 3.2 source pack created under `manuscript/latex/drafts/ch03_methods_source_pack/`. Consolidates task-to-evidence-line mapping, 6 model families with HIGH-confidence hyperparameters, allowed/forbidden claims, and SI table plan. Section 3.2 drafting is READY — all source data available, claim boundaries defined, hyperparameter provenance documented.
- 2026-05-19: Hyperparameter provenance recovery executed with prioritized early-stop logic. Phase 1 (read-only inventory) found task IDs at MEDIUM confidence but all prior audit files confirmed hyperparameters=[missing]. Phase 2 (safe model loading) recovered all 6 model hyperparameters at HIGH confidence via `get_params(deep=True)` from saved Pipeline objects under `models/feature_optimized_mainline_v2_refreeze_completion/`. Phase 4 isolated rerun NOT needed. Derived provenance table at `reports/derived_ml_hyperparameter_provenance_recovery_v1/final_hyperparameter_provenance_table.csv`. No training, HPO, candidate screening, or ranking overwrite performed.
- 2026-05-19: Mainline policy updated: HPO and old-route comparisons excluded from manuscript-facing workflow; one unique VC mainline retained; hyperparameter recovery restricted to read-only provenance planning. CLAUDE.md, handoff log, hea_claim_boundary_reviewer, and hea_data_lookup updated.
- 2026-05-19: PaperCitationFormat audited (v3); full upstream install rejected (repo inaccessible + HEA_v7 policy). Two local HEA_v7 skills created: `hea_citation_evidence_gate` (6-level evidence classification, forbidden citation behaviors, required audit output) and `hea_reference_metadata_reconciler` (DOI/Crossref/publisher verification workflow). New `verify_citation_evidence` command created. `check_references` command updated with evidence-gate reference. Previous v2 partial static install retained (no conflict).
- 2026-05-19: Conservative Introduction reference-safety patch v1 applied based on reference_evidence_audit_v1. 4 patches: P1 split precipitate sentence (citation now on positive claim only), P2 softened Wen2019 "高硬度/高强度"→"目标性能", P3 softened Sohail2025 "只有...才能"→"有助于", P4 added Liang2018+Yang2021 to P5 final mechanism sentence. Build passed (5 pages, 0 undefined citations). Backup: `01_introduction.tex.bak_before_conservative_reference_patch_v1`. references.bib NOT modified. Full-text verification still pending for Wen2019/He2016/Sohail2025.
- 2026-05-19: Introduction reference-evidence audit v1 created. 14 citation clusters across 18 references classified: 0 FULLTEXT_CONFIRMED, 9 ABSTRACT_CONFIRMED, 8 TITLE_METADATA_ONLY, 1 INDIRECT_SUPPORT, 1 UNCITED. Found 5 flags: P5 final sentence uncited (HIGH), P1 dual positive/negative claim on same cluster (MEDIUM), Wen2019 target property check (LOW-MEDIUM). 5 recommended revisions proposed in `reference_evidence_audit_v1/05_RECOMMENDED_CITATION_REVISIONS.md`. No edits applied yet.
- 2026-05-19: LaTeX Workshop citation fix applied. Root cause: `latexmk -pdf` recipe used pdflatex instead of required xelatex. Fixed `.vscode/settings.json` with xelatex→bibtex→xelatex×2 recipe. Clean rebuild: 5 pages, all 18 citations resolved. User must restart VS Code LaTeX Workshop to pick up new recipe.
- 2026-05-19: Full-manuscript structural residue cleanup patch v1 applied. 7 files modified: 12 section/subsection titles aligned with VC title map, Table 2 renamed and structurally cleaned, `\cand`→`\vc` macro replaced, archived draft warning header added. Build passed (5 pages, no fatal errors). Active files: zero forbidden terms. Section 2 prose still not rewritten.
- 2026-05-19: DeepSeek capability assessment completed (PASS WITH CAUTION). All 54 questions across 7 parts answered.
- 2026-05-19: Full-manuscript old-route residue scan and cleanup plan created. Found 21 residues: 12 section title mismatches, 6 forbidden-term occurrences in active files, 2 macro residues, 1 archived draft with extensive CAND references.
- 2026-05-19: DeepSeek-backed ClaudeCode local control files, commands, skills, and onboarding tests created.
- 2026-05-19: Cleaned duplicate Introduction backups and stale alternate LaTeX build artifacts; rebuilt `main_elsevier.pdf` with citation QA.
- 2026-05-19: Final Introduction reference/BibTeX/order QA completed.
- 2026-05-19: Handoff log v1.2 added detailed-data lookup rule and mandatory work-logging rule.
- 2026-05-19: Handoff log v1.1 clarification patch added after senior review.
- 2026-05-19: Missing Intro references repaired.
- 2026-05-19: Introduction build/citation QA succeeded.
- 2026-05-18: New Codex onboarding audit created.
- 2026-05-18: Introduction final Chinese 5-paragraph text installed.
- 2026-05-15 to 2026-05-18: Writing training documents created and used for Introduction QA.
- 2026-05-15 to 2026-05-18: External references audited and added.
- Earlier manuscript planning: REP/validation-composition mainline adopted.
- Earlier ML audit work: ML data packages and gap-closure audits completed.

## 15. How future chats should start

Future Codex/assistant should first read:

1. `manuscript/PROJECT_HANDOFF_LOG.md`
2. `manuscript/latex/sections/01_introduction.tex`
3. `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md`
4. `manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md`
5. latest relevant audit directory for the requested section

Then they should confirm the current task and protected boundaries before editing.

After reading the handoff log, future chats should identify which detailed data package is relevant to the requested task and open that package before writing data-bearing prose.

## 16. Source paths checked for this handoff

All requested source paths were found:

- `manuscript/latex/sections/01_introduction.tex`
- `manuscript/latex/bib/references.bib`
- `manuscript/workflow_audits/_codex_handoff_current_state/`
- `manuscript/latex/drafts/ch01_introduction_audit/missing_ref_repair/`
- `manuscript/latex/drafts/_writing_training/`
- `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md`
- `manuscript/latex/planning/final_section_title_map_vc_mainline.md`
- `manuscript/latex/planning/final_figure_table_plan_vc_mainline.md`
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/`
- `manuscript/workflow_audits/_rep_cand_v1_2_l12_strike_generalization_fallback/`
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/`
- `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/`
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/`
- `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/`

Additional relevant folders found:

- `manuscript/workflow_audits/_ml_workflow_fact_extraction_v1/`
- `manuscript/workflow_audits/_ml_manuscript_data_package_v1/`

No requested source file/folder was not found.
