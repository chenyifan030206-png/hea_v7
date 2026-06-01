# Baseline Workflow Comparison

## Acta-style data quality / virtual search space / ML + DOE workflow
- baseline workflow expectation: 数据来源、质量控制、虚拟搜索空间、ML 推荐与实验反馈分层。
- current hea_v7 available artifact: `02_final_model_composition.csv`, `05_candidate_scores.csv`, `05_candidate_shortlist.csv`, `reports/final_review/experiment_execution_summary_for_report.md`。
- missing or weaker part: 当前 CAND_00006 等 final innovation CAND 与 S8 C0/C1/C3 实验路线存在命名不一致。
- severity: high。
- manuscript logic risk: yes。
- source file: `reports/final_review/experiment_execution_summary_for_report.md`; `05_candidate_shortlist.csv`。

## npj Comput Mater-style validation / uncertainty / SHAP boundary
- baseline workflow expectation: repeated validation, uncertainty/error analysis, SHAP as model-behavior interpretation。
- current hea_v7 available artifact: `03_performance_synthesis.csv`, `hv_regression_shap_metadata.json`, `PHYSICS_SANITY_AUDIT.md`。
- missing or weaker part: 其他 task 的 SHAP artifact 未同等完整抽取。
- severity: medium。
- manuscript logic risk: yes if SHAP overclaimed。
- source file: `reports/derived_shap_for_manuscript_v1/PHYSICS_SANITY_AUDIT.md`。

## MSEA laser cladding HEA-style ML-to-coating validation workflow
- baseline workflow expectation: ML candidate -> powder route -> single-track -> multi-track -> coating characterization。
- current hea_v7 available artifact: `reports/single_track_experiment_plan.md`, `reports/powder_batch_recipe_100g.csv`, `reports/characterization_test_matrix.md`。
- missing or weaker part: 当前 final innovation CAND IDs 与旧实验 shortlist C0/C1/C3 未统一。
- severity: high。
- manuscript logic risk: yes。
- source file: `reports/single_track_experiment_plan.md`; `reports/final_experimental_shortlist_v3.csv`。

## npj Materials Degradation-style coating validation chain
- baseline workflow expectation: actual coating composition, cross-section, phase, mechanical/coating characterization。
- current hea_v7 available artifact: `reports/al-si10mg_dilution_measurement_plan.md`, `data/experimental_return_templates/*`。
- missing or weaker part: 尚未发现 completed experimental return data。
- severity: high。
- manuscript logic risk: yes if planned route written as completed validation。
- source file: `reports/al-si10mg_dilution_measurement_plan.md`。

## Nature-level evidence progression
- baseline workflow expectation: high-level problem framing and evidence progression。
- current hea_v7 available artifact: audit pass v2 style rules。
- missing or weaker part: 不应复制 claim strength。
- severity: medium。
- manuscript logic risk: yes if claim escalates beyond evidence。
- source file: `manuscript/chapter_audits/_audit_completion_pass_v2/02_BASELINE_LITERATURE_STYLE_RULES_FOR_AUDIT.md`。
