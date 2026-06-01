# 02_COMPREHENSION_TEST.md — Test 1: Handoff Comprehension

## Test result: PASS

### 1. What is the current only manuscript-facing mainline?

Multi-objective collaborative screening framework -> feature-optimized surrogate evidence -> validation-composition prioritization -> validation compositions -> laser-cladding validation -> coherent nanoprecipitation-mediated strengthening path.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 1, line 13-20.

### 2. Why should old CAND / REP-CAND not appear in manuscript prose?

Old CAND / REP-CAND were historical exploration routes. REP-derived collaborative screening has been adopted as the manuscript candidate-prioritization logic, but the manuscript-facing naming should use "validation compositions" / "验证成分", not internal route names. Old CAND/REP-CAND terms are forbidden in manuscript prose and may only appear in internal audit lists or historical cleanup notes.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 1 (line 22-23), Section 3 (line 49-69).

### 3. What does "validation compositions" mean in this project?

Validation compositions (验证成分 / VCs) are role-defined compositions selected through the multi-objective collaborative screening framework for experimental validation via laser cladding. They are NOT optimum alloys, best alloys, or globally ranked winners. Each VC has a specific validation role (e.g., L1_2-targeted, phase-conservative, ductility-preserving). The VC series (VC-1 through VC-6, plus VC-S1 as composition-space reference) are designed for experimental closure, not computational optimality.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 6 (line 158-189), framework plan Section 3.3.

### 4. What is the highest-risk Introduction claim?

The current final paragraph of the Introduction states that experiments reveal a coherent nanoprecipitation-mediated strengthening path. This must be supported later by direct microscopy evidence such as TEM/SAED/HRTEM/STEM-EDS. If evidence differs, the Introduction final paragraph and Results/Discussion mechanism narrative must be downgraded.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 7 (line 197-198).

### 5. What evidence is needed to support coherent nanoprecipitation-mediated strengthening?

Direct microscopy evidence: TEM, SAED, HRTEM, STEM-EDS (or equivalent). Without TEM-resolved evidence, the L1_2/gamma-prime mechanism claim cannot stand. If L1_2 is not observed, the fallback path is composition transfer, phase constitution, coating integrity, mechanical response, and transferability/generalization evidence.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 7 (line 197-204).

### 6. What is the next task before Section 2 writing?

Full-manuscript old-route residue cleanup. Specifically: clean old-route residues in LaTeX placeholders including old CAND Table 2 placeholder, `Applicability-aware CAND discovery` text, later section titles with old CAND/candidate route text, and figure/table captions inconsistent with validation-composition mainline. Only after cleanup should Section 2 rewrite begin.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 12 (line 299-317) and Section 10 (line 261-279).

### 7. Which files should be read before writing any data-bearing ML section?

Before writing any data-bearing ML section, must reopen:
- `manuscript/workflow_audits/_ml_manuscript_data_package_v1/`
- `manuscript/workflow_audits/_ml_gap_closure_execution_v1/`
- `manuscript/workflow_audits/_ml_hpo_gap_closure_v1/`
- `manuscript/workflow_audits/_ml_tuning_provenance_reconciliation_v1/`

Plus: the handoff log, Introduction, framework plan, title map, figure/table plan, and writing training rulebook.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 5 (line 109) and Section 5A (line 115-154).

### 8. Which artifacts are protected?

Never modify without explicit user instruction:
- datasets, model files, candidate artifacts, SHAP artifacts, figures, experimental files, rankings, frozen artifacts, old ML outputs, previous screening outputs.

Additional: no model retraining, no rerun candidate screening, no candidate ranking overwrite, no replacement of frozen artifacts with derived audit outputs, no modifying source data to make the manuscript easier to write.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 2 (line 26-47).

### 9. What is the status of Introduction?

Introduction Chinese draft is structurally sealed and citation-clean. It is a 5-paragraph Chinese Introduction (P1: ultra-high-strength alloys/2 GPa steels, P2: HEA platform, P3: Al/Ti opportunity-risk, P4: ML collaborative screening framework, P5: laser-cladding validation + coherent nanoprecipitation). Build succeeded as `main_elsevier_intro_refcheck.pdf`. Undefined citations resolved, citation order QA clean, forbidden-term scan clean. However, "structurally sealed and citation-clean" means the Chinese logical draft is accepted, NOT that it is final English translation or submission-ready prose.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 8 (line 207-240).

### 10. What must happen if L1_2 is not observed later?

If L1_2 is not observed, the fallback path is: composition transfer, phase constitution, coating integrity, mechanical response, and transferability/generalization evidence. The Introduction final paragraph and Results/Discussion mechanism narrative must be downgraded. The manuscript would still support transferability validation through composition transfer, phase constitution and role-dependent mechanical response. The framework should not be framed as model failure but as processing context reshaping composition-phase-property relationships.

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 7 (line 199-204) and framework plan Section 4.7.
