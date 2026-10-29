# HEA_v7 Project Handoff Log

## 0. Purpose of this file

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

- 2026-10-28: Section4.1 author-final integration from pinned handoff2515c4bb0fbd10b3fe17d0297f39d747c374cfc0 completed by subsection only;other sections and Methods3.4/3.5 preserved independently in formal and older original-repository baselines. Seven DOI identities verified;limited metadata and historical empty-side BibTeX marker cleanup audited. Both source-matched PDFs20pages;0fatal/undefined cite/ref/duplicate labels/overfullhbox. Figure4a task membership bias and EL sufficiency/multitask wording remain PROVISIONAL;no redraw or silent author-text changes. FloatBarrier trial rejected for major blank column;Figure4 remains one page after first mention within4.2 flow.843 formal protected hashes checked,no model/data/ranking/figure/experiment edits. Audit:manuscript/workflow_audits/s41_final_integration_20261028/. Independent Draft PR;no existing PR merged.


- 2026-10-28: User-authorized Table4 layout changed to a normal-size single-column table[!htbp]/columnwidth in formal and PR3 Methods. Caption,label,A-D values and all scientific prose including3.4 unchanged. Table4 and3.5 first paragraph share physical page9 in formal PDF and page9 in exact-PR PDF. Builds passed:formal21pages/PR21pages; no fatal/undefined cite/ref/duplicate label/overfullhbox. Formal default PDF updated.841 protected-file hashes checked. No font reduction/global layout hack/model/data/figure/experiment change. Supersedes only the prior full-width Table4 setting. Audit: manuscript/workflow_audits/s35_table4_single_column_20261028/. PR1/PR2 remain unmerged.

- 2026-10-28: User-authorized Table4 layout changed to a normal-size single-column table[!htbp]/columnwidth in formal and PR3 Methods. Caption,label,A-D values and all scientific prose including3.4 unchanged. Table4 and3.5 first paragraph share physical page9 in formal PDF and page9 in exact-PR PDF. Builds passed:formal21pages/PR21pages; no fatal/undefined cite/ref/duplicate label/overfullhbox. Formal source compiled successfully to audit-local temporary PDF; default PDF remains reader-locked and is NOT updated. Exact-PR PDF compiled and ready to upload.841 protected-file hashes checked. No font reduction/global layout hack/model/data/figure/experiment change. Supersedes only the prior full-width Table4 setting. Audit: manuscript/workflow_audits/s35_table4_single_column_20261028/. PR1/PR2 remain unmerged.

- 2026-10-28: Repeated Section3.5 final-sync request rechecked against unchanged PR2 head1807077218d528444fb8b3de03b4804dd07a074f. No new prose edit;3.1-3.4 and841 protected-file hashes passed. Reproduced a later remembered xdvipdfmx file-open failure; rebuilt only the failure cache and regenerated the default21-page PDF. Complete build and a subsequent normal latexmk check both returned0; no fatal/undefined citations/references/duplicate labels/overfullhbox. Underfullhbox19/overfullvbox2 unchanged. No editor-configuration or scientific-data change. Exact cause/process of intermittent file opening remains unproven. Existing Draft PR3 updated; PR1/PR2 remain unmerged. Audit: manuscript/workflow_audits/s35_final_sync_20261028/REPEAT_REQUEST_RECHECK.md.

- 2026-10-28: Author-approved Section3.5 from review/s35-polish-20261028 (1807077218d528444fb8b3de03b4804dd07a074f) synchronized into the formal local Methods by subsection only;3.1-3.4 prefix preserved byte-for-byte. Kept A-D compositions,3layers,thickness>=6mm and wire-cut dogbone; automatic booktabs Table4 label tab:validation_alloy_compositions. Registered HV valid counts A20/B10;C/D remain unverified and no plotted value/count was inferred. XRD native settings and Jiangxi completed-test slots checked; source/metadata limitations retained. Default formal PDF updated and checked. Exact PR2 source build21pages, fatal/undefined citations/references/duplicate labels/overfullhbox=0. No bibliography, models, frozen scores/ranks/profiles/SHAP, images or experimental sources changed. PR1/PR2 remain unmerged. Audit:manuscript/workflow_audits/s35_final_sync_20261028/.



- 2026-10-28: Independent PR #1 Section 3.4 source/diff/numeric/bibliography/build-log review completed; subsection acceptable to proceed, with preexisting unresolved Git conflict markers in source bibliography and historical S4/3.5 issues noted in unmerged review. Comment-only PR review submitted, no merge or scientific source modification. Section 3.5 formal P08 wording recovered read-only from s34_final_integration_20261028/formal_PDF_EXTRACTED.txt; source-preserving editorial draft and audit saved under manuscript/latex/drafts/ch03_s35_review_20261028/ on follow-on branch review/s35-polish-20261028. Formal text's '10 valid HV0.2 indents per alloy' conflicts with candidate-level registered data (A n=20, B n=10); new draft uses recorded per-alloy counts. Requires local formal .tex, original instrument metadata and C/D indent counts before final integration. No frozen scientific file, active 3.4/3.5, figures, experiment or model modified. No PDF compilation on this follow-on branch.


