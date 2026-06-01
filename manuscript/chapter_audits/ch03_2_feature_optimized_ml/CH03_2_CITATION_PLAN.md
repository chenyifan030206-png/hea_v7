# Methods 3.2 Citation Plan

Policy: use only verified keys from `manuscript/latex/bib/references.bib`. Missing needs are TODO only.

## Descriptor-Based Materials ML

- Claim function: Composition/property descriptors can support materials ML models.
- Verified keys: `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`.
- Use in: P1/P2.

## Small-Data Materials ML

- Claim function: Small materials datasets require careful feature/model design and validation discipline.
- Verified keys: `ZhangLing2018_SmallData`, `Lookman2019_ActiveLearning`.
- Use in: P3/P4.

## Benchmark / Evaluation Protocol

- Claim function: Benchmarking and controlled evaluation are required for model assessment.
- Verified keys: `Dunn2020_Matbench`, `Pedregosa2011_Scikit`.
- Use in: P4/P5.
- TODO: Add project-specific split/protocol citation only if there is an internal methods reference or supplement.

## Interpretable ML / SHAP

- Claim function: SHAP supports model-behavior interpretation.
- Verified keys: `Lundberg2017_SHAP`.
- Use in: P6 only.
- Boundary: do not cite as physical mechanism proof.

## HEA ML Screening

- Claim function: ML-assisted HEA screening motivates task-specific modeling.
- Verified keys: `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`.
- Use in: P3/P4 as background, not as performance proof.

## Citation Readiness

- Descriptor ML: ready.
- Small-data ML: ready.
- Benchmark/evaluation: ready.
- SHAP methodology: ready with boundary.
- Direct feature-optimization method citation: partial; TODO only if main planner requires a specific feature-selection reference.
