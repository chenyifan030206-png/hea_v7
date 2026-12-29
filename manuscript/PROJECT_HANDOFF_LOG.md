# HEA_v7 Project Handoff Log

## S4.4-S4.5 author-approved integration - 2026-11-11

- Read live GitHub README/AGENTS/manuscript README and Chinese materials-writing Skill before integration; rule commits/hashes recorded in `manuscript/workflow_audits/s44_s45_approved_integration_20261111/RULES_READ.csv`. Current author-approved A--D instructions supersede historical planning/nanoprecipitation assumptions; no historical mainline restored.
- Source-first: integrated the locked two-paragraph S4.4 ending and seven-paragraph S4.5 opening into official local `04_results_discussion.tex`, retaining English headings. Table5 and S4.1--S4.3 bytes unchanged. Removed only superseded Fig9 heatmap discussion and three pure placeholder subsections. Latest author Fig9 PNG has (a) scores, (b) hardness, (c) tensile, (d) XRD; image bytes unchanged; wrapper now spans two columns with matching English caption and stable label.
- Six verified-identity BibTeX entries appended; existing Gerdt DOI/key reused. Actual XeLaTeX/latexmk/BibTeX build passed:21 physical pages,71 cited references, no fatal/undefined citations/undefined references/duplicate labels/missing characters/overfull hbox. Underfull hbox17 versus18; existing overfull vbox2 unchanged. Table5/S4.5 physical16, Fig9 physical17; actual page renders inspected.
- C/D raw ten-indent/SD provenance remains unclosed; A/B point-location linkage and citation evidence limitations remain explicitly listed in `OPEN_ISSUES.md`. Approved text preserved, no invented data or claim repairs. Model pipelines, scores/ranks, SHAP, raw experiments and image pixels protected. Independent sparse worktree used for Git; original dirty index preserved. Submit unmerged Draft only, then stop. Audit: `manuscript/workflow_audits/s44_s45_approved_integration_20261111/`.

## S4.4 table spacing - 2026-11-10

- Read live GitHub root/manuscript README rules at approved PR43 commit `86d5bd7264d006a8c25f088df772b0a1d92bfecc` before editing. Increased screening-role column from 0.17 to 0.24 textwidth so the flexible composition column narrows, Pareto rank shifts left and the C role can remain on one line. Uniform arraystretch, font, caption/label, all row values and scientific prose retained. Audit and source/PDF backups: `manuscript/workflow_audits/s44_table_column_spacing_20261110/`. Actual build and page QA recorded there. No scientific artifacts modified.

## Chapter 4 accidental-overwrite recovery - 2026-11-10

- Author reported replacing Chapter 4 with an older file. Compared current official Results source against approved PR43 commit `86d5bd7264d006a8c25f088df772b0a1d92bfecc`; 4.2-4.4 had reverted, while 4.1 and 4.5-4.7 were identical. Restored the exact approved Chapter 4 text, including the English S4.4 heading and `以4项任务的平均值表征响应水平。` No new prose or numerical changes.
- Live GitHub README/manuscript README/AGENTS read before restoration. Overwritten local source and existing PDF preserved in audit `manuscript/workflow_audits/ch4_accidental_overwrite_recovery_20261110/`. Actual build and protection checks are recorded there. No model, score/rank, SHAP, image, bibliography or raw experimental changes; no merge/reset/checkout. Remote approved Chapter 4 was already correct and did not require restoration.

## Author follow-up - 2026-11-10

- Read live GitHub root README, manuscript README and AGENTS at PR43 head `3bb026dd0b7be6848565f9775715dd2dfaf06215` before manuscript editing. Future manuscript edits must re-read current GitHub README workflow rules; all active manuscript headings remain English. Rules recorded in `manuscript/README.md`.
- Restored S4.4 English title `Applicability-aware candidate prioritization and validation-composition selection`; replaced the displayed mean(T1--T4) formula with the exact author text `以4项任务的平均值表征响应水平。` No scores, citations or other scientific prose changed. Prior S4.4 integration was already in the official local Results source; default GitHub content differs because PR43 is unmerged, not because the local source was omitted.
- Audit: `manuscript/workflow_audits/s44_heading_response_text_fix_20261110/`. Actual compile and protection results are recorded in `QA.json` and `PROTECTION.json`. Frozen models, candidate scores/ranks, raw experiments and images remain unchanged. No automatic merge.

## 0. Purpose of this file

