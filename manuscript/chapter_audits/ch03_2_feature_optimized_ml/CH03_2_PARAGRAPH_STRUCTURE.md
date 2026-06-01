# Methods 3.2 Paragraph Structure

## P1 Descriptor Representation Motivation

- Paragraph function: Explain why task-role datasets require descriptor representation before modeling.
- Logic start: Methods 3.1 defines labels and task roles.
- Logic end: Methods 3.2 converts those task records into descriptor matrices for task-specific ML.
- Evidence needed: planning file, feature manifest summary, feature activation summary.
- Citation needs: `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`, `Dunn2020_Matbench`.
- Table/figure link: Fig. 3 descriptor hierarchy.
- Forbidden claims: Do not write descriptors prove mechanism.

## P2 Descriptor Groups And Feature Matrix Structure

- Paragraph function: Define descriptor group families and matrix availability.
- Logic start: The feature matrix contains multiple descriptor groups.
- Logic end: These groups support physically informed but claim-bounded input representation.
- Evidence needed: `reports/feature_manifest_summary.csv`, `reports/feature_activation_summary.md`, feature activation manifests.
- Citation needs: `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`.
- Table/figure link: Fig. 3 and SI feature-group table.
- Forbidden claims: Do not imply all descriptors are independent causal variables.

## P3 Task-Specific Feature Optimization

- Paragraph function: Explain task-specific feature subset selection at method level.
- Logic start: Different tasks have different signal roles and data structure.
- Logic end: Feature optimization selects task-specific subsets for parsimony and implementation.
- Evidence needed: `02_final_model_composition.csv`, selected subset summary, feature subset manifests.
- Citation needs: `ZhangLing2018_SmallData`, `Lookman2019_ActiveLearning`, `Dunn2020_Matbench`.
- Table/figure link: model implementation table; SI selected-feature table.
- Forbidden claims: Do not say feature selection discovers mechanisms or optimum alloys.

## P4 Model Implementation And Validation Protocol

- Paragraph function: State task-specific model implementation and leakage-controlled assessment protocol.
- Logic start: Each task requires a fitted model consistent with its role.
- Logic end: Evaluation artifacts are generated under controlled protocols for later Results assessment.
- Evidence needed: final model composition, OOF prediction files, final seal report.
- Citation needs: `Pedregosa2011_Scikit`, `Dunn2020_Matbench`; possibly `Wen2019_HEAML`.
- Table/figure link: model implementation table.
- Forbidden claims: Do not report performance metrics or claim model superiority here.

## P5 Performance Synthesis / OOF Artifact As Assessment Input

- Paragraph function: Describe output artifacts without reporting results.
- Logic start: The pipeline produces OOF/benchmark/performance synthesis artifacts.
- Logic end: These artifacts are reserved for Results 4.2 and Fig. 5.
- Evidence needed: OOF prediction artifact list, `03_performance_synthesis.csv`.
- Citation needs: `Dunn2020_Matbench`; no new citation if only artifact pointer.
- Table/figure link: Fig. 5 later only; not in Methods 3.2.
- Forbidden claims: Do not write detailed performance results.

## P6 Descriptor / SHAP Output Generation And Boundary

- Paragraph function: Define SHAP/descriptor outputs as later interpretation inputs.
- Logic start: Feature-optimized models can generate descriptor-level model-behavior artifacts.
- Logic end: Interpretation belongs to Results 4.3 and cannot be used as mechanism proof.
- Evidence needed: `reports/shap_group_importance.csv`, `reports/shap_global_importance.csv`, derived HV SHAP metadata and summary.
- Citation needs: `Lundberg2017_SHAP`.
- Table/figure link: Fig. 6 later; SI SHAP/dependence outputs if used.
- Forbidden claims: Do not interpret SHAP as physics proof in Methods.

## P7 Transition To Candidate-Space Prioritization

- Paragraph function: Hand off from fitted task models to candidate-space construction.
- Logic start: Task models provide prediction/evidence inputs.
- Logic end: Methods 3.3 defines virtual candidate-space construction and prioritization protocol.
- Evidence needed: planning file, final model composition.
- Citation needs: no new citation unless adding a new claim.
- Table/figure link: no Fig. 7 here; transition only.
- Forbidden claims: Do not write CAND ranking or candidate discovery result.