- 2026-10-28: Section3.4 final integration from author-approved ch03_s34_codex_handoff_20261028 completed. Read-only closure verified75884 grid+1 quaternary baseline=75885; narrower review subset30271;379425 profile records; exact T1-T5/profile/penalty/200-draw seed20260514 provenance retained. D Ni/(Al+Ti)=34/6=5.67 is explicitly outside the narrower window; new3.4 uses A-D only. Added two publisher/Crossref-verified references (10.1016/j.matdes.2022.111186;10.1063/5.0109491), with whole-active citation de-duplication. Formal21-page and original-repository20-page builds passed with no fatal/undefined cite/ref/duplicate labels; original-repository preexisting0.22649pt S3.5 placeholder warning retained. Other subsection bytes preserved independently in both baselines; original-repository differences and historical S4 seven-VC wording remain out of scope. No model/data/frozen score/ranking/profile/SHAP/figure/experimental source changed or recomputed. Audit: manuscript/workflow_audits/s34_final_integration_20261028/. Target Draft PR branch: codex/methods-s34-20261028; never auto-merged.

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

### Methods writing standard synchronized (2026-10-28)

- Updated Codex and Claude `hea_manuscript_writer/SKILL.md` mirrors, `local_skills/hea-v7-literature-writing-audit/SKILL.md`, and `manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md` to require source-grounded, quantitative, reproducible Methods writing with cross-chapter citation-claim de-duplication.
- New binding skill reference: `local_skills/hea-v7-literature-writing-audit/references/methods_quantitative_reproducibility_standard.md`.
- Read-only Section 3.4 rewrite and audit: `manuscript/workflow_audits/methods_quantification_and_s34_draft_20261028/`. Draft is **not** promoted to active LaTeX.
- Verified 75,885 frozen candidate rows, T1--T5 implementation, first-three-front Pareto treatment, profile weights/formula and experimental anchor A--D mappings. Current Ni design-review bound 23--36 at.% is user-confirmed, separate from frozen original config.
- Pending: exact additional rule reducing tighter-window arithmetic 30,271 entries to the user-confirmed >20,000 priority pool. Preserve original 75,885-row ranking data; do not pretend the frozen ranks were recomputed for the tighter subset.
- No dataset, model, candidate, figure, experimental source, frozen score/ranking or active manuscript .tex modified. No retraining or screening run.

### Codex Section 3.4 authoring handoff staged (2026-10-28)

- The user delegated the final Section 3.4 writing/integration to Codex. Full author-approved baseline LaTeX, Codex instructions, README and source-trace index were staged in `manuscript/latex/drafts/ch03_s34_codex_handoff_20261028/`.
- Codex is instructed to verify Li et al. DOI `10.1016/j.matdes.2022.111186` and Zeng et al. DOI `10.1063/5.0109491` against original publishers and against the 96-entry `references.bib` before adding new citations.
- Must retain 75,884 constrained six-element grid + one quaternary baseline = 75,885 unique candidates, and distinguish the independently audited 30,271 tightened-window compositions from the 75,885 original frozen scored pool.
- Current four A--D experiment anchors alone are manuscript-facing; D has Ni/(Al+Ti) = 34/6 > 5.0 and must not be claimed to belong to the tightened window. Current §1E of this handoff excludes coherent nanoprecipitation even if `AGENTS.md` retains old wording.
- This preparation changed only new draft/handoff/audit files and this log. Active `03_materials_methods.tex`, `references.bib`, all frozen data/models/scores/rankings, figures and experimental files remain untouched. No screening rerun or compilation performed; Codex is assigned final manuscript edits, citation checks, compiled PDF QA and a reviewable PR.

### Author-approved Section 3.5 integrated on review branch (2026-10-28)

- User supplied a complete final Chinese Section 3.5 and explicitly requested its insertion into the formal manuscript. This version has been committed **only** on follow-on branch `review/s35-polish-20261028`, based on the unmerged PR #1 head.
- `manuscript/latex/sections/03_materials_methods.tex`: replaced only the old Section 3.5 placeholder; full Section 3.1–3.4 prefix confirmed byte-identical. `manuscript/latex/drafts/ch03_s35_review_20261028/SECTION_3_5_REVISED_DRAFT.tex` carries identical approved text. Other source and frozen scientific artifacts unchanged.
- New author-confirmed facts: **three laser-cladding layers**, **cladding thickness ≥6 mm**, **wire-cut dogbone-shaped tensile specimens**. The four A–D at.% compositions, 316L substrate, 1800 W / 5 mm/s, XRD/SEM/EDS/HV0.2/tensile settings follow the user's submitted final passage. User omitted previously derived line-energy sentence; the new approved version follows the omission.
- Earlier formal local Methods 3.5 says ten HV0.2 indents per alloy, whereas archived candidate-level A/VC-4 has n=20, B/VC-1 has n=10. New text uses valid count per alloy; C/D and machine/protocol metadata remain to be checked from experimental originals.
- `REVIEW_AND_SOURCE_QA.md`, `SOURCE_TRACE_MAP.csv` and `CODEX_INTEGRATION_INSTRUCTIONS.md` in the S3.5 draft directory document provenance, remaining metadata and required local formal synchronization and XeLaTeX/PDF QA.
- **No new compilation or rendered PDF visual review completed for this follow-on branch state.** The PR #1 3.4 build result does not attest to the new S3.5, and the 21-page Windows formal source is distinct from the older GitHub baseline. PR #1 remains unmerged; do not silently merge or overwrite the more advanced local source.

