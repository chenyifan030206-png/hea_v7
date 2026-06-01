# Methods 3.1 Logic Chain

- Data need -> Candidate prioritization requires curated task-relevant records before model signals can be interpreted.
- Limitation -> Raw HEA records and mixed literature measurements cannot be treated as direct coating validation.
- hea_v7 data/task response -> Performance releases and phase release provide harmonized task-specific datasets.
- Evidence needed -> `reports/performance_release_summary.md`, `reports/phase_release_summary.md`, `reports/release_quality_audit.md`, `data/releases/`.
- Allowed claim -> Curated data foundation supports screening-level task construction.
- Forbidden claim -> Data prove coating performance.

- Data need -> Screening tasks require explicit labels or targets.
- Limitation -> Labels derived from literature properties are not experimental validation of CAND coatings.
- hea_v7 data/task response -> HV regression, HV-high, YS-high, UTS-high, EL-good, and phase-risk/phase-support are defined as separate task layers.
- Evidence needed -> release files, release summaries, model composition artifact for task availability.
- Allowed claim -> Task labels provide role-specific screening evidence.
- Forbidden claim -> Task labels equal completed validation.

- Data need -> Different tasks must contribute different evidence roles.
- Limitation -> Treating all tasks as equivalent model truth causes overclaiming.
- hea_v7 data/task response -> Task-role design separates hardness potential, strength potential, ductility safety, and phase-compatibility support.
- Evidence needed -> `CH02_TABLE1_SIGNAL_ROLE_DRAFT.md`, `02_final_model_composition.csv`.
- Allowed claim -> Each task contributes a bounded screening signal.
- Forbidden claim -> Any task proves final material performance.

- Data need -> Phase-related information is needed but must be bounded.
- Limitation -> Phase labels may include unknown/NA substructure and cannot provide phase fractions.
- hea_v7 data/task response -> phase-risk / phase-support is used as phase-compatibility support.
- Evidence needed -> `phase_release_summary.md`, `release_quality_audit.md`.
- Allowed claim -> Phase labels support compatibility screening.
- Forbidden claim -> Phase fraction prediction.

- Data need -> Data limitations must be visible to later Methods/Results.
- Limitation -> Applicability and warning labels can be misread as failures.
- hea_v7 data/task response -> applicability-domain and claim-boundary logic controls use of data/task evidence.
- Evidence needed -> final seal report, Chapter 2 claim boundary, release QA.
- Allowed claim -> Applicability-domain control bounds claims.
- Forbidden claim -> Complete generalization or failed gate claim.

- Data need -> Methods 3.1 must prepare but not replace modeling implementation.
- Limitation -> Feature optimization/model training belongs to 3.2.
- hea_v7 data/task response -> End with a transition to feature-optimized modeling.
- Evidence needed -> `02_final_model_composition.csv` as task availability pointer only.
- Allowed claim -> The data/task design prepares subsequent feature-optimized modeling.
- Forbidden claim -> Detailed model performance or mechanism proof.
