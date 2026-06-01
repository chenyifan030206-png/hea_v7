# Methods 3.1 Paragraph Structure

## P1 Curated Data Foundation Motivation

- Paragraph function: Explain why the framework requires curated task data before candidate prioritization.
- Logic start: Section 2 defines conceptual evidence roles.
- Logic end: Methods 3.1 implements these roles through curated data foundation and task labels.
- Evidence needed: planning file, performance release summary, release quality audit.
- Citation needs: `Dunn2020_Matbench`, `ZhangLing2018_SmallData`, `Ward2018_Matminer`.
- Table/figure link: Fig. 2 or task-role table; Table 1 extension.
- Forbidden claims: Do not write data prove coating performance.

## P2 Record Harmonization / Label Availability

- Paragraph function: Describe record harmonization and task-relevant label availability.
- Logic start: Literature-derived alloy records contain different targets and phase descriptions.
- Logic end: The project organizes them into released task datasets for screening use.
- Evidence needed: `reports/performance_release_summary.md`, `reports/phase_release_summary.md`, `data/releases/`.
- Citation needs: `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`, `Wen2019_HEAML`.
- Table/figure link: SI release inventory; compact main-text statement only.
- Forbidden claims: Do not include full label-count result narrative; do not imply labels are experimental validation.

## P3 Task-Role Mapping

- Paragraph function: Define each task by evidence role.
- Logic start: HV regression, HV-high, YS-high, UTS-high, EL-good, and phase-risk/internal phase support represent different signal types.
- Logic end: These tasks map to hardness potential, strength potential, ductility safety, and phase-compatibility support.
- Evidence needed: `02_final_model_composition.csv`, CH02 Table 1 draft, task release files.
- Citation needs: `Wen2019_HEAML`, `Dunn2020_Matbench`, `Lookman2019_ActiveLearning`.
- Table/figure link: `CH03_1_TASK_ROLE_TABLE_DRAFT.md`.
- Forbidden claims: Do not report model performance; do not treat any task as direct proof.

## P4 Phase-Support / Phase-Risk Role

- Paragraph function: Bound phase-related evidence.
- Logic start: Phase labels can provide compatibility information, but phase text and substructure labels have uncertainty.
- Logic end: phase-support is used only as phase-compatibility support.
- Evidence needed: phase release summary, phase QA in release quality audit.
- Citation needs: `Zhou2019_PhaseML`, `Huang2019_PhasePredictionHEA`, `Guo2011_VEC`, `Zhang2008_SolidSolutionHEA`, `Troparevsky2015_SinglePhaseCriteria`.
- Table/figure link: task-role table and SI phase-label QA table.
- Forbidden claims: Do not write phase fraction prediction; do not write XRD/TEM phase proof.

## P5 Applicability-Domain And Claim-Boundary Handling

- Paragraph function: Explain how data limitations are controlled.
- Logic start: Literature-derived datasets have source, overlap, and applicability limits.
- Logic end: Applicability-domain and claim-boundary logic prevents overclaiming.
- Evidence needed: final seal report, release quality audit, Chapter 2 claim boundary.
- Citation needs: `Dunn2020_Matbench`, `ZhangLing2018_SmallData`; `Lundberg2017_SHAP` only if interpretability is mentioned.
- Table/figure link: SI QA tables; no detailed Results figure.
- Forbidden claims: Do not write complete generalization; do not write failed gate / poor generalization in main text.

## P6 Transition To Feature-Optimized Modeling

- Paragraph function: End by handing off to Methods 3.2.
- Logic start: After task data and roles are defined, feature/model implementation is needed.
- Logic end: Methods 3.2 will describe feature-optimized modeling and implementation.
- Evidence needed: `02_final_model_composition.csv` as task availability pointer only.
- Citation needs: no new citation unless adding a new claim.
- Table/figure link: none required; can reference task-role table.
- Forbidden claims: Do not discuss feature selection, hyperparameters, model metrics, SHAP, or CAND scoring here.