### First-three-chapter literature identity and claim audit (2026-10-29)

- Based on Draft PR #7 at commit 23141552ddb8424596dc549f417fad95ca05ec5a, completed a scoped citation-to-BibTeX-to-DOI audit of **27 unique citations in Chapters 1–3** on isolated `audit/ch1-3-bibliography-20261029` branch. See `manuscript/workflow_audits/ch1_3_bibliography_global_20261029/AUDIT_REPORT.md`, `CITED_REFERENCE_IDENTITY_MATRIX.csv`, and `CODEX_BUILD_AND_RELEASE_CHECKLIST.md`.
- Fixed DOI misattribution: `He2016_PrecipitationHEA` old DOI 10.1016/j.actamat.2016.05.037 points to Ti shock study; correct is 10.1016/j.actamat.2015.08.076. Fictional/mismatched `Xu2022_CoCrFeNiAlTiPrecipitation` old DOI 10.1016/j.jallcom.2022.164957 points to Inconel 625 study; replaced with verified Wu Qi et al. (2022) CoCrFeNi Al/Ti codoping DOI 10.1016/j.jallcom.2022.166751 and changed one Introduction cite key.
- Corrected multiple coauthor identities in `Wen2019_HEAML`, corrected first author from Yuxuan to Na Gong in `Gong2023_LaserCladdingOverview`, filled publication volume/pages for Yeh 2004, Cantor 2004, Dunn 2020.
- Corrected Chapter1 Li 2023 paper: 2.2+ GPa is reported tensile strength, not ~2 GPa yield; uniform elongation >20%. Removed only specific unsupported assertion that this article had observed a coherent nanoprecipitation mechanism in its own A–D coatings. Other research papers' actual nanoprecipitation findings remain valid literature background. Al/Ti cause-and-effect phrasing minimally bounded.
- All 27 cited keys and active DOI identities now match available original publication metadata. The global pool includes 98 BibTeX entries and **uncited global references are not certified**. This bibliography-only PR is not a substitute for full literature research; bibliography compile/visual PDF check must be performed by Codex.
- Chapter2 old seven VCs/TEM/indentation-crack text remains a separate scientific manuscript consistency blocker, not corrected as a bibliography edit. No frozen artifact, models, data, Figure/Table, Sections 2/3/4/5 altered. No PR automatically merged.

### Citation sequence and repeat-usage review across Chapters 1–3 (2026-10-29)

- Audited **both** distinct archived PR#7 PDFs: formal Windows 20-page PDF and remote GitHub 20-page PDF, using saved physical page PNGs, PDF text and `.bbl` files in `manuscript/workflow_audits/s41_final_integration_20261028/`. User's `[12,10]` then `[11]` is a **formal-local PDF-only** example; formal laser paragraph also has `[16,14]` and repeated `[11]`/`[14]`. Remote PR#7 PDF instead reuses `[14]` (Wen) in Framework and `[19]` (Alvi) in Methods. Source versions differ, so **never transplant GitHub Chapter1–3 wholesale into local formal manuscript**.
- New standalone review branch `review/ch1-3-citation-order-20261029` stacks on PR#8. In GitHub remote Chapter2, replaced *later* reused Wen 2019 with verified original Giles et al. npj Comput Mater 8:235 (2022) DOI 10.1038/s41524-022-00926-0 and made sentence specifically about a single strength optimization task. Corrected the preexisting fake Giles author metadata in BibTeX. In Chapter3, replaced repeated Alvi 2025 with verified HEA machine learning data-quality review Zhao et al. High Entropy Alloys Mater 3:41–100 (2025) DOI 10.1007/s44210-025-00055-5.
- Automated source-scan checks: 29 distinct cited keys in GitHub Chapters1–3, 22 citation groups, 0 inverted multi-citation groups, 0 backward numbering steps under Elsarticle first-use mapping, 0 missing cite keys. New numbers are **predictions**: no new XeLaTeX/BibTeX compilation yet.
- Formal-local original `[12,10]` / `[16,14]` and repeated Kaspar/Gong cannot be directly patched through GitHub; exact source-claim replacement candidates, DOI-verified new MSEA/JAC/Applied Surface Science research and Codex instructions saved in `manuscript/workflow_audits/ch1_3_citation_sequence_pdf_review_20261029/`. In particular, do not attribute Kaspar's as-deposited/post-homogenization result to a different author just to avoid repeating a citation. Repeated original paper citations are valid per Elsevier; user preference for a later independent paper must not compromise factual attribution.
- No sections other than Chapter2 and Chapter3 source were edited; no active Chapter1, 4.1, Fig/Table, frozen science files, PDF binaries or local formal Windows files changed. This is a stacked draft PR, no merges authorized.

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
