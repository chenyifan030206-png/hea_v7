# Methods 3.1 Citation Plan

Policy: use only verified keys from `manuscript/latex/bib/references.bib`. Missing needs are TODO only.

## Materials ML Data / Descriptor Construction

- Claim function: Curated composition/property records and descriptors support materials ML workflows.
- Verified keys: `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`, `Dunn2020_Matbench`.
- Use in: P1/P2.

## Small-Data Materials ML

- Claim function: Materials datasets often require careful task definition and claim boundaries.
- Verified keys: `ZhangLing2018_SmallData`, `Lookman2019_ActiveLearning`.
- Use in: P1/P5.

## HEA ML Screening

- Claim function: ML-assisted HEA screening and property/phase appraisal motivate task-role modeling.
- Verified keys: `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`.
- Use in: P2/P3.

## Phase Prediction / Phase Compatibility

- Claim function: Phase labels and phase criteria can support phase-compatibility screening.
- Verified keys: `Zhou2019_PhaseML`, `Huang2019_PhasePredictionHEA`, `Guo2011_VEC`, `Zhang2008_SolidSolutionHEA`, `Troparevsky2015_SinglePhaseCriteria`.
- Use in: P4.
- Boundary: cite for phase compatibility, not phase fractions.

## Task-Role Or Multi-Property Screening

- Claim function: Multi-property/prioritized design motivates separating evidence roles.
- Verified keys: `Lookman2019_ActiveLearning`, `Ling2017_MLMaterialsDesign`, `Dunn2020_Matbench`.
- Use in: P3/P5.
- TODO: Add direct multi-objective materials optimization citation only if required by main planner.

## Interpretability / SHAP

- Claim function: model interpretability may be mentioned only as later claim-boundary evidence.
- Verified keys: `Lundberg2017_SHAP`.
- Use in: P5 only if needed; preferably defer to Methods 3.2 or Results 4.3.

## Citation Readiness

- Data/descriptor construction: ready.
- Small-data/task-boundary support: ready.
- HEA ML screening: ready.
- Phase-compatibility support: ready.
- Direct task-role design citation: partial; TODO if a more specific reference is required.