Source-of-truth notice (P03 / Issue #4, 2026-10-23): the only formal authoring root is `C:/Users/user/Desktop/科研小论文/hea_v7/manuscript`. The review repository's current copy is `manuscript/`; `snapshot/` is historical provenance only. Always edit and build the formal local source first, then synchronize one-way and submit a Draft PR. Scientific differences between local text and earlier P01/P02 review patches are recorded, not silently overwritten. Current audit: `workflow_audits/p03_source_sync_issue4_20261023/`.

This file is the durable handoff log for future Codex/assistant chats working on the HEA_v7 manuscript. Future assistants should read this file first before doing any manuscript, LaTeX, citation, ML-summary, validation-composition, figure, or audit work.

This file summarizes the current manuscript state, protected boundaries, active terminology, citation status, and next gates. It is not manuscript prose and should not be copied into the paper.

Source status for this update: all requested source files/folders were found. `manuscript/PROJECT_HANDOFF_LOG.md` itself was not found before this creation.

## 1A. Current manuscript-facing mainline policy

The manuscript has exactly ONE active mainline. No alternative paths, no historical comparisons, no old-route vs. new-route discussion. The manuscript should read as if this is the only designed workflow.

The only manuscript-facing mainline is:

```text
Multi-objective collaborative screening framework
-> feature-optimized surrogate evidence from frozen artifacts
-> role-defined validation-composition prioritization
-> four prior experimental anchors: A/VC-4, B/VC-1, C/VC-5, and D/VC-6
-> laser-cladding experiments on a 316L stainless-steel substrate
-> candidate-level experimental feedback for HV, YS, UTS, EL, phase, composition-transfer, and manufacturing evidence
-> task-wise cross-process transfer calibration using the frozen source responses
-> AL-CAL1 information-acquisition experiment
-> five-point feedback update
-> AL-OPT1 final optimized composition within the approved design and experimental constraints
-> laser-cladding validation of the final composition and evidence-bounded composition--phase--microstructure--property interpretation
```

All future manuscript writing must follow this single mainline.

The seven role-defined VC compositions remain the upstream screening and provenance set. They are not a second manuscript route. The current experimental closed-loop starts from four selected prior anchors (A/VC-4, B/VC-1, C/VC-5, and D/VC-6), then uses one AL-CAL1 information-acquisition experiment before proposing AL-OPT1. The intended experimental sequence is therefore four prior compositions + one calibration composition + one final optimized composition.

`AL-CAL1` and `AL-OPT1` are auditable internal workflow identifiers. Manuscript prose should introduce them by scientific function (information-acquisition composition and final optimized composition) before using the identifiers. "Final optimized composition" means the composition prioritized within the frozen candidate space and approved feasibility constraints; it is not a global-optimality claim.

The task-wise transfer/active-learning method is the accepted downstream continuation of the frozen screening artifacts. Frozen source models, source responses, T1--T5 evidence, Pareto ranks, reference profiles, and the seven-VC provenance set remain unchanged. Real experimental feedback calibrates a separate low-dimensional target-domain layer; it does not authorize source-model retraining or ranking overwrite.

Current execution boundary: V3.1 establishes the approved workflow logic and software checks, but synthetic `CAND_36468` and `CAND_67951` are software-test outputs only and must never be reported as the real AL-CAL1 or final composition. A real final optimized composition may be reported only after the four prior candidate-level records are complete, a real AL-CAL1 is selected and measured, and the five-point update is executed from those real records.

## 1B. HPO exclusion policy

Derived HPO / Optuna / tuning experiments under `_ml_hpo_gap_closure_v1` and `reports/derived_ml_hpo_v1` are internal exploratory audits only. They are excluded from manuscript-facing Methods, Results, Discussion, and SI unless the user explicitly re-authorizes their use.

Do not use HPO to: claim model improvement over frozen baseline; refreeze models; replace mainline results; change candidate or VC ranking; support manuscript conclusions. HPO folders may be opened only as historical audit material.

## 1C. Old-route exclusion policy

Old CAND route, REP-CAND route, benefit-forward comparator, and previous candidate-ranking experiments are internal exploration history. They must not appear in manuscript-facing prose, figures, tables, captions, section titles, or SI. Do not write old-route vs. new-route comparisons. The manuscript must not discuss old mainline vs. new mainline or use the old route as a comparator.

## 1D. Hyperparameter provenance recovery policy

Recovering original model hyperparameters is allowed only as read-only provenance. The goal is documentation (SI robustness), not changing results. Allowed: inspect scripts/configs/logs/model objects in read-only mode. Forbidden: no training run, no HPO rerun, no saving new models into mainline directories, no ranking overwrite without explicit user approval. Any future recovery outputs must go to `manuscript/workflow_audits/_ml_hyperparameter_provenance_recovery_v1/` and be labeled `derived_recovery_only_not_mainline`.

## 1E. Narrative assumption

The substrate for the active experimental route is 316L stainless steel. 316L is the validation substrate and a source of process-dependent dilution/composition transfer; it is not the primary material innovation.

Coherent nanoprecipitation is excluded from the active mechanism narrative by user decision dated 2026-09-07. The manuscript must not claim, imply, or require a coherent-nanoprecipitate contribution. The experimental interpretation must be limited to the evidence actually supplied by nominal and measured composition, process metadata, SEM/EDS, XRD, hardness, tensile response, coating integrity, and any other completed characterization. Cellular/columnar morphology, XRD peak broadening, or hardness changes alone cannot establish a specific strengthening mechanism.

Experimental completion must be reported from candidate-level source records rather than assumed. Software-only or synthetic active-learning outcomes are method checks, not experimental validation.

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
- laser-cladding validation / 激光熔覆验证
- composition transfer / 成分转移
- reference-profile consensus / 参考剖面共识
- 316L validation substrate / 316L 验证基板
- experimental feedback / 实验反馈
- task-wise transfer calibration / 分任务迁移校准
- information-acquisition composition / 信息获取成分
- final optimized composition / 最终优化配比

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

1. Six task-line Spearman diagnostic figures are COMPLETE under `manuscript/workflow_audits/s3_2_taskline_spearman_diagnostics_20260605/` and `s3_2_hv_reg_spearman_vif_template_20260605/`. When S3.2/SI feature-space text is written, reference the per-task CSV and README files directly.
2. S4.1 text and Fig.4 are structurally integrated. Monitor citation substitutions (9 keys replaced from existing bib) for final accuracy review before submission.
3. Continue S4.2 planning and writing only after opening the relevant candidate/evidence-line audit packages under `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/`.
4. S4.3–S4.7 remain placeholders — blocked on experimental data.
5. Maintain mandatory handoff update (Section 12A/12B) after each completed section, figure, citation, or audit task.
6. Keep all Spearman figures as SI/S3.2 feature-space diagnostics; do not promote them to S4 main-result figures.
7. Fig.3 continues as the main-text model-family comparison figure; Fig.4 continues as the main-text task-wise performance figure.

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

## 12B. Completion gate for Codex/CC tasks

A substantive Codex/CC task is not complete until the following project-level traces exist:

1. A task-specific audit directory or draft directory with README / edit log.
2. A source trace file when data, citations, ML metrics, candidate scores, or experimental quantities are used.
3. A `Recent action log` entry appended to `manuscript/PROJECT_HANDOFF_LOG.md`.
4. Protected-artifact confirmation in both the audit README and final CC response.
5. A final verification command such as `grep -n` or `tail -n` showing that the handoff update was written.

If a task only produces planning instructions and does not modify project files, the final response must explicitly state that no project files were modified and that handoff update is pending until CC executes the plan.

Future prompts to CC must include the exact handoff path, the target section, and the expected log entry. A task that reports completion without handoff update should be treated as incomplete.

## 13. Current status label

- Introduction Chinese draft: structurally sealed and citation-clean.
- Manuscript as whole: not yet consistency-clean.
- Next gate: full-manuscript old-route residue cleanup before Section 2 rewrite.

## 13A. Repository and material-pool control

- Repository management record: `manuscript/REPOSITORY_MANAGEMENT.md`
- Latest repository audit: `manuscript/workflow_audits/repository_management_20260609/CURRENT_MANUSCRIPT_STRUCTURE_REPORT.md`
- Material pool location: `manuscript/material_pool_repository/snapshot_20260608/`
- Figure-output rule:
  - demo / trial / QC figures → `manuscript/figures_demo/` (proposed, not yet created)
  - final manuscript figures → `manuscript/latex/figures/`
- Formal figure promotion requires explicit approval and provenance recording.
- 202 legacy demo paths identified in `manuscript/latex/figures/` — migration pending.

## 14. Recent action log

- 2026-12-16: Applied 73 unique author-supplied English semantic/style edits to the independent English review copy; separated five conditional scientific/caption items. Compiled 22/11 pages, retained 49/5 citations and 15 images at 400 × 400 PPI. Chinese source, historical approvals, images, models and experimental records unchanged. Audit: `manuscript/latex/drafts/english_final/semantic_review/`.

- 2026-12-16: Assembled the English main/SI in the independent `english_final/` directory from PR #77 at 749f3e32 and Chinese basis 39d7e0d5, using the latest author-task abstract. Compiled 22 main and 11 SI pages; 49/5 references and all 15 images at 400 × 400 PPI. Formulas, data, Chinese source and research assets preserved. Status: ENGLISH_BUILD_READY_WITH_REVIEW_ITEMS. Trace, checks and open decisions: `manuscript/latex/drafts/english_final/`.

- 2026-12-15: Applied the pinned author-approved Abstract V2 and exact D EDS patch to the independent 400 DPI review at 4c310b28. Both matches verified; main 19 pages, SI 10 pages, 49 main references and unchanged figure/table placements and 400 DPI assets. Formal sources, original figures, data and frozen assets preserved. Audit: `manuscript/latex/drafts/condensed_20261209/revision_20261215/R09_text_v2/`.

- 2026-12-15: Updated the independent 400 DPI review to Layout V5 using the author-specified main Fig. 7, with existing text continuing below it in the right column on p9. Figure caption and SI figure unchanged; original files and V4 PDF preserved. Audit: `manuscript/latex/drafts/condensed_20261209/revision_20261215/R09_layout_v5/`.

- 2026-12-15: Layout V4 fills the long V3 p10 column gap with the following text. Fig. 8 and Table 3 share p10, main remains 19 pages, paired SI remains 10, and all figures remain 400 × 400 PPI. Scientific content and earlier PDFs unchanged. Audit: `manuscript/latex/drafts/condensed_20261209/revision_20261215/R09_layout_v4/`.

- 2026-12-15: Built Layout V3 on Draft PR #76, strictly in the independent condensed draft. Main 19 pages, companion SI 10 pages, 13 main figures verified at 400 × 400 PPI with all V2 derivatives reused. The formerly empty p13 column is populated; Fig. 6/7 remain top-aligned figure pages and p10 has residual column space. Original images, scientific text, formal sources, bibliography, frozen results and earlier PDFs unchanged. Audit: `manuscript/latex/drafts/condensed_20261209/revision_20261215/R09_layout_v3/`.

- 2026-12-15: Completed the second 400 DPI review layout pass in the independent condensed draft only. Rebalanced figure/table float anchors and section boundaries; final main PDF 20 pages, Fig. 1–13 mean delay 2.46 → 0.77 pages and all 13 at 400 × 400 PPI. Approved text, SI, v1 review PDF, formal manuscript, original images, bibliography, experiment and frozen ML artifacts preserved. Audit: `manuscript/latex/drafts/condensed_20261209/revision_20261215/R09_layout_v2/`.

- 2026-12-15: Integrated R01–R07 into the independent condensed review copy only, using the pinned R09 instructions and preserving approved Section 3.5. Built the R08/R09 400 DPI review pair: main 19 pages / 49 references; SI 10 pages / 5 references; 15/15 placed images measured at 400 × 400 PPI. Formal sources, original images, BibTeX, raw data and frozen artifacts were not modified. PDFs and the reproducible package with B/C images remain local. See `manuscript/latex/drafts/condensed_20261209/revision_20261215/R09_integration/PDF_QA.md` for checks and pending author decisions.

- 2026-12-15: Issue #73 / Draft PR #72 — R06 Discussion author-approved archive. `manuscript/latex/drafts/condensed_20261209/revision_20261215/R06_discussion/` now holds `APPROVED_SECTION_3_5.tex` (byte-identical to PR #75 commit 050b7baab0bd62b624eec6a6cdf5443d97e6c2a0), original V3 section, source trace and README. R05 evidence remains at PR #74 fd9513cd4b1c8e2caa810dd14b3bee15d0f6ad1f; R06 uses D→B→C→A, Fig.9–13, R1–R14. R07 pending author review; its current baseline and next review requirements are in `R07_references/R06_APPROVED_CITATION_BASELINE.csv` and `NEXT_REVIEW_AFTER_R06.md`; target 50–60, preserve school six. R01–R04 approved files, active TeX, formal manuscript/BibTeX, model/ranking, experimental data and figures untouched. No local Codex, build or merge; final integration via R08/R09 only.

- 2026-12-15: R05/R07 ROUND1_PARTIAL_EVIDENCE_LOCATED. Baseline 4e8bc1a5f15f10dcde849861aa10fc365e12de9f; 26 claims, 18 DOI-target evidence-access trials (14 body evidence located, four incomplete), 66 main/10 SI/71 union citation keys; six school coauthor candidates protected pending publisher affiliation/claim verification. R05 evidence cards, cross-citation trace and Codex acquisition task; R07 baseline. No formal manuscript/model/data/figure/bibliography modifications. No full-audit completion claim. manuscript/latex/drafts/condensed_20261209/revision_20261215/R05_mechanism_evidence/

- 2026-12-15: R04 Fig.6/7 AUTHOR_APPROVED_TEXT_ARCHIVED / INTEGRATION_PENDING. Archived author-approved 3.2–3.3, revised captions and SI SHAP section; author specified original complete Fig.7 as one SI figure, original image blob a94ef7d214159cd55293420a58a5001cc1795a7e preserved in R04. Read-back/static reference checks pending final compile; new author-composed high-resolution Fig.6/7 to be supplied from local originals, not recreated from chat previews. No activity TeX, models, frozen data, formal figure or bibliography changed. Audit: manuscript/latex/drafts/condensed_20261209/revision_20261215/R04_figures_6_7/

- 2026-12-09: AUTHOR_APPROVED_ABSTRACT_V4_INTEGRATED. Applied the nine author-approved Chinese sentences only to the abstract environment in manuscript/latex/main_elsevier.tex, based on PR #70 at 4333522df1a19caa922c409e70b08d3908d929f4. Nine sentences match after reversing LaTeX formatting; 37 protected file hashes match. XeLaTeX/BibTeX passed; local main_elsevier.pdf updated (30 pages, abstract p. 1, 87 references unchanged). No changes to other formal text, figures, bibliography or frozen results. Audit: manuscript/workflow_audits/abstract_v4_author_final_integration/.

- 2026-12-09: S4.5 DBCA author-final integration, AUTHOR_FINAL_INTEGRATED_REVIEW_REQUIRED. Applied the SHA-256-pinned mechanism.docx (45 Chinese paragraphs), two authorized C science edits and one DOI-deduplicated Wang 2018 bibliography entry. Preserved Fig. 9 and the D/B/C/A figure order and captions. XeLaTeX/BibTeX local review: 30 pages, 87 cited entries, Figs. 9–13, no overfull boxes, unresolved references or missing glyphs. Audited pages 14–25 and 31 protected hashes; B/C image provenance still pending, no asset publication. Audit: manuscript/workflow_audits/s4_5_dbca_author_final_integration_20261209/.

- 2026-12-09: S4.5 C AUTHOR_TEXT_INTEGRATED / FIGURE_QA_PENDING. Integrated the 11 author-approved paragraphs from PR #67 (93988d3cb711cf53df110082fb15d2d7de5dfd32), five DOI-deduplicated entries, and four Skill files pinned to 920110afeed658b4672caf1c9620e1e87a89049b. D/B/C/A order retained; local composition breakpoints replaced D's forced line break. Local XeLaTeX/BibTeX review build: 30 pages, 88 references, zero overfull boxes, Figs. 10/11/12/13. B/C provenance approval remains pending; review PDF and unapproved images stay local. Protected artifacts unchanged. Audit: manuscript/workflow_audits/s4_5_c_formal_integration_20261209/.

- 2026-12-08: Reordered Section 4.5 mechanism blocks to D, B, C (source-only TODO), and A; retained the synthesis TODO last. Fixed the D nominal-composition column overflow with a local line break. XeLaTeX/BibTeX passed (27 pages, 83 references, no overfull boxes); Fig. 10/11/12 now correspond to D/B/A. Approved prose, figures, bibliography and frozen results unchanged. B image QA remains pending. Audit: `manuscript/workflow_audits/s45_order_and_formula_wrap_20261208/`.

- 2026-12-08: AUTHOR_TEXT_INTEGRATED / FIGURE_QA_PENDING. Integrated PR #65 pinned B text (nine paragraphs, normalized parity), caption and Choo 2021 into the current manuscript on a separate review branch based on PR #63. C and synthesis TODOs retained. Synchronized the three approved 4.5 Skill updates. Local XeLaTeX/BibTeX review uses the pre-existing B PNG; its source scale, registration, scan-axis and fracture annotations are still pending. No image or reviewed PDF with unapproved assets promoted to Git. Audit: manuscript/workflow_audits/s4_5_b_approved_integration_20261208/.

- 2026-12-02: MIAO_LITERATURE_INTEGRATED_REVIEW_REQUIRED. Applied five author-approved Introduction/Section 4.5 edits and added six DOI-verified references, cited seven times. XeLaTeX/BibTeX passed (25 pages, 82 references in first-citation order); audited the rendered passages. Original figures and scientific records unchanged. Source PDFs not independently archived in this session. Local compiled PDF contains pre-existing A/D figure revisions, so it is not included in PR #63. Audit: manuscript/workflow_audits/miao_literature_integration_20261202/.

- 2026-12-01: AUTHOR_APPROVED_TITLE_HEADING_CAPTION_INTEGRATION. Locked the final English title, applied the 15 approved heading fields and 11 reviewed English figure captions, and synchronized the title skill, READMEs and planning registry. Table captions and all other manuscript content unchanged. XeLaTeX/BibTeX passed (24 pages, 76 references); title and all figure pages rendered. Fig. 1 licensing and curve lineage, Fig. 9 curve lineage, and an extra Fig. 11 (d) graphic tag remain pending. Local A/D assets preserved; the locally compiled PDF and all-page preview are excluded from the review commit. Audit: manuscript/workflow_audits/title_heading_caption_integration_20261201/.

- 2026-12-01: TITLE_CAPTION_SKILL_REGISTERED_FOR_REVIEW: Added local_skills/hea-v7-title-caption-writing/ with quantified casebook, manuscript proposals and checklist; registered in both READMEs. Author accepted proposed section headings in principle; paper title exact wording and figure/table captions await final review/integration authorization. PR #61 baseline ab909fbd660a18bd1426a72bd46131ca49c88b31. Documentation only; no LaTeX build or scientific computation, formal manuscript/figures/data unchanged by planned diff. Fig.1 source/license and curve-level provenance remain pending. Audit: manuscript/workflow_audits/title_caption_skill_20261201/.

- 2026-12-01: AUTHOR_APPROVED_FORMAL_INTEGRATION: Section 2 and Fig. 1 caption copied exactly from the author handoff; used the replacement Fig. 1 PNG without editing it. XeLaTeX/BibTeX passed (25 pages, Fig. 1 on p. 3, 76 references). Figure is raster at 1475 effective ppi with visibly sans-serif graphic typography; verify small inset labels, vector submission asset and source/permission before submission. Official tensile numbers match, but curve-level provenance and external schematic license are unverified. 58 protected input hashes unchanged. Audit: manuscript/workflow_audits/s02_fig1_author_approved_integration_20261201/.

- 2026-11-27: AUTHOR_REQUESTED_ABSTRACT_V3_INTEGRATED: Replaced only the abstract prose in manuscript/latex/main_elsevier.tex from handoff 2495378253f66d187f8401cd9742b2131e9c399a (blob a1b2962bba1c912f7e8a63cff3228234a61b09d2). Exact V3 parity 7/7; retained the handoff's micro PR-AUC 0.932 wording and existing split frontmatter. XeLaTeX/BibTeX passed: 25 pages, 76 references, no new warnings. Introduction and five Chinese keywords remain on p. 1; the V3 PDF replaces the formal manuscript PDF. All 59 protected hashes matched. FINAL_REVIEW_PENDING_B_C. Audit: manuscript/workflow_audits/abstract_formal_integration_20261126/ (ABSTRACT_V3_*).

- 2026-11-26: FRONTMATTER_LAYOUT_UPDATED: Added a reversible split title-page layout for installed elsarticle 3.5 (23% ARTICLE INFO, 4% gutter, 73% ABSTRACT). Translated the five keywords in order and disabled the two preliminary placeholder pages without deleting their contents. Abstract V2 parity 10/10; 58 protected hashes matched; XeLaTeX/BibTeX and native fallback passed. The complete PDF has 25 pages, 76 references and no new layout warnings. Scientific content and figure files unchanged. FINAL_REVIEW_PENDING_B_C. Audit: manuscript/workflow_audits/elsevier_frontmatter_layout_20261126/.

- 2026-11-26: AUTHOR_APPROVED_ABSTRACT_V2_INTEGRATED: Replaced Abstract V1 with the sole approved V2 at eaffec33a6645e5aae0fd04c367f8d037ea175f8 (blob 39ed7e64ab43a8988b6b4bd8e803e56f666406ee) on PR #60. Reverse-format parity 10/10, 58 protected hashes matched. XeLaTeX/BibTeX passed: 27 pages, 76 references; Abstract p. 3, no added warnings. Historical V1 records and Skills unchanged. FINAL_REVIEW_PENDING_B_C. Audit: manuscript/workflow_audits/abstract_formal_integration_20261126/.

- 2026-11-26: AUTHOR_APPROVED_CURRENT_STAGE_INTEGRATED: Backfilled the approved Chinese Abstract from handoff 06b89a0027d0fada90bd06f9ae274d553a1498da, blob aee05efdcc0b2b2bd93e9fcd17f6ad49082f02a9, on PR #59 baseline 7179ae9fa61236004e87ce29e100e86e1c87eeff. Reverse-format parity passed. Registered the dedicated Abstract skill in both READMEs; retained the earlier draft and its evidence trace as historical. FINAL_REVIEW_PENDING_B_C. XeLaTeX/BibTeX passed (27 pages; Abstract physical p. 3; 76 references). No other prose, figures, data or frozen results changed. Audit: manuscript/workflow_audits/abstract_formal_integration_20261126/.

- 2026-11-26: AUTHOR_APPROVED_CURRENT_STAGE_INTEGRATED: Backfilled the approved Conclusions overview and five items from handoff 79d5669bcd51044d0dada492c16919fad43b1e02, blob ae370372a0e1eb5f73fa9b294f88f5529fc859f5; reverse-format parity passed. Registered the dedicated Conclusions skill and README entries. FINAL_REVIEW_PENDING_B_C; no other sections, figures, bibliography, experimental data or frozen results changed. XeLaTeX/BibTeX passed: 26 pages, 76 references, Conclusions on physical p. 22. Audit: manuscript/workflow_audits/conclusions_formal_integration_20261126/.

- 2026-11-26: Applied author-approved validation role harmonization R01-R17 after ChatGPT review (handoff f00a63db5817152d9a31eaef89560bb4746ff43b; JSON blob 0835dfb8b3805dfce9fa5de355c3636098a1b36e). Exact parity against PR #57 plus 17 replacements. XeLaTeX/BibTeX passed (26 pages; Table 5 physical p. 16). Table fits; D opening composition-line overflow recorded without changing approved text. Bibliography, figures, research data and frozen results unchanged. Audit: manuscript/workflow_audits/validation_role_formal_integration_20261126/.

- 2026-11-25: Applied only author-approved citation wording patches C01-C07 from 0d5762140035e5d75479c74d3b2661d7bc7f5f00 (blob d1f41eb1b6b6b9d68371cc19750158cbe6b9d352) after ChatGPT review. Exact parity against PR #56 plus seven replacements; no other prose, BibTeX, figure, experimental or frozen inputs changed. XeLaTeX/BibTeX passed (26 pages, 76 references). Audit: manuscript/workflow_audits/citation_style_revision_20261125/.

- 2026-11-25: Backfilled the author-approved Alloy A eight paragraphs after D following ChatGPT scientific review (handoff 831b60ffd344fa64efc0d24c53a7f9159d719e4b, blob 36e1600ae0d4978929bed2aee28a25e35c18002d). Reverse-normalized text matched all eight paragraphs; Fig. 11 uses the specified Acombo unchanged, Yu reference appended only, and the XeLaTeX/BibTeX build passed (26 pages; Fig. 11 physical p. 21). D, other sections, B/C/summary placeholders, other figures, raw data and frozen artifacts protected. Audit: manuscript/workflow_audits/s45_a_formal_integration_20261125/.

- 2026-11-24: Applied the author-approved Alloy D EDS correction following ChatGPT scientific review, from commit `183d60422c1bd3be8a0db73b774585909a91a063` (blob `93567a8dddbe16a3a8526e1f3fe6499b6048bdd9`). Replaced only the designated span in paragraph 3 and Fig. 10(d) caption; removed two resolved source comments. XeLaTeX/BibTeX passed (23 pages, 75 references). No bibliography, other prose, images, experiment data, models or frozen results changed. Audit: `manuscript/workflow_audits/s45_d_formal_integration_20261124/`.

- 2026-11-24: Section 4.5 Alloy D backfilled after Fig. 9 from pinned author handoff `6a6e0076ea3b92a32711a3df60e5b520709ca4cc`; all seven paragraphs represented, with one conflicting Ni/Co line-scan sentence retained in a source comment for author review. Fig. 10 uses the existing Dcombo unchanged. XeLaTeX/BibTeX build passed (23 PDF pages; Fig. 10 physical p. 19). A/B/C remain source-only positions. No other section, data, frozen model, scores, rankings, SHAP or existing figures changed. Audit: `manuscript/workflow_audits/s45_d_formal_integration_20261124/`.

- 2026-11-24: Section 4.5 D integration awaits the seven author-approved paragraphs; the supplied attachment contained only instructions and the figure caption, not the approved paragraphs. The PR #53 research draft was not substituted. No manuscript, figure or protected data changed. Intake: manuscript/workflow_audits/s45_d_formal_intake_20261124/.

- 2026-11-09: Author-approved Section4.4 formally integrated without prose polishing. Preserved non4.4 Results bytes and complete Methods bytes; supplied A-D table and captions applied, Fig9 wrapper now uses existing A-D PNG. Added only4 verified missing references;6 approved keys resolve as60-65. Fresh20-page XeLaTeX/latexmk build:0 fatal/undefined cite/ref/duplicate label/overfullhbox/missingchar;17underfullhbox and2 pre-existing Fig7vbox warnings retained. Fig8/Table5/Fig9 physicallypage16;4.4 starts15 and ends17. Original table label retained; automaticallyTable5 because Methods already has4 tables, not manuallyrenumbered3. B/C15.6percent retained;fullprecision15.7085percent recorded. S3.4 proposal only, not applied. No frozen model/score/rank/profile/SHAP,source image or experimental data modified. Audit: manuscript/workflow_audits/s44_approved_integration_20261109/. Separate writing DraftPR;PR42 remains unmerged.

- 2026-11-09: S4.4 literature-pool continuation for PR42 completed: seven original papers audited and seven additional DOI-unique records appended; evidence reading levels, preceding-section DOI/key reuse, frozen 75885/30271 lineage, A-D/VC mapping, and actual Fig8/Fig9-versus-wrapper/PDF discrepancies recorded. No official prose/BibTeX/PDF, models, candidate scores/ranks/profiles, figures or experiments changed or recomputed. No compilation and no merge. Pending independent scientific review. Audit: manuscript/workflow_audits/s44_literature_audit_20261109/; pool: manuscript/material_pool_repository/literature_pools/s4_4_candidate_prioritization_20261109/.

- 2026-11-04: Issue39 author-approved Section4.3 formally integrated from handoff a9f3864bd710c68491ba3b015dd979bf23f5afe4, not PR38 review prose. Preserved all10 approved paragraphs and SHAP values; only TeX/reference typography and3 measured same-group citation-order fixes applied. Added13 verified-identity BibTeX entries (including Zhuang2025, DOI10.1016/j.apsusc.2025.163085, L2) and repaired Toda author encoding. Corrected only Figure7 caption(c)=UTS-high,(d)=YS-high after actual-image check; image pixels unchanged. Final serial XeLaTeX/BibTeX/XeLaTeX/XeLaTeX exit0:21 physical pages,65 printed references,118 BibTeX entries;4.3 startsphysical12,Figure7physical14,4.4 followsphysical15 right column. Fatal/undefined-citation/undefined-reference/duplicate-label/missing-character/overfull-hbox=0;underfullhbox20(previous18),two inherited overfullvbox unchanged. One intermediate VSCode automatic-build collision truncated aux; waited for editor build completion and rebuilt serially without configuration changes. Five prior fulltext gaps and Lee/Feng/Liang/Ren evidence-scope concerns remain explicit, not silently edited or declared resolved. Other local sections, frozen models/SHAP/rankings/figures and raw experiments protected. Pre-existing local/remote protected dependency differences are documented, not overwritten. Audit: `manuscript/workflow_audits/s43_final_integration_20261104/`. Next gate: independent author review of scientific pending items; no automatic merge.

- 2026-11-02: PR27 author-locked Section4.2 seven-paragraph text integrated into the latest formal local manuscript, with only figure-reference, percent and L1_2 TeX adaptation; no citations added and references.bib unchanged. Figure4/5/6 images and wrappers, S4.1 and all Results text from4.3 onward are byte-protected. Actual forced XeLaTeX/BibTeX build succeeded:20 physical pages,58 printed references (64 before); Figure4/5/6 remain physical11/12/13. Fatal/undefined-citation/undefined-reference/duplicate-label/missing-character/overfull-hbox=0;18 underfullhbox (20 before), two inherited5.6866pt overfullvbox. All20 pages rendered and inspected. IMPORTANT AUTHOR_SCIENCE_DECISION_PENDING: Fig6(d) macro .752 omits unknown phase due to table/prediction label-string mismatch; all-nine-label audit gives .71349; eight prevalence values disagree with4957-record source; Fig5 mixes benchmark baselines and seed-score-averaged final endpoints. Approved wording/numbers/images retained, not silently scientifically cleared.11 inherited descending citation groups outside4.2 recorded without unauthorized edits.1491 paths checked,1489 protected paths unchanged; no model loading/training/inference, SHAP, screening, ranking, T1--T5, profiles, VC/A--D, bibliography or experimental data changes. Audit: `manuscript/workflow_audits/s42_author_final_integration_20261102/`. Next gate: independent review of the three metric provenance issues; no automatic PR merge.

- 2026-11-02: Author-supplied Fig4 placement repaired after explicit user authorization. Used the existing local `manuscript/latex/figures/fig4/fig4.png` unchanged; added only `height=0.85\textheight,keepaspectratio` to the active wrapper. The oversized float queue cleared: Section4.1 physical10, Figure4 physical11/printed9, Figure5/6 physical12/13; Table3/4 remainphysical9. Rebuilt the actual formal PDF after reader lock release;21 pages and64 reference numbers unchanged. Image/source prose/data/models/rankings untouched;1491 hashes checked with only wrapper/PDF authorized changes. Updated Draft PR25 with the supplied image bytes, wrapper and actual new PDF, without merging. Audit: `manuscript/workflow_audits/fig4_float_placement_fix_20261102/`.

- 2026-11-02: PR24 author-locked Section4.1 integrated into the latest formal local source, exactly matching the prepared five-paragraph TeX with the original closing interpretability sentence retained for AUTHOR_SCIENCE_DECISION_PENDING. Verified all eight DOI identities; added only Rickman2018/2019 and reused six canonical keys. Actual serial XeLaTeX/BibTeX build produced23 pages/64 printed references (S4.1 numbers35--42); fatal/undefined/duplicate-label/missing-character/overfull-hbox/BibTeX errors0.1491 hashes checked:1488 protected files unchanged and3 authorized targets changed. Section4.2--4.7 suffix and Sections1--3/5 remain byte-identical; no figure/model/data/ranking change. Current pre-existing newer Fig4 PNG differs from the historical plot audit, so its generator/membership provenance remains pending. PDF layout review found Figure4/5/6 delayed to physical18/19/20, first Figure4 referencephysical10; float-height warning and sparse float pages documented, no unapproved wrapper adjustment. New independent Draft publication; no PR merged. Audit: `manuscript/workflow_audits/s41_author_final_integration_20261102/`.

- 2026-11-02: Located the six frozen Figure4a task releases already present in local `data/releases/` (HV regression/HV-high 530 each, YS-high 1067, UTS-high 538, EL-good 617, phase-risk 4957). All six SHA256 values match the 2026-10-28 Figure4a integration audit; no data changed. Prepared byte-identical copies for an isolated private review branch at the exact `data/releases/` paths, with provenance and denominator checks. The old v4 plotting script still has global first-task membership deduplication and whole-row ratio filtering; locating data does not repair that algorithm. No figure, manuscript, model, candidate score or ranking changed, and no model was trained. Audit: `manuscript/workflow_audits/fig4a_source_recovery_20261102/`.

- 2026-11-02: Section4.1 reviewed minimal citation correction applied to the latest formal local source against PR18 ab061e31e47816c5bbf992d04e02a557b05ebea3: exactly3 citation-group swaps and2 short evidence/terminology phrases; only Borg2020 and Zhang2025 appended to BibTeX, He/Zhao canonical keys reused. Six real identities checked,0 overlap with actual34 Ch1-3 references;5 official2025 JIF checks pass and Li2023 JAC remains publisher/Clarivate-direct metric pending (library JCR certificate registered separately). After owner released PDF lock and editor build ended, actual serial forced XeLaTeX/BibTeX/xdvipdfmx build passed:20pages,62 printed references/103 pool entries, actual4.1 numbers35-40;fatal/undefined citations/references/duplicate labels/missing glyph/overfullhbox/BibTeX warnings0;underfullhbox20->18,existing vbox2 unchanged. All20 pages rendered/reviewed; S4.1 p10,Fig4 p11,Fig5 p12,Fig6 p13,Tables3/4 p9 unchanged.1485 hashes checked:1482 unchanged and only authorized Results4.1/BibTeX/PDF targets differ;4.2-4.7 byte suffix,3.4/3.5,figures,models,scores,ranks,A-D/raw experiments protected. Fig4a membership bug remains unresolved. Pre-existing local-vs-parent Fig1 caption and Fig1/2/7 PNG differences recorded,not overwritten or synchronized outside this task. Child Draft PR against PR18 only;no existing PR merge. Audit:`manuscript/workflow_audits/s41_local_final_build_20261102/`. Next gate: author review of the actual local PDF and separately authorize remaining figure/source synchronization or scientific plotting repair.

- 2026-10-29: Section4.5.1-4.5.4 supplemental literature/PPT evidence audit completed against planning commit04eff0e07c6a45ebdc387dc5138adba188a4d68d, preserving PR14's37-paper pool and the actual34 Chapter1-3 exclusions. Independently checked16 new DOI-distinct candidates; zero overlap;3 pass the official named2025 JIF gate,13 remain metric-unverified. Four new claim-specific L3 full texts reviewed (N01/N07/N08/N11; N11 simulation only), plus reused A04; priority-eight full-text target remains unmet (2/8). Three unapplied BibTeX proposals only. PPT4.1-4.4 maps to formal4.5.1-4.5.4, not existing4.1-4.4. Original Jiangxi reports resolve preliminary A/B elongation-version differences; fixed A hardness subset and C/D statistics remain provenance gates. Exact measured1at.% Fe-Co comparator not found; D OOD is one validation case, B2 risk is morphology/loading conditional, and UTS-minus-YS is not hardening rate. No formal text/BibTeX/PDF/figure/model/score/rank/experimental edits, build, hardness recount, SHAP or training. Bounded audit only; separate Draft PR, no merges. Next gate: author review of evidence/access/definition holds before any4.5 writing. Audit: `manuscript/workflow_audits/ch4_5_ppt_literature_codex_20261029/`.

- 2026-10-29: Chapter4 literature-pool discovery/evidence audit completed against planning branch f0653285b20a2d14c051d8d3d16167b71725060e (paper baseline PR12 cfe8ef97eb56f9719300d48b4ed93224938845a4). Screened original27 plus10 new DOI-distinct candidates; zero overlap with actual34 Chapters1-3 works. Strict official2025 JIF>=6 nonreview pool21, including8 new;15 candidates remain JIF-unverified and Ma2024 is excluded as a review. Verified21 claim-specific full texts, including12 A-priority papers; L4 quantitative checks0. Twelve user-PDF seeds yielded709 unique citation relations (672 backward/37 forward); OpenAlex429 coverage limits retained. Wrote section/figure claim maps, G01-G12 gaps, future duplicate-replacement plans and unapplied BibTeX proposals only. No manuscript/BibTeX/PDF/figure/model/ranking/experimental edits or build;1127 current-task hashes unchanged, prior734-source recheck includes349 raw experiments. Fig2 PNG differs from prior audit but already matched that updated hash at task start and was preserved. Separate Draft PR only, no merges. Next gate: author review and lawful full-text/JIF completion, especially rare-label PR metrics, SS316 dilution geometry and same-alloy as-clad mechanisms; no automatic Chapter4 writing. Audit: `manuscript/workflow_audits/ch4_literature_pool_codex_20261029/`.

- 2026-10-29: Local final Ch1-3 citation reconciliation executed from PR8/PR9 review records while preserving later PR11 formal source (`e34a043dd9948c2688d03716a529a1bceed75515`). Captured dirty-master status, fetched both review branches into isolated local Git storage, downloaded/read all8 requested review files, and made recoverable27-file source/BibTeX/main/PDF backups with SHA256.12 repair checks passed: requested DOI/author/volume/page, UTS-not-YS, Giles-in-S2 and Zhao-in-S3.1 changes were already applied. Only remaining source adjustment this round: Cantor2004 volume `375-377` -> `375--377` (TeX range encoding, no numerical/claim change). No section prose changed; no references added/deleted or old paragraphs restored. Ten live metadata checks all matched;3 optional older candidates registered but not inserted without a needed, verified claim. Fresh final XeLaTeX/BibTeX/xdvipdfmx build20pages,61 rendered references/101 pool entries; Ch1-3 has34works/34occurrences with correct first-use and ascending groups. Fatal/undefined/duplicate/missing-glyph/overfull-hbox0; underfull20/vbox2 unchanged. Full20-page renders reviewed; Fig1-9/Table1-5 positions and Fig4a/b/c/caption intact.734-file protection check passed; 3.4/3.5/4.1/A-D/models/ranks/figures/raw experiments unchanged. Remaining Wu/Du/Joseph/Li full-text gates, inactive-pool uncertainties and15 inherited protected Section4 descending groups are explicitly recorded, not declared solved. New independent Draft PR based on current PR11 branch, no automatic merge; no further literature expansion. Audit:`manuscript/workflow_audits/ch1_3_citation_local_final_20261029/`.

- 2026-10-29: PR11 final citation review response completed locally against base `773c0065b852be2670ef3c240c15d5913c0dced7`, following author reviews5694285212/5694357196 (latter controlling). Removed Chao from the process-definition sentence while retaining its named experiment/dilution observation and Liu's microstructure citation. Replaced the earlier Joseph/Kaspar generic-risk citation with a narrowly supported Wu2022 phase/mechanical-response sentence; both named original experiments retained. Replaced only S3.1's Alvi key with the full-text-checked Zhao2025 methodological review; S2 unchanged. Clarified Li2019/Chen2024 local-order/heterogeneity attribution; replaced unsupported compound remelting/stress/pore/crack wording with Chao's observed dilution and a narrow Du2021 substrate-sensitive cracking statement. Added three DOI-deduplicated entries; no prior BibTeX entry or PR8-11 correct repair reverted. Ch1-3 now34 works/34 occurrences; Chao[15],Joseph[11],Kaspar[12],Alvi[21] each once, groups ascending. Full XeLaTeX/BibTeX build20pages: fatal/undefined citation/undefined reference/duplicate label/missing glyph/overfull hbox0; underfull hbox20 and existing overfull vbox2. All pages rendered; Fig1-9/Table1-5 page locations unchanged.734-file protection check: zero unauthorized changes; S3.2-S3.5 and Sections4/5 byte-protected. Wu/Du qualitative adopted claims are publisher-abstract-supported; full texts unavailable. Joseph/Li existing claims are explicitly L2-supported; exact figures/specimen/processing details remain L4-pending, not false references. No more corpus expansion authorized; next gate is author review of the scoped response and remaining full-text limits. Audit:`manuscript/workflow_audits/pr11_final_reference_revision_20261029/`. Continue the same unmerged Draft PR11; no model,data,score,rank,figure or raw-experiment changes.

- 2026-10-29: Formal Chapters 1-3 literature audit/expansion and controlled source-first integration completed against `audit/literature-corpus-and-skill-20261029` (handoff SHA `3276de4fd5a7ad64cad0e451e6e121c803904ce0`). Screened 319 initial DOI candidates; the identity-cleared library contains 303 records graded separately as L1=261, L2=25, L3=13 and L4=4, not 303 full-text-validated claims. Located 17 supplied research PDFs by SHA256 and excluded one CAPTCHA; obtained 10 additional lawful full papers. Executed six theme searches and bounded one-hop tracing for 12 seeds, retaining API rate-limit/coverage failures. Integrated five new cited entries and four existing studies into Chapters 1-3; quarantined four unused wrong-DOI entries and repaired Rao author encoding. Preserved the latest approved local source instead of older GitHub/copy prose. Actual source changes: Introduction, Section 2, two S3.2 citation locations and references.bib. Joseph named example now uses Joseph2022 alone; the later Kaspar example becomes a distinct correctly attributed Chao2017 example; Wen's seven experimental loops are distinguished from alloy count. Necessary repeated references remain valid. S3.1, S3.3-S3.5 and Sections 4/5 remain byte-identical; 734-file protection check found no unauthorized changes. Final formal XeLaTeX/BibTeX build: 20 pages; fatal/undefined citation/undefined reference/duplicate label/missing character/overfull hbox=0, underfull hbox=20, existing overfull vbox=2. Full PDF rendered/reviewed. Next gates: full-text checks for Joseph2022/Li2023 and narrower primary evidence for the composite processing-defect sentence; corpus L1 items are not adoption approvals. No model, score, ranking, A-D composition, image or raw experiment changed. Audit: `manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029/`. Publish only a new unmerged Draft PR, retaining PR8/9's correct prior repairs.

- 2026-10-29: Whole-manuscript citation deduplication V2 completed only in a new independent review copy at `manuscript/workflow_audits/ch01_ch03_reference_dedup_v2_20261029/`. Actual compiled aux verified 74 citation occurrences, 74 unique keys/DOIs, zero repeated sources, zero named-example multi-paper citations, and zero descending citation clusters. Preserved the Kaspar B2 example; retained only Joseph2022 (V1 [9], V2 [11]) for the Al/Ti/yield example. With explicit user approval, replaced only the later Kaspar homogenization example with the distinct Wang2017 laser-fabrication/aging/compression study. Other non-citation text unchanged. Fifteen research-reference entries added to the copy, with evidence limitations recorded. Copy PDF: 21 pages; fatal/undefined/duplicate-label/missing-glyph/overfull-hbox = 0; underfull hbox = 22 and existing overfull vbox = 2. Formal manuscript, bibliography, PDF, figures and protected scientific artifacts unchanged; no Git commit or upload.

- 2026-10-29: Chapters 1-3 citation review completed in an isolated review copy only. Created a 40-paper published-journal download-screening catalogue with DOI metadata, evidence grades and process/material limits; made six provisional citation-source substitutions and one intra-cluster ordering correction in the copy, without changing any non-citation manuscript text. Named-author Joseph/Kaspar repeats retained where another paper would contradict the unchanged author/result statement. Formal LaTeX sources, bibliography, PDF, figures, frozen results and experimental data unchanged; only this project log received a task record. Copy build and protection checks: `manuscript/workflow_audits/ch01_ch03_reference_review_20261029/`. No Git commit or upload. All proposed new sources require author full-text review before formal adoption.

- 2026-10-28: Section4.1 final author-approved text from handoff/s41-codex-final-20261028 at2515c4bb0fbd10b3fe17d0297f39d747c374cfc0 integrated exactly into formal local source by subsection only. All4.2-4.7 and Methods3.4/3.5 bytes preserved; Table4 remains single-column on physical page9. Seven reference identities rechecked against Crossref/publisher evidence; formal bibliography only repaired B2 author-name mojibake, while the older original-repository baseline required separately audited metadata/historical-marker cleanup. Both formal and exact-PR source builds passed20pages,0fatal/undefined cite/ref/duplicate labels/overfullhbox; formal underfullhbox19 and overfullvbox2,PR25 and2. All20pages in each version rendered and inspected. Figure4 physical page11 after first4.1 mention on10; Figures5/6 pages12/13;Table3/4 page9. Isolated FloatBarrier trial caused a mostly empty right column and was rejected; figure4 remains within the reading flow of4.2, explicitly an unresolved layout limitation. Scientific release remains PROVISIONAL: Figure4a global projection de-duplication loses task membership and skips EL summary; raw EL27.5+/-1percentage-point window contains13/617records; joint-multitask implication and citation-order changes proposed only,not silently applied.843 protected-source hashes checked;no figure/data/model/ranking/SHAP/experiment changes. Audit:manuscript/workflow_audits/s41_final_integration_20261028/. Independent Draft PR;no existing PR merged.

- 2026-10-28: User-authorized Table4 layout changed to a normal-size single-column table[!htbp]/columnwidth in formal and PR3 Methods. Caption,label,A-D values and all scientific prose including3.4 unchanged. Table4 and3.5 first paragraph share physical page9 in formal PDF and page9 in exact-PR PDF. Builds passed:formal21pages/PR21pages; no fatal/undefined cite/ref/duplicate label/overfullhbox. Formal default PDF updated.841 protected-file hashes checked. No font reduction/global layout hack/model/data/figure/experiment change. Supersedes only the prior full-width Table4 setting. Audit: manuscript/workflow_audits/s35_table4_single_column_20261028/. PR1/PR2 remain unmerged.

- 2026-10-28: User-authorized Table4 layout changed to a normal-size single-column table[!htbp]/columnwidth in formal and PR3 Methods. Caption,label,A-D values and all scientific prose including3.4 unchanged. Table4 and3.5 first paragraph share physical page9 in formal PDF and page9 in exact-PR PDF. Builds passed:formal21pages/PR21pages; no fatal/undefined cite/ref/duplicate label/overfullhbox. Formal source compiled successfully to audit-local temporary PDF; default PDF remains reader-locked and is NOT updated. Exact-PR PDF compiled and ready to upload.841 protected-file hashes checked. No font reduction/global layout hack/model/data/figure/experiment change. Supersedes only the prior full-width Table4 setting. Audit: manuscript/workflow_audits/s35_table4_single_column_20261028/. PR1/PR2 remain unmerged.

- 2026-10-28: Repeated Section3.5 final-sync request rechecked against unchanged PR2 head1807077218d528444fb8b3de03b4804dd07a074f. No new prose edit;3.1-3.4 and841 protected-file hashes passed. Reproduced a later remembered xdvipdfmx file-open failure; rebuilt only the failure cache and regenerated the default21-page PDF. Complete build and a subsequent normal latexmk check both returned0; no fatal/undefined citations/references/duplicate labels/overfullhbox. Underfullhbox19/overfullvbox2 unchanged. No editor-configuration or scientific-data change. Exact cause/process of intermittent file opening remains unproven. Existing Draft PR3 updated; PR1/PR2 remain unmerged. Audit: manuscript/workflow_audits/s35_final_sync_20261028/REPEAT_REQUEST_RECHECK.md.

- 2026-10-28: Author-approved Section3.5 from review/s35-polish-20261028 (1807077218d528444fb8b3de03b4804dd07a074f) synchronized into the formal local Methods by subsection only;3.1-3.4 prefix preserved byte-for-byte. Kept A-D compositions,3layers,thickness>=6mm and wire-cut dogbone; automatic booktabs Table4 label tab:validation_alloy_compositions. Registered HV valid counts A20/B10;C/D remain unverified and no plotted value/count was inferred. XRD native settings and Jiangxi completed-test slots checked; source/metadata limitations retained. Default formal PDF updated and checked. Exact PR2 source build21pages, fatal/undefined citations/references/duplicate labels/overfullhbox=0. No bibliography, models, frozen scores/ranks/profiles/SHAP, images or experimental sources changed. PR1/PR2 remain unmerged. Audit:manuscript/workflow_audits/s35_final_sync_20261028/.



- 2026-10-28: Section3.4 final integration from author-approved ch03_s34_codex_handoff_20261028 completed. Read-only closure verified75884 grid+1 quaternary baseline=75885; narrower review subset30271;379425 profile records; exact T1-T5/profile/penalty/200-draw seed20260514 provenance retained. D Ni/(Al+Ti)=34/6=5.67 is explicitly outside the narrower window; new3.4 uses A-D only. Added two publisher/Crossref-verified references (10.1016/j.matdes.2022.111186;10.1063/5.0109491), with whole-active citation de-duplication. Formal21-page and original-repository20-page builds passed with no fatal/undefined cite/ref/duplicate labels; original-repository preexisting0.22649pt S3.5 placeholder warning retained. Other subsection bytes preserved independently in both baselines; original-repository differences and historical S4 seven-VC wording remain out of scope. No model/data/frozen score/ranking/profile/SHAP/figure/experimental source changed or recomputed. Audit: manuscript/workflow_audits/s34_final_integration_20261028/. Target Draft PR branch: codex/methods-s34-20261028; never auto-merged.

- 2026-10-27: P08 approved Section 3.3 integrated verbatim from PR17 using P07 07fe0142b7875b6e7b5391ab7ea515868eb4ca89 baseline. All ten equation blocks, Fig.3 and Table2 unchanged. Reviewed all20 PDF pages; adopted only Table1 [t] -> [!t], bringing it from physical p6 to p5 (first reference p4). Other scientific sections/captions/figures/BibTeX/PR14 VS Code configuration protected. Formal XeLaTeX/latexmk build passed:20 pages,0 fatal/undefined citations/undefined references/duplicate labels/overfull hbox; underfull hbox21 and overfull vbox2 unchanged. No training/recomputation/raw or frozen-data edits. Audit: `manuscript/workflow_audits/p08_section33_float_layout_20261027/`.

- 2026-10-27: P07 Section 3.2 author-approved integration and formal build QA completed from PR14 repaired baseline `bcca5c80981bd00eae98d7fd0517497cd48ec62a`, using PR15 handoff `5bbe248c87b8b6e0f6a1a0b73ca2753927e8e33e`. Exact four approved paragraphs integrated without free polishing. S3.1 and S3.3-3.5 bytes, 831 other protected paths, Fig.2 image/caption, Spearman equation, bibliography and VS Code fixes preserved. Whole-paper citations:72 retained,0 added/removed;95 bibliography entries unchanged; generated BBL/order unchanged; Alvi[22], Dunn[24], Qi[25]. Publisher Dunn relevant full-text sections and Qi abstract checked for exact adjacent claims. After owner released PDF reader lock, serial BibTeX/XeLaTeX/latexmk build passed:20 pages;0 fatal/undefined/duplicate/overfull-hbox/missing glyphs;21 underfull hbox and2 overfull vbox unchanged. S3.2 pages4-5, Fig.2 and S3.3 start page6 after existing float; Eq.(1) fits. Four active/two inactive unresolved reference identities and broader metadata-only evidence gaps remain open; credential revocation not confirmed. No scientific data/model/score/rank/VC/figure changes, snapshot rewrite, parent research commit or automatic PR merge. Independent P07 Draft implementation follows source-first sync. Audit: `manuscript/workflow_audits/p07_section32_integration_20261027/`.

- 2026-10-27: P07 Section 3.2 author-approved text integrated into the formal local Methods source from handoff PR15 `5bbe248c87b8b6e0f6a1a0b73ca2753927e8e33e`, preserving PR14 baseline `bcca5c80981bd00eae98d7fd0517497cd48ec62a`. S3.1 prefix and S3.3-3.5 suffix verified byte-identical; 831 other protected paths unchanged. Fig.2 images/caption/input and Spearman equation preserved; 72 active citation keys /95 bibliography entries unchanged. Dunn publisher text and Qi publisher abstract checked for the approved adjacent claims. Four active unresolved reference identities remain inherited, not closed. BUILD/PUBLICATION PENDING: formal `main_elsevier.pdf` is reader-locked; exclusive-write check failed after waiting for compilers. Owner asked to close the formal PDF. No parallel terminal compiler, alternate final PDF, source-data/model/score/rank/VC change, parent research commit or P07 implementation PR yet. Resume with serialized build, PDF QA, source-first sync and Draft PR after lock release. Audit: `manuscript/workflow_audits/p07_section32_integration_20261027/`.

- 2026-10-27: Reference identity/BibTeX and actual VS Code build triage completed as a bounded source-first repair, with unresolved scientific gates retained. Audited baseline 99 library entries / 75 active keys / 24 inactive entries; corrected verified metadata in 65 retained entries, reconciled three exact-identity active aliases and one inactive alias (final 95 library / 72 active). Four active identities and two inactive identities still require author decisions; metadata-only claim rows are not declared scientifically verified. Workspace magic-comment override disabled so Build uses latexmk/XeLaTeX; actual extension success recorded after formal-PDF lock release. Final serial CLI force+normal builds passed: 20 pages, 0 fatal/undefined/duplicate labels/overfull hbox; underfull hbox 21 versus baseline 28; overfull vbox 2 unchanged. Alvi reused as [22]. All 20 pages rendered and inspected. Scientific prose, experimental/model/score/rank/VC artifacts and figure images unchanged; only three exact-equivalent S4 citation keys changed. Credential rotation remains unconfirmed and SI Spearman input missing; both separately recorded. Audit: `manuscript/workflow_audits/bibliography_vscode_triage_20261027/`. Draft implementation PR only; no automatic merge.

- 2026-10-27: P06 author-approved S3.1 three-paragraph text integrated verbatim from PR #10 handoff 9e49f76fffe1256fe682ad1cee7f26eb05935d26 into the formal local Methods source, based on P05 8210a97aa574cfb1fcd3ac6dd27ecb205bfad40f. Full Table 1 five-column source, caption, labels, six sample sizes and thresholds unchanged. S3.2-3.5 suffix byte-identical; 831 protected paths retain hashes. All 75 active main/SI citation keys retained; bibliography byte-identical, no entries added/deleted/corrected. Eight inherited DOI/title conflicts and nine registry-unresolved records remain for independent scientific review. Final XeLaTeX/latexmk -g exit 0 after PDF reader lock released; 20 pages; zero fatal/undefined/duplicate label/overfull hbox/missing character; 28 underfull hbox and 2 overfull vbox, unchanged from P05. S3.1 and S3.2 transition on physical page 4/right column; full Table 1 on physical page 6/top. Independent P06 Draft PR against P05, no merge or protected scientific changes. Future S3.2/later edits should consult the archived 02_STYLE_QUANTIFIED.md as qualitative guidance, never fixed sentence-length/paragraph quotas. Authentication-scope incident in initial Crossref request disclosed, helper corrected; GitHub credential rotation recommended, not claimed done. Audit: workflow_audits/p06_section31_integration_20261027/.

- 2026-10-27: P05 author-approved four-paragraph Section 2 integrated verbatim into formal local source; restored its missing active Fig.1 wrapper using approved caption and referenced current author-designated A-D PNG without changing image bytes (10654 x 5566; SHA256 1029c999852da57b3d1dddbbb5dba119e660fb28169f51a92f757bdae390cb99). Full active main/SI citation alignment retained all 75 keys, no additions/deletions; corrected/completed Wen 2019, Alvi 2025 and exact-title He 2016 metadata from publisher/Crossref evidence. Eight preexisting DOI/title conflicts and nine unresolved registry records remain scientific-review blockers, not silently replaced; preexisting SI missing input separately recorded. Formal XeLaTeX/latexmk exit 0, 20-page PDF, zero fatal/undefined/duplicate labels/overfull hbox; 28 underfull hbox and 2 overfull vbox, existing page-anchor/CJK warnings disclosed. Introduction, Sections 3-5, frozen data/models/scores/ranks/VCs and all existing image bytes protected. Independent P05 implementation branch/Draft PR against P04; no automatic merge or historical snapshot update. Future integrations must follow review_handoffs/WORKFLOW_FOR_FUTURE_MANUSCRIPT_EDITS.md (source-first plus full citation alignment). Audit: workflow_audits/p05_section2_integration_20261027/.

- 2026-10-26: P04 author-approved six-paragraph Introduction integrated verbatim into the formal local source (newline-normalized exact match), preserving Introduction title, label, citations and A--D naming. Added four DOI-verified references, corrected Gong/Liu metadata in place, deleted unreferenced Liang 2018, and retained Yang 2021 / Xu 2022 where other sections still cite them. Existing Xu 2022 DOI/title conflict, missing SI input, DOI alias and broader scientific-text issues are registered without changing Sections 2--5. Formal XeLaTeX build succeeded: 21 pages; zero fatal/undefined citation/undefined reference/duplicate label/missing character/overfull hbox; 28 underfull hbox and 2 existing overfull vbox. PDF SHA256 `7018ea2d56f2033f56fda89cd552ecaf9c1953c16a0903444314547e2c525743`. 824 protected paths unchanged; no model, data, score, rank, VC, figure, experiment or Results modification. Scope-isolated source-first synchronization uses independent `codex/p04-approved-introduction-bibtex`, Draft PR against P03, no merge or force. Audit: `workflow_audits/p04_approved_introduction_20261026/`.

- 2026-10-26: Read-only GitHub PDF currency check confirmed that P03 branch `codex/p03-source-manuscript-sync` at `b0f13026874a94fc35680f6ac0aa3ef0eb701837` already contains the current formal local PDF under `manuscript/latex/main_elsevier.pdf`: SHA256 `6c5a4a46f3c1f9653f542366980c4fa4dad3c6e6d349b54d54fb22c352c5d47b`, 77,314,626 bytes. No redundant upload or compilation required for this existing PDF. PR #5 remains Draft/unmerged; `main` and historical `snapshot/` must not be confused with the active P03 manuscript path. No scientific/protected file modified; only local audit and this log updated, not uploaded. Audit: `workflow_audits/github_pdf_currency_check_20261026/`.

- 2026-10-23: Current formal-source PDF and complete included manuscript directory published to the private review repository on `codex/p03-source-manuscript-sync`, Draft PR #5 (unmerged): https://github.com/chenyifan030206-png/hea-v7-research-review/pull/5. Published source commit `05d77089d4a07357111b5e9a4c7d5d70967ba5b1` passed fresh GitHub CI and exact remote tree/blob/LFS-pointer verification for 2,737 files, with zero hash failures. Remote LFS bytes were independently hydrated and SHA256-checked by CI. Final metadata follow-up records this verification; default branch, parent research Git repository, scientific source data, frozen results, and rankings remain unchanged. Audit: `workflow_audits/p03_source_sync_issue4_20261023/GITHUB_PUBLICATION.md`.

- 2026-10-23: At the user's subsequent compile/upload request, rebuilt the current formal manuscript after the user's own Section 3.5 body edits and restoration of the English subsection title. Formal PDF: 20 pages, SHA256 `6c5a4a46f3c1f9653f542366980c4fa4dad3c6e6d349b54d54fb22c352c5d47b`; zero fatal, undefined citation/reference, duplicate label, and overfull hbox. No further body rewriting. Upload uses the authorized P03 source-first stage branch and `manuscript/` path; no force push or merge. Current provenance: `workflow_audits/p03_source_sync_issue4_20261023/LATEST_UPLOAD_20261023.md`.

- 2026-10-23: Restored only the Section 3.5 heading to `Laser-cladding validation and characterization` at the user's request. Retained the label and all user-edited body text. XeLaTeX layout succeeded, but formal PDF writing was blocked by a reader lock; no PDF update is claimed. Other tasks, synchronization, and PR operations remain paused. Audit: `workflow_audits/p03_source_sync_issue4_20261023/TITLE_RESTORE_20261023.md`.

- 2026-10-23: P03 / Issue #4 formal-source repair executed under `C:/Users/user/Desktop/科研小论文/hea_v7/manuscript`. Backed up the original active Methods file with SHA256 in an ignored audit backup directory; backfilled approved P02 Section 3.5 from `f75f209bfae71c4f8743a03c6949786744866b11`. The user's additional table-format instruction changes only the A--D table to a full-column-width single-column booktabs table at normal body size. Local Sections 3.1--3.4 remain byte-identical (SHA256 `e7958fc4b07f82c055e923b272489765aca9f81419de56c5491ae167da486265`); known candidate-window and other P01/P02 text conflicts are registered, not overwritten. The formal local `latex/main_elsevier.pdf` was rebuilt successfully (20 pages; zero fatal, undefined citation/reference, duplicate label, and overfull hbox; 29 underfull hbox and 2 existing overfull vbox). Source-first full-directory manifests and synchronization scripts are registered in `workflow_audits/p03_source_sync_issue4_20261023/`; private GitHub `manuscript/` is the one-to-one version copy, while prior `snapshot/` is historical. Raw experiments, frozen models/results, candidate scores, Pareto/profile/VC/SHAP artifacts, formal images, and Results text are unchanged. Parent Git origin and prior dirty work are preserved; no nested repository, force push, or automatic merge.

- 2026-09-26: Jiangxi tensile A-D processing and A/B cross-test validation completed. Identified A/VC-4, B/VC-1, C/VC-5, and D/VC-6 instrument reports and exported curves; generated display-smoothed engineering stress-strain figures and a four-anchor ML-role closure plot under `manuscript/figures_demo/tensile_jiangxi_abcd/20260926/`. The Jiangxi results are the primary tensile dataset: UTS/fracture strain are A 1040.35 MPa/26.61%, B 740.93 MPa/0.60%, C 896.69 MPa/8.69%, and D 717.86 MPa/42.83%. Previous and Jiangxi tests agree that A has higher UTS than B and that B fractures at very low strain. The measured fracture-strain order D > A > C > B exactly matches frozen T3 role order; this is role-level directional validation, not statistical reproducibility because n=1 per composition. Reported C/D automatic modulus values were rejected for mechanism use as nonphysical. No raw experiment, frozen model, candidate prediction, T1-T5 score, Pareto rank, reference profile, validation composition, formal figure, LaTeX prose, or bibliography entry modified; AL-CAL1 remains blocked pending complete four-anchor candidate-level experimental records. Audit: `manuscript/workflow_audits/tensile_jiangxi_ab_validation_20260926/`.

- 2026-09-18: Main PDF citation and cross-reference resolution repaired. Diagnosed the all-question-mark PDF as an incomplete single-pass LaTeX build: the current PDF/aux/log had been regenerated while the bibliography cycle and subsequent XeLaTeX passes had not completed. Rebuilt `main_elsevier.pdf` with `latexmk -xelatex`; final 20-page build has 0 fatal errors, 0 undefined citations, 0 undefined references, and 0 duplicate labels. Replaced the VS Code recipe set with a single default `latexmk + XeLaTeX` route and fixed root-file search to `manuscript/latex/main_elsevier.tex`. No manuscript prose, citation keys, BibTeX entries, figures, datasets, models, candidate artifacts, rankings, SHAP artifacts, validation compositions, or experimental sources modified. Audit: `manuscript/workflow_audits/mainpdf_reference_resolution_repair_20260918/`.

- 2026-09-17: Fig.7 six-task SHAP panels redrawn as non-destructive descending-order variants. Generated HV regression, HV-high, YS-high, UTS-high, EL-good, and phase-risk PDF/SVG/PNG panels under `manuscript/latex/figures/fig7/shap_descending_order_v1/`, preserving the established templates while changing only the left-panel reading order to highest-to-lowest mean absolute SHAP from top to bottom. The active `fig7.tex`, composite `fig7.png`, and all existing panel files remain unchanged; 20/20 original Fig.7 hashes matched, and 60/60 locked top-10 plus 24/24 dependence-feature audit rows showed zero numerical differences. No model retraining, source SHAP modification, candidate/ranking change, manuscript edit, or experimental-data edit performed. Audit: `manuscript/workflow_audits/fig7_shap_descending_order_redraw_20260917/`.

- 2026-09-14: GitHub repository synchronization completed for the current workspace snapshot. The detached worktree was secured on `sync/current-workspace-20260914`; repository policy was normalized to exclude local environments, root-level bulk data/generated outputs, model binaries, PSD working files, LaTeX intermediates, build copies, and external-skill staging material. `manuscript/latex/main_elsevier.pdf` was published through Git LFS. Remote `master` was advanced without force-push, and `backup-remote-before-sync-20260914` preserves the preceding remote state. Scientific source files and current user edits were preserved; no datasets, models, candidate artifacts, rankings, SHAP artifacts, figure content, experimental source files, or manuscript claims were modified. Audit: `manuscript/workflow_audits/_github_repository_sync_20260914/`.

### Unique mainline governance update (2026-09-07)

- Replaced the previous manuscript-facing endpoint with the user-authorized closed-loop route: frozen multi-objective screening and role-defined VC provenance -> four prior experimental anchors (A/VC-4, B/VC-1, C/VC-5, D/VC-6) on 316L -> candidate-level experimental feedback -> task-wise transfer calibration -> AL-CAL1 information-acquisition experiment -> five-point update -> AL-OPT1 final optimized composition -> final laser-cladding validation and evidence-bounded composition--phase--microstructure--property interpretation.
- Registered 316L as the only active validation substrate and excluded coherent-nanoprecipitate contribution from the active mechanism narrative.
- Preserved the seven VC compositions as upstream screening/provenance outputs, not a competing experimental route. Preserved all frozen models, source responses, T1--T5 evidence, Pareto ranks, reference profiles, candidate artifacts, experimental files, and historical audit records.
- Recorded the current execution boundary: V3.1 synthetic selections are software checks only; no real AL-CAL1 or final optimized composition is claimed until the real four-anchor records, AL-CAL1 measurement, and five-point update are complete.
- Updated `manuscript/REPOSITORY_MANAGEMENT.md` with the authoritative mainline locations, cross-worktree provenance, precedence rule, and current material-pool pointer. Audit: `manuscript/workflow_audits/mainline_governance_update_20260907/`.

The entries below are retained as historical audit records. If their route, substrate, mechanism endpoint, experiment status, or next gate conflicts with Sections 1A and 1E above, Sections 1A and 1E are authoritative.

### A/VC-4 and B/VC-1 raw-data mechanism analysis without L1_2 (2026-07-29)

- Completed a protected read-only inventory and integrated analysis of the user-mapped experimental package under `manuscript/latex/exp/raw data/` (A = VC-4; B = VC-1). Verified the frozen ML roles and scores directly from source candidate tables; parsed the tensile report/acquisition, SEM and EDS records; reused the byte-identical protected XRD audit; and generated four PDF/PNG/SVG demo figures under `manuscript/figures_demo/raw_data_vc4_vc1_mechanism/20260729/`. Prepared a Chinese evidence-gated mechanism report and a 30-paper DOI-verified literature matrix focused on FCC solid-solution/deformation, rapid-solidification hierarchy, composition transfer, local segregation, defect-controlled premature failure, and XRD line-broadening limits, explicitly excluding L1_2 from the analysis. The report separates measured facts from hypotheses and does not assign B's dark intercellular network to a crack or specific phase. No raw experimental files, datasets, models, frozen candidate predictions, T1--T5 scores, Pareto ranks, profiles, VC compositions/roles, SHAP artifacts, bibliography entries, active LaTeX prose, or formal figures were modified; all 24 raw-file SHA-256 hashes matched before/after. Audit: `manuscript/workflow_audits/raw_data_vc4_vc1_mechanism_analysis_20260729/`.

### VC-4 / VC-1 XRD processing and ML comparison (2026-07-23)

- Processed the user-mapped XRD sources A = VC-4 and B = VC-1 under `manuscript/latex/exp/XRD(1)/XRD/` without modifying raw files. Both patterns show an FCC-compatible (111)/(200)/(220) triplet and no resolved high-intensity BCC/B2, Laves or sigma peak set. The result is qualitatively consistent with high frozen T4 phase-safety evidence and FCC probabilities, but it does not validate model probabilities as phase fractions. VC-4's high L12 screening probability remains unconfirmed and not excluded because FCC/L12 fundamentals overlap; TEM/SAED/HRTEM/STEM-EDS remains required. VC-1 exhibits broader FCC peaks than VC-4, but no crystallite-size, residual-stress or mechanism claim was made. Generated processed CSVs and a demo XRD figure only; no LaTeX, bibliography, formal figure, model, frozen candidate response, T1--T5, Pareto/profile, VC composition/role or experimental raw data was modified. Audit: `manuscript/workflow_audits/xrd_vc4_vc1_analysis_20260723/`.

### Candidate-space constraint provenance resolution (2026-07-20)

- Resolved the conflict between the 75,885-row frozen candidate space and the 29,111-row narrow-window sensitivity subset as **B. manuscript-method wording defect**. The broad generator (`scripts/23_generate_candidates.py`, `src/hea_v7/candidate_space.py`, and `configs/candidate_space.yaml`) agrees one-to-one with the frozen nominal v2 score table and REP ranking. The 29,111 rows are a retrospective intersection with the narrower active-S3.4 envelope; the separate virtual-alloy Pool A/B/C artifact contains 14,726 rows and is not the source of the 75,885 count. All seven VCs remain members of the frozen space; VC-1, VC-5, and VC-6 fall outside the diagnostic 29,111 subset. No experimental eligibility mask was created because no approved eligibility policy defines that subset. VC-5/VC-6 may continue as fixed anchors; AL-CAL1 remains blocked. No LaTeX, frozen candidates, predictions, T1--T5 scores, Pareto ranks, profiles, VC compositions/roles, models, figures, or experimental artifacts were modified. Audit: `manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/constraint_provenance_resolution_20260720/`.

### Experimental-feedback candidate route v1 (2026-07-20)

- Purpose: registered user-provided VC-1 and VC-4 HV0.2 measurements, established a powder-constrained feedback queue, and prepared AL-CAL1/AL-OPT1 readiness gates as an independent route that does not replace the original seven-VC manuscript mainline.
- Frozen-base rule: no model fitting/retraining, feature-selection change, candidate prediction change, T1--T5 change, Pareto/profile update, or seven-VC composition/role change was performed.
- Fixed queue: VC-1 and VC-4 fabricated with HV0.2 data registered; VC-5 and VC-6 locked as the next provisional 100 g batches; AL-CAL1 remains a dry-run pending scenario/user review; AL-OPT1 remains withheld and blocked until five complete candidate-level records exist.
- Powder status: no pre-alloy COA was found. Recipes are `PROVISIONAL_EQUIATOMIC_PREALLOY`; the supplied VC-5/VC-6 recipes were reproduced and the post-four-batch inventory was verified within 0.02 g per powder after rounding.
- Experimental data available: VC-1 HV0.2 n=10 and VC-4 HV0.2 n=20 candidate-level repeat summaries; five edge-affected VC-1 values retained separately. Pending: original model HV load metadata, COA, EDS/actual composition, XRD, TEM, tensile YS/UTS/EL, process metadata, VC-5/VC-6/AL-CAL1 measurements.
- Candidate-source gate: the 75,885-row frozen source was located, but its configured broad composition constraints conflict with the narrower active manuscript description (29,111 rows pass the latter). Dry-run full-pool and documented-window sensitivity results are both retained; no AL-CAL1 candidate is locked.
- Audit: `manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/`. Material-pool current snapshot: `manuscript/material_pool_repository/snapshot_20260720/`.
- Protected artifacts confirmed unchanged: six frozen models, feature selections, original candidate predictions, T1--T5 scores, Pareto ranks, reference profiles, original seven VC compositions/roles, formal figures, and existing experimental images.

- 2026-07-14: Added a persistent Mihomo Party local YAML override for `PROCESS-NAME,Photoshop.exe,REJECT` and attached it to the active subscription. Mihomo Party was restarted with administrator approval; the generated runtime configuration contains exactly one matching rule as the first rule, and the Mihomo configuration test passed. Audit: `manuscript/workflow_audits/_mihomo_photoshop_process_rule_20260714/`. This was an environment-configuration task only: no manuscript prose, datasets, models, candidate/ranking artifacts, SHAP artifacts, figures, experimental files, frozen artifacts, or previous screening outputs were modified.

- 2026-06-16: Minor S3.3/S4.3 text repair and phase-risk label-wise SHAP supporting-figure title update completed. Updated the Table 2 lead-in sentence so Table 2 is described as a selected-surrogate-model summary, with full comparator sets shown in Fig.3. Replaced the remaining defensive T2 SHAP sentence with a positive definition of context-conditioned strength-threshold response. Regenerated the demo/supporting phase-risk label-wise SHAP top-10 figure from the existing source CSV only to display `unknown_phase` as `Unknown phase`; no SHAP recomputation, model loading, model retraining, candidate scoring, T1--T5 update, Pareto/profile/VC modification, bibliography change, or formal Fig.7/Fig.8/Fig.9 modification performed. Audit: `manuscript/workflow_audits/s4_3_minor_text_and_labelwise_shap_title_fix_20260616/`.

- 2026-06-16: S4.3/S4.4 text, Fig.8, and phase-risk label-wise SHAP supporting-figure update completed. Replaced active Fig.8 with the user-confirmed panel order: (a) \(S_{1-4}\) response landscape, (b) Pareto rank overlay, and (c) \(T_5\) applicability-boundary support. Updated S4.3 YS-high/UTS-high SHAP interpretation to frame strength-threshold responses as context-conditioned while preserving descriptor-level mechanism discussion. Kept phase-risk label-wise SHAP wording. Updated S4.4 Fig.8 panel references and clarified that applicability-domain counts are reported from candidate registry/Table 3 rather than inferred from the map alone. Generated a demo/supporting phase-risk label-wise SHAP top-10 figure from existing source CSV without SHAP recomputation. No frozen models, SHAP source files, candidate predictions, T1--T5 scores, Pareto ranks, reference profiles, validation compositions, bibliography entries, or experimental data modified. Audit: `manuscript/workflow_audits/s4_3_s4_4_fig8_labelwise_shap_update_20260616/`.

- 2026-06-15: Targeted manuscript repair completed after S3 Methods backfill. Removed unresolved Git conflict markers from `manuscript/latex/sections/01_introduction.tex`; repaired S3.3 phase-risk micro-PR-AUC equation layout and separated micro precision/recall equation numbering in `manuscript/latex/sections/03_materials_methods.tex`; changed Table 2 into a selected-surrogate-model summary rather than a full model-space table; cleaned Fig.3 caption to remove internal audit terminology without regenerating figure files. Build checked with XeLaTeX; final `main_elsevier.pdf` updated. No datasets, frozen model pipelines, feature-selection outputs, candidate predictions, T1--T5 scores, Pareto ranks, reference profiles, validation compositions, SHAP artifacts, bibliography entries, or experimental raw data modified. Audit: `manuscript/workflow_audits/s3_intro_formula_caption_repair_20260615/`.

- 2026-06-15: S3 Methods 3.1--3.5 backfill completed. Backfilled user-approved sealed Chinese Methods text into `manuscript/latex/sections/03_materials_methods.tex`; preserved active section label `sec:materials-methods`. Sections 3.1--3.4 were replaced with sealed text covering data curation/task definition, descriptor/feature optimization, surrogate-model evaluation with phase-risk micro-averaged PR-AUC, and candidate prioritization/validation-composition selection. Section 3.5 was kept as placeholder because laser-cladding process details, characterization conditions, and measured experimental data are not yet available. Fig.3 was not regenerated in this task. Build checked with `latexmk -xelatex`: final `main_elsevier.pdf` is 20 pages, with 0 fatal errors, 0 undefined citations/references, 0 duplicate labels, 1 minor overfull hbox warning, 29 underfull hbox warnings, and 2 existing float-page overfull vbox warnings. No datasets, frozen model pipelines, feature-selection outputs, candidate predictions, T1--T5 scores, Pareto ranks, reference profiles, validation compositions, SHAP artifacts, bibliography entries, figures, or experimental raw data modified. Audit: `manuscript/workflow_audits/s3_methods_backfill_20260615/`.

- 2026-06-15: S3.3 phase-risk primary metric updated from macro PR-AUC to micro-averaged PR-AUC and Fig.3 phase-risk panel updated accordingly. Complete six-model phase-risk micro-PR-AUC values were not available as a ready-made source table, so audit-only cross-validated micro-PR-AUC values were computed for the previous six phase-risk comparators without saving fitted models or modifying frozen pipelines. Build checked via XeLaTeX temporary jobname because the workspace had a locked/corrupted main aux state: final `main_elsevier.pdf` is 20 pages, with 0 fatal errors, 0 undefined citations/references, 0 duplicate labels, 0 overfull hbox warnings, 27 underfull hbox warnings, and 2 existing float-page overfull vbox warnings. No datasets, frozen model pipelines, candidate predictions, T1--T5 scores, Pareto ranks, reference profiles, validation compositions, or experimental artifacts modified. Audit: `manuscript/workflow_audits/s3_3_phase_micro_prauc_fig3_update_20260615/`.

- 2026-06-15: Section 2 framework text backfilled from user-approved sealed LaTeX into `manuscript/latex/sections/02_collaborative_screening_framework.tex`. Build checked after generated-aux cleanup: 20 pages, 0 fatal errors, 0 undefined citations/references, 0 duplicate labels, 0 overfull hbox warnings, 27 underfull hbox warnings, and 2 overfull vbox warnings on a pre-existing float-only page. Fig.1 placement and Section 2 pagination QA completed: Section 2 starts at the top of the next page after Introduction, Section 3 begins later on the same page in the right column, and Fig.1 appears on the following page before Section 3 continues; natural two-column/float pagination, no layout hack applied. No datasets, models, frozen artifacts, candidate predictions, T1--T5 scores, Pareto ranks, validation compositions, figures, bibliography entries, or experimental artifacts modified. Audit: `manuscript/workflow_audits/s2_framework_polish_20260615/`.

- 2026-06-12: Introduction-to-Section-2 pagination diagnosis completed. Confirmed Section 2 next-page start is natural pagination, not explicit page-break/float behavior: no `\clearpage`, `\newpage`, `\pagebreak`, `\FloatBarrier`, `\afterpage`, or `\needspace` commands were found in active main/sections/styles, and PDF page 3 is filled by front matter plus Introduction while page 4 begins immediately with Section 2. No manuscript prose, figures, models, candidate artifacts, bibliography entries, or protected artifacts modified. Lesson recorded for future Codex PDF QA: report exact section transition behavior and do not use layout hacks. Audit: `manuscript/workflow_audits/intro_section2_pagination_check_20260612/`.

- 2026-06-12: Introduction top-journal-style polished text backfilled from user-approved sealed LaTeX into `manuscript/latex/sections/01_introduction.tex`. Applied only a compile-required inline-math fix for `\gamma^\prime`; no free polishing, citation-key changes, or bibliography-entry edits. Build checked: 20 pages, 0 fatal errors, 0 undefined citations/references, 0 duplicate labels, 0 overfull hbox warnings, 27 underfull hbox warnings, and 2 overfull vbox warnings on a pre-existing float-only page. PDF QA confirmed Introduction rendering, citation display, symbol rendering, Section 2 transition, and Fig.1 placement. No datasets, models, frozen artifacts, candidate predictions, T1--T5 scores, Pareto ranks, validation compositions, figures, bibliography entries, or experimental artifacts modified. Audit: `manuscript/workflow_audits/introduction_top_journal_polish_20260612/`.

- 2026-06-12: S4.4 Table 3 full-width context repair completed. Converted Table 3 into a full-width two-column summary table consolidating validation-composition rows, T1--T5 evidence scores, Pareto-front counts, applicability-domain counts, and profile-pool sizes. Verified values against latest S4.4 source/audit files and the raw candidate-ranking source. Build: 20 pages, 0 fatal errors, 0 undefined citations/references, 0 duplicate labels, 0 overfull hbox warnings, 26 underfull hbox warnings, and 2 overfull vbox warnings on a pre-existing float-only page. No datasets, models, frozen artifacts, candidate predictions, T1--T5 scores, Pareto ranks, validation compositions, figures, or experimental artifacts modified. Audit: `manuscript/workflow_audits/s4_4_table3_fullwidth_context_20260612/`.

- 2026-06-11: Codex takeover audit completed. Read project handoff, repository management record, material pool snapshot, registry/ledger files, workflow audits, manuscript LaTeX sources, active figure/table wrappers, local skills/governance documents, and historical ChatGPT JSON records for execution-style context. Confirmed Codex replaces CC as execution agent. No datasets, models, frozen artifacts, candidate predictions, T1--T5 scores, Pareto ranks, validation compositions, figures, experimental artifacts, manuscript sections, bibliography, or PDF outputs modified. Build recipe confirmed as `cd manuscript/latex` then `xelatex main_elsevier.tex`, `bibtex main_elsevier`, `xelatex main_elsevier.tex`, `xelatex main_elsevier.tex` (or `latexmk -xelatex -interaction=nonstopmode -halt-on-error main_elsevier.tex` when using latexmk); no build was run in this takeover. Current next gates: resolve S4.2 phase-risk macro/micro Fig.5 conflict; reconcile active S4.4 TeX/Fig.8/Fig.9/Table with 2026-06-10 S4.4 lineage sources; keep S3.5 and S4.5--S4.7 blocked until true experimental data exist; verify T1--T5 normalization bounds and candidate-space constraint implementation before claim expansion. Audit: `manuscript/workflow_audits/codex_takeover_20260611/`.

- 2026-06-10: S4.4 validation-composition version-lineage audit completed. Confirmed USE_7_VC_MAINLINE: 7 VC (VC-1..VC-S1) are the manuscript mainline defined in Methods 3.4 and framework planning document. 10 REP (REP_01..REP_10) are a derived representative set from the T5 audit — they include all 7 VC plus 3 reserve candidates. No evidence of 10 REP replacing 7 VC in any manuscript section. All 7 VC fully traced: compositions confirmed, candidate IDs mapped, T1-T5 scores extracted read-only from 11_REP_CAND_FULL_RANKING.csv (VC-1: T1=0.844 T2=0.945 T3=0.349 T4=0.979 T5=0.75 near_domain; VC-2: T1=1.000 T2=0.999 T3=0.215 T4=0.223 T5=0.35 out_of_domain). 10 source files generated. Registry updated (P007 resolved). No models, candidates, T1-T5, Pareto, profiles, or VC modified. Audit: `manuscript/workflow_audits/s4_4_validation_composition_lineage_audit_20260610/`.

- 2026-06-10: S4.3 T5 applicability-domain evidence source package completed. OOD domain summary (75,885 candidates: 17.0% near_domain, 66.4% out_of_domain, 16.6% extreme_ood; Pareto-0: only 12.7% near_domain). Calibration: HV-high Brier=0.058 (best), EL-good Brier=0.146 (poorest). Track A/B convergence: drops range from 0.110 (YS-high, moderate) to 0.226 (HV regression, severe). VC domain table: 5/10 VCs near_domain, 5/10 out_of_domain. Nine source files generated (OOD summary, VC domain, calibration, Track A/B convergence, numeric summary, claim boundary, figure/table proposal, build/readiness, README). Registry updated (+8 rows). S4.3 promoted from SHAP_READY/AD_PARTIAL to WRITING-READY. Main-text compact table recommended over Fig.8. No models, features, candidates, T1-T5, Pareto, profiles, or VC modified. Audit: `manuscript/workflow_audits/s4_3_t5_applicability_domain_completion_20260610/`.

- 2026-06-10: S4.3 Fig.7 SHAP source package and registry/audit completed. All 6 task-wise SHAP panels verified (HV regression, HV-high, YS-high, UTS-high, EL-good, phase-risk). Source tables generated: S4_3_FIG7_SHAP_TOP_FEATURES.csv (6 tasks × top-10), S4_3_FIG7_DEPENDENCE_SOURCE.csv (24 dependence features), S4_3_PHASE_RISK_LABELWISE_SHAP_TOP10.csv (9 labels × top-10). Method report confirms SHAP is read-only model attribution not causal proof. Applicability evidence (OOD/calibration/Track B) exists but not in Fig.7 — S4.3 classified SHAP_READY/AD_PARTIAL. Fig.7 wrapper created at `figures/fig7/fig7.tex` (label: `fig:shap_descriptor_attribution`). Material pool registry (7 new/updated rows), completeness ledger, missing data log, pending ledger, and readiness matrix all updated. Build: PASS (15 pages, 0 errors, 0 undefined). No frozen models, feature selections, candidate predictions, T1-T5 scores, Pareto ranks, reference profiles, VC compositions, or experimental artifacts modified. Audit: `manuscript/workflow_audits/s4_3_fig7_source_package_20260610/`.

- 2026-06-10: S4.2 text replaced, Fig.5/Fig.6 wrappers created, 9 new references added. New S4.2 subsection "Feature-optimized surrogate performance and final out-of-fold diagnostics" (7 paragraphs) replaces old "Task-wise surrogate performance and screening readiness." Fig.5 wrapper (`figures/fig5/fig5.tex`, single-column `[!t]`, label `fig:feature_optimization_gain`) and Fig.6 wrapper (`figures/fig6/fig6.tex`, page-wide `figure*[p]`, label `fig:surrogate_oof_diagnostics`) created. Fig.6 height adjusted 0.92→0.91\textheight to fix "Float too large" warning. 9 new BibTeX entries added (MatFold2025 through Wu2025GANPhasePrediction). S4.2 citations [48]-[55] all resolve. Build: PASS (alternate jobname), 0 undefined, 0 errors. Phase-risk micro PR-AUC=0.932 locked as sole endpoint. All metric values sourced from locked plotting layer. No frozen models, datasets, feature selections, candidate predictions, T1-T5 scores, Pareto ranks, profiles, or VC modified. Audit: `manuscript/workflow_audits/s4_2_text_fig5_fig6_reference_patch_20260610/`.

- 2026-06-09: Fig.5a redrawn using final-performance-aligned OOF plotting layer. Gain-panel optimized endpoints now match final OOF panel values: HV reg R2=0.811, HV-high PR-AUC=0.943, YS-high PR-AUC=0.866, UTS-high PR-AUC=0.860, EL-good PR-AUC=0.852, phase-risk micro PR-AUC=0.932. Phase-risk uses micro PR-AUC in aligned plotting layer (FS0=0.924 from same-protocol rerun, optimized=0.932 from final OOF). QA: all 6 optimized endpoints match final panel; 0 sealed metrics used; 0 manual raw-metric modification. Old Fig.5a archived. No frozen models, datasets, feature selections, candidate predictions, T1-T5 scores, Pareto ranks, profiles, validation compositions, or experimental artifacts modified. Audit: `manuscript/workflow_audits/s4_2_fig5_plotting_layer_alignment_20260609/`.

- 2026-06-09: Phase-risk same-protocol feature-optimization rerun completed as derived audit. Same-protocol OOF predictions regenerated for FS0 (179 features) and optimized (148 features) using original benchmark CV protocol (KFold 3-split, seeds 20260509/20260510, ovr-RF n=100 balanced). Reproducibility gate: PASS_WITH_FLOAT_TOLERANCE (macro PR-AUC differences 0.0003–0.0007, within 0.002 tolerance). Same-protocol micro PR-AUC recovered: FS0=0.9240, optimized=0.9248, delta=+0.0009. Candidate figure with phase-risk micro PR-AUC generated. Official Fig.5a remains macro PR-AUC unless user approves micro variant. All outputs written to audit directory only. No frozen models, datasets, feature selections, candidate predictions, T1-T5 scores, Pareto ranks, profiles, validation compositions, or experimental artifacts modified. Audit: `manuscript/workflow_audits/s4_2_phase_risk_same_protocol_rerun_20260609/`.

- 2026-06-09: S4.2 metric consistency lock and phase-risk macro/micro audit completed. All feature-optimization, tuning-sensitivity, and OOF-diagnostic metric values verified against source CSV files. Phase-risk same-source micro PR-AUC: NOT computable for FS0→optimized (per-sample predictions for FS0 not saved); final OOF micro PR-AUC=0.9316 confirmed from per-sample predictions. Fig.5a gain bar regenerated using metric-consistent primary metrics (macro PR-AUC for phase-risk). Sealed macro PR-AUC=0.8585 marked DO_NOT_USE. Old Fig.5a archived. No models, datasets, feature selection, candidate predictions, T1-T5, Pareto, profiles, VC, or experimental artifacts modified. Audit: `manuscript/workflow_audits/s4_2_metric_lock_phase_micro_20260609/`.

- 2026-06-09: Repository management record established. Full manuscript/ scan (2070 items): 202 legacy demo paths found inside `manuscript/latex/figures/`, 1119 workflow audit items, 29 material pool items. REPOSITORY_MANAGEMENT.md created with folder roles, figure-output policy (demo→figures_demo/, final→latex/figures/), promotion rules, and CC coordination rules. Handoff updated with Section 13A (repository and material-pool control). No files moved or deleted. No models or data modified. Audit at `manuscript/workflow_audits/repository_management_20260609/`.

- 2026-06-09: Fig.6 final SHAP v1 generated. 6 panels (HV-reg, HV-high, UTS-high, YS-high, EL-good, phase-risk) with new muted journal palette — all 6 bar colors distinct, 0 green leakage. Dependence features selected from priority lists with QC (n≥80, unique_x≥20, dominant≤0.30). 24/24 features pass QC. HV-reg added (regression SHAP, previously excluded). Combined 2×3 figure + LaTeX wrapper at `figures/fig6_shap_final_v1/`. Style audit PASS, label audit PASS. SHAP computed read-only from frozen pipelines. No models, features, candidates, T1-T5, Pareto, profiles, or VC modified. Audit at `manuscript/workflow_audits/fig6_shap_final_v1_20260609/`.

- 2026-06-08: Material pool repository established and registered. Snapshot at `manuscript/material_pool_repository/snapshot_20260608/` with 15 files: registry (60 items), completeness ledger, missing data log, source path registry, method registry, figure registry, section readiness matrix, claim boundary registry, pending ledger, restore notes, consistency recheck, active tex dependencies (21 entries), cleanup plan. S4.1/S4.2 data COMPLETE; S4.3 partial (SHAP available for HV only, needs 5 tasks); S4.4 partial (candidate script trace pending); experimental BLOCKED. No frozen models or protected artifacts modified. Dry-run cleanup plan ready (no files moved).

- 2026-06-08: Frozen workflow material pool established. Full read-only audit across 11 chains (A–K): data release, descriptors, benchmark, feature optimization, tuning sensitivity, OOF diagnostics, evidence lines, candidate space, Pareto/profiles/VC, experimental (pending), figures, citations. 10 material pool files generated including MANUSCRIPT_MATERIAL_POOL.md, MANUSCRIPT_FACT_LOCK.json, SOURCE_TRACE_MAP.csv, METRIC_DEFINITION_REGISTRY.md, METHOD_CHAIN_REGISTRY.md, FIGURE_SOURCE_REGISTRY.csv, CLAIM_EVIDENCE_MATRIX.csv, CONSISTENCY_CHECK_SUMMARY.md, PENDING_ISSUES_FOR_USER_REVIEW.md. All canonical values verified against frozen source files; no conflicts requiring intervention. 6 pending issues identified for user review (phase-risk macro discrepancy, normalization bounds, experimental data, figure numbering, candidate-space trace, Spearman figure ref). No models, feature selections, candidate predictions, T1-T5, Pareto, profiles, or VC modified. Audit at `manuscript/workflow_audits/frozen_workflow_material_pool_20260608/`.

- 2026-06-08: Citation order audited and S4.2 connection fixed. All 20 new S4.1 keys appear as [28]–[47]; all S4.2 keys appear after (Lookman2019 [48]–Huang2019 [55]); pre-existing keys [11]–[23] correctly appear before S4.1. FloatBarrier between S4.1/S4.2 removed (forced page break). Fig.4 wrapper uses [!t]. Build: 15 pages, 0 undefined, 0 duplicates. Audit at `manuscript/workflow_audits/s4_1_citation_order_and_s4_2_connect_20260608/`.

- 2026-06-08: S4.1 citation repair completed. 22 new verified BibTeX entries added to references.bib (all DOIs verified via Crossref/publisher). All 12 old/unverified citation keys in S4.1 replaced with verified keys across 4 citation clusters. 0 undefined citations after build. S4.2 order confirmed to follow S4.1. No model, candidate, T1-T5, Pareto, profile, or VC modified. Audit at `manuscript/workflow_audits/s4_1_citation_and_s4_2_order_fix_20260608/`.

- 2026-06-08: S4.1 section restructuring completed. New Section 4.1 "Data adequacy and task-role support" inserted with new Fig.4 (fig:data_task_role, `figures/fig4/fig4.png`). Previous S4.1 shifted to S4.2; previous Fig.4 moved to Fig.5 (fig:surrogate_performance_readiness, `figures/fig5/fig5.png`). 5 paragraphs of new prose covering parallel-coordinate composition coverage, mechanical property distributions, and phase-label co-occurrence. 6 new citation keys mapped to existing bib entries; 7 undefined (documented in MISSING_CITATIONS.md). Build: 14 pages, 0 errors, 0 duplicate, 0 undefined control sequences. Audit at `manuscript/workflow_audits/s4_1_data_task_role_fig4_integration_20260608/`. No model, candidate, T1-T5, Pareto, profile, or VC modified.

- 2026-06-08: SHAP completion for 5 remaining tasks. SHAP summary bar plots (top-16, mean|SHAP|) generated in isolated venv for HV-high, YS-high, UTS-high, EL-good, and phase-risk following HV regression template. Phase-risk uses global aggregation across 9 MultiOutputClassifier estimators. SHAP at `figures/fig6_shap_single_panels/`; audit at `manuscript/workflow_audits/s4_3_shap_completion_20260608/`. No frozen models modified.

- 2026-06-08: S4.1 Fig.4 dataset coverage final v4 completed. 6 panels (18 files): (1) phase ring chord — leader lines for small labels (Sigma/L12/Laves/Unknown/B2), name+count stacked, canvas expanded; (2) property violin 4-line — ylim expanded, threshold text repositioned; (3-4) parallel coordinates 5-role+6-task — background alpha boosted to 0.26, linewidth 0.65, shadow alpha 0.10, median lw 2.4; (5) phase complexity boxplot NEW — per-label multi-label set size; (6) element boxstrip re-export. Times New Roman embedded (4 variants). UMAP/RadViz/UpSet paused. No model, candidate, T1-T5, Pareto, profile, or VC modified. Figures at `figures/fig4_dataset_coverage_final_v4/`; audit at `manuscript/workflow_audits/s4_1_fig4_dataset_coverage_final_v4/`.

- 2026-06-08: S4.1 Fig.4 dataset coverage v3 completed (converged). 5 panels: (1) property coverage violin 4-line (HV/YS/UTS/EL, threshold lines, minor layout fixes); (2) classical parallel coordinates with independent vertical axes and Q25–Q75 shadow ribbons — 6-task and 5-role versions, each variable axis displays its own tick marks and original units, background sample lines alpha=0.12, median lw=2.2, shadow alpha=0.14; (3) phase ring chord — outer prevalence ring + inner co-occurrence curves (up to 30 per pair, proportional to strength, alpha 0.12–0.40); (4) phase prevalence standalone bar chart. Times New Roman verified (4 variants). UMAP, RadViz, UpSet paused. No model, candidate, T1-T5, Pareto, profile, or VC modified. Figures at `figures/fig4_dataset_coverage_single_panels_v3/`; audit at `manuscript/workflow_audits/s4_1_dataset_coverage_fig4_v3/`.

- 2026-06-08: S4.1 Fig.4 dataset coverage v2 single panels completed. 12 figure panels (36 files): property coverage violin (4-line, HV/YS/UTS/EL), parallel coordinates (6-task + 5-role, ribbon + lines-only), element box-strip grid (9 descriptors × 6 tasks), phase UpSet (top-12 combos + dot matrix + prevalence bars), phase co-occurrence matrix (Jaccard + bubble), and UMAP projections (task membership, Al+Ti, Ni/(Al+Ti)). Times New Roman confirmed available; no titles, no panel labels. UMAP via isolated venv. No model, candidate, T1-T5, Pareto, profile, or VC modified. Figures at `figures/fig4_dataset_coverage_single_panels_v2/`; audit at `manuscript/workflow_audits/s4_1_dataset_coverage_fig4_v2/`.

- 2026-06-08: S4.1 Fig.4 dataset architecture redesign v2 completed. Three figure types: (A) RadViz composition-task coverage map (unique, balanced, with-inset versions) — Fe/Co/Ni/Cr/Al/Ti anchors on unit circle, task-colored overlays; (B) Phase chord/circos co-occurrence map for 9 phase labels with prevalence inset — arcs proportional to set size, bezier chords for pairwise co-occurrence; (C) Property coverage violin 4-line (HV/YS/UTS/EL) retained. All from real release CSVs. No model, candidate, T1-T5, Pareto, profile, or VC modified. Figures at `figures/fig4_dataset_architecture_redesign_v2/`; audit at `manuscript/workflow_audits/s4_1_dataset_architecture_redesign_v2_20260608/`.

- 2026-06-08: S4.1 "Dataset coverage and task-role support" Fig.4 single-panel architecture figures generated. 7 figure types across 54 files: (1) property distribution violin for HV/YS/UTS/EL with threshold lines; (2) mechanism-coordinate violin by task (Al+Ti, Al/Ti, Ni/(Al+Ti)) in raw and log-ratio versions; (3) elemental composition violin unique + task-balanced; (4) binary label balance diverging stacked bar; (5) phase label prevalence lollipop; (6) phase-risk UMAP overall label-count + label-wise facets (9 labels) + individual label panels — UMAP run in isolated venv .venv_hea_umap_py310 (numpy 1.26.4, umap-learn 0.5.5, n_neighbors=50, min_dist=0.05); (7) audit with SOURCE_TRACE, FIG4_PANEL_RECOMMENDATION, and all source CSVs. No model, candidate, T1-T5, Pareto, profile, or VC modified. All panels at `figures/fig4_dataset_architecture_single_panels/`; audit at `manuscript/workflow_audits/s4_1_dataset_architecture_fig4_20260608/`.

- 2026-06-06: UMAP coverage figures for S4.1 generated in isolated venv (.venv_hea_umap_py310). Main env umap 0.5.12 crashed (exit code 127, numba/numpy ABI conflict). Isolated venv uses numpy 1.26.4, numba 0.59.1, umap-learn 0.5.5 — successful. Three figure versions: unique-composition facet, task-balanced facet, all-task overlay. Input features: Fe, Co, Ni, Cr, Al, Ti, Al+Ti, Al/Ti, Ni/(Al+Ti). UMAP params: n_neighbors=15, min_dist=0.1, metric=euclidean, random_state=42, init=spectral. UMAP is qualitative coverage visualization, not quantitative composition distance. No model, candidate, T1-T5, Pareto, profile, or VC artifacts modified. Audit at `manuscript/workflow_audits/s4_1_umap_repair_20260606/`.

- 2026-06-06: S4.1 single-panel Fig. 4 coverage figures regenerated. 6 figure types produced: (a) mechanism-coordinate coverage maps (Al+Ti vs Ni/(Al+Ti) and Al/Ti vs Al+Ti) in unique and task-balanced versions as 2x3 facets; (b) PCA coverage unique + task-balanced; (c) PaCMAP coverage (UMAP failed — exit code 127, numba JIT conflict; replaced by PaCMAP); (e) ridge/violin target distributions for HV/YS/UTS/EL; (f) diverging stacked bar for binary label balance; (g) lollipop chart for phase label prevalence. All panels use real release CSVs. No model, candidate, T1-T5, Pareto, profile, or VC artifacts modified. Audit at `manuscript/workflow_audits/s4_1_dataset_coverage_single_panels_20260606/`. Output panels at `figures/fig4_dataset_coverage_single_panels/`.

- 2026-06-06: S4.1 dataset coverage and task-role support source data and Fig. 4 draft generated. Five source CSVs produced: task counts (6 tasks, 530-4957 samples), binary label balance (HV-high/YS-high/UTS-high/EL-good), property distributions (HV/YS/UTS/EL), phase label prevalence (9 labels, 4 low-prevalence), and task availability overlap matrix. Multi-panel figure (element distributions, target histograms, binary balance, phase prevalence, evidence mapping) saved to `figures/fig4_dataset_coverage/`. UMAP panel skipped (numba/umap env incompatibility). No model, candidate, T1-T5, Pareto, profile, or VC artifacts modified. Audit at `manuscript/workflow_audits/s4_1_dataset_coverage_fig4_20260605/`.

- 2026-06-05: Task-specific Spearman rank-correlation maps integrated as Supplementary Fig. S1 and cited in S3.2 as descriptor-space diagnostic context. Six-panel Spearman figure positioned as SI/S3.2 feature-space diagnostic evidence, not as S4 model-performance or causal evidence. Main-text citation uses `Supplementary Fig.~S1` to avoid cross-document reference issues. SI figure wrapper at `figures/si_spearman/figS_taskwise_spearman_maps.tex`; standalone SI at `supplementary_information.tex`. Source image from `figures/spearman@2x@2x.png`. Build: main 13 pages, SI 2 pages, both 0 errors. No model, feature selection, candidate prediction, T1-T5 score, Pareto rank, profile score, or VC selection modified. Audit at `manuscript/workflow_audits/s3_2_spearman_si_integration_20260605/`.

- 2026-06-05: S4.1 final manuscript prose integrated into `04_results_discussion.tex` around task-wise surrogate performance and screening readiness. Section organized by T1 hardness-benefit, T2 strength-threshold, T3 ductility-safety, T4 phase-compatibility, and T5 boundary-evidence logic. All 15 citations resolved (9 missing keys replaced with existing bib entries via verified substitutions). Fig.4 placed as standalone page (figure*[p] + clearpage) before Section 4, caption updated to match final assembled figure panels. Build: 12 pages, 0 errors, 0 undefined citations, 0 overfull. No model, dataset, candidate score, Pareto assignment, profile score, or VC selection modified. Audit at `manuscript/latex/drafts/s4_1_surrogate_performance_diagnostics_20260603/`.

- 2026-06-05: S4.1 per-task diagnostic figure suite finalized. Six per-task figures generated: HV regression parity-residual (with marginal KDE), four binary classifier 2x2 diagnostic panels (PR/ROC/calibration/confusion-matrix), and phase-risk label-wise diagnostic panel. Earlier metric-card/heatmap designs superseded. Final assembled Fig.4 uses user-provided composite image at `figures/fig4/fig4.png`. Diagnostic plots based on read-only OOF recomputation from frozen pipeline config. All downstream artifacts unchanged. Output at `manuscript/latex/figures/fig4/per_task_diagnostics_final_corrected/`.

- 2026-06-05: S3.2/SI Spearman rank-correlation diagnostic decision finalized. HV-regression Spearman figure retained as Supplementary/S3.2 descriptor-space diagnostic, NOT as S4 main-result figure. Interpreted as task-specific descriptor-space structure, not causal evidence or feature independence proof. VIF panel removed (deterministic composition-derived variables make VIF unstable). Accepted style: Spearman-only square matrix, upper-triangle rho heatmap, lower-triangle bubble correlations, top x labels, no VIF, no left-side group labels. HV-reg template at `manuscript/workflow_audits/s3_2_hv_reg_spearman_vif_template_20260605/` (v1 through v4 clean).

- 2026-06-05: HV-regression Spearman-only square template finalized (v4 clean). 16 descriptors: Fe, Co, Ni, Cr, Al, Ti, Al+Ti, Al/Ti, Ni/(Al+Ti), VEC, delta, electroneg., shear modulus, metallic radius, atomic radius, bulk modulus. Exposes structured descriptor coupling (metallic/atomic radius |rho|=0.997; Al vs Al/Ti |rho|=0.954; VEC-radius |rho|~0.94). Figure positioned as SI/S3.2 context. No feature selection or model changed.

- 2026-06-05: Five remaining task-line Spearman figures COMPLETED. HV-high (15 desc.), YS-high (16 desc.), UTS-high (16 desc.), EL-good (14 desc.), phase-risk (16 desc.) each generated with task-specific selected features + shared core chemistry/ratio descriptors. Distinct muted diverging palettes per task. All figures: square cells, upper-triangle rho heatmap, lower-triangle bubbles, no VIF, no left labels. Audit at `manuscript/workflow_audits/s3_2_taskline_spearman_diagnostics_20260605/` with per-task subdirectories. All six task lines (including HV-reg) have Spearman diagnostics ready.

- 2026-06-04: S4.1 frozen-model diagnostic performance audit and Fig.4 generation completed. Diagnostic metrics extracted from pre-computed benchmark CSV (`03_full_benchmark_results.csv`): HV regression R^2=0.818 (sealed), MAE=61.6, Spearman rho=0.899; binary classifiers ROC-AUC 0.857-0.963, F1 0.773-0.862; phase-risk micro PR-AUC=0.925, label-wise PR-AUC 0.269 (Sigma)-0.977 (SS). Per-sample OOF predictions not available (not saved in benchmark). Fig.4 generated with 3 panels: (a) 6 metric cards, (b) diagnostic heatmap, (c) task-to-evidence mapping (T1-T5). Fig.4 LaTeX include at `figures/fig4/fig4_surrogate_performance_readiness.tex`. Build: 10 pages, 0 errors, 0 undefined, 0 duplicate, 0 overfull. matplotlib 3.10.8 replaced with 3.9.4 to fix savefig crash (numpy upgraded 1.26.4->2.2.6, compatibility to be monitored). All frozen models, datasets, candidates, Pareto assignments, reference-profile scalarizations, VC selections UNCHANGED. Audit at `manuscript/latex/drafts/s4_1_surrogate_performance_diagnostics_20260603/` and `manuscript/workflow_audits/fig4_surrogate_diagnostics_20260603/`.
- 2026-06-03: Fig.3 vertical benchmark redraw following old style. Contribution-stacked design discarded. 2×3 vertical bar panels using old Fig.3 plotting style (`generate_fig3_benchmark_v2.py`). 6 challengers removed (retained in audit), ~50 models kept. Red bars = frozen model, grey = comparators. No score-component stacking, no horizontal bars, no red markers. Caption updated. Build: 10 pages, 0 errors. No frozen models modified.
- 2026-06-03: Fig.3 deconflicted contribution redraw completed. 6 winning challenger comparators removed from manuscript-facing display (retained in audit). 50 models kept across 6 tasks. Bars decompose selection score into primary-metric (blue), stability-penalty (orange), and parsimony-bonus (green) contributions, with black tick at final score and red marker for frozen model. Build: 10 pages, 0 errors, 0 undefined, 0 duplicates. No frozen models or protected artifacts modified.
- 2026-06-03: Challenger HPO v1 completed. Tuned 4 model families × 6 tasks under branch-isolated RandomizedSearchCV + nested confirmation. Performance gate: YS-high (ET +0.018, PASS_STRONG), UTS-high (ET +0.014, PASS_STRONG), EL-good (HGB +0.008, PASS_WEAK), phase-risk (ovr-RF +0.041, PASS_STRONG). HV regression and HV-high: NO_GAIN (old frozen ET/RF remain best). Downstream branch NOT triggered — 2/6 tasks no gain, strengthening line unchanged. All old frozen models preserved. Audit at `manuscript/workflow_audits/challenger_hpo_v1_20260603/`.
- 2026-06-03: Expanded greenleaf benchmark completed. Evaluated 9–10 models per task (regression/binary) and 7 models (phase-risk) under the frozen benchmark protocol on frozen feature subsets. 4 tasks have comparators beating frozen models (HV reg: GBM 0.7985>ET 0.7959; YS-high: HGB 0.8669>RF 0.8571; UTS-high: HGB 0.8473>RF 0.8419; phase-risk: ovr-GBM 0.7322>ovr-RF 0.7074). All downstream frozen models unchanged. Fig.3 updated to expanded version at `figures/fig3/fig3_expanded_model_benchmark.pdf`. Audit at `manuscript/workflow_audits/expanded_greenleaf_benchmark_20260601/`. Build: 10 pages, 0 errors. No protected artifacts modified.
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


## 2026-12-29 — JAC source and supporting data

The two source files in `manuscript/submission/jac/` use the existing submission figures. The Introduction now cites Liao et al. and the data availability statement links to [DATABASE](https://github.com/chenyifan030206-png/DATABASE/tree/8e3782c9854fd503436a6b5a6a9b08b91b32443d). See `manuscript/workflow_audits/jac_intro_data_20261229/` for source mapping and build checks. The existing submission ZIP, protected manuscript, models and experimental records are unchanged.
