# S4.3 T5 Claim Boundary Report
## 2026-06-10

### 1. T5 Role in Evidence-Line System

T5 is the **applicability-boundary evidence** term in the T1--T5 evidence-line system. It is NOT a Pareto objective; it constrains review priority and validation role assignment but is not maximized during Pareto optimization.

- **T1** (hardness benefit): HV regression + HV-high → surrogate hardness response
- **T2** (strength threshold): YS-high + UTS-high → surrogate strength response
- **T3** (ductility safety): EL-good → surrogate ductility safety
- **T4** (phase compatibility): phase-risk → phase-compatibility screening signal
- **T5** (applicability boundary): OOD + calibration + Track A/B robustness → domain-support and boundary-exploration evidence

### 2. What T5 Can Support

- Classifying candidate responses as **literature-supported** vs. **boundary exploration**
- Identifying which VCs draw from composition regions with dense literature coverage vs. sparse or absent coverage
- Flagging high-response candidates that arise from model extrapolation into unobserved regions
- Guiding validation role assignment: supported VCs for confirmatory testing; boundary VCs for model-probing
- Assessing whether probability scores are calibrated enough for ranking use

### 3. What T5 Cannot Support

- **Cannot prove** that a candidate will or will not form a specific phase
- **Cannot predict** experimental hardness, strength, or ductility values
- **Cannot claim** that near_domain candidates are "safe" or "validated"
- **Cannot reject** out_of_domain candidates as "failing" — they may be novel discoveries
- **Cannot substitute** for experimental phase identification (XRD), mechanical testing (tensile/hardness), or microstructural characterization (TEM/STEM-EDS)
- **Cannot infer** coating-specific behavior (dilution, thermal history, substrate intermixing) from bulk literature OOD metrics

### 4. OOD Metric Interpretation

The OOD metric uses PCA (30 components, >99% variance retained) + RobustScaler + k-nearest-neighbor distance relative to each task's literature reference distribution.

- `near_domain`: candidate within the literature support region (knn_distance < task-specific q90 threshold)
- `out_of_domain`: candidate outside q90 but not in extreme tail
- `extreme_ood`: candidate far beyond training distribution

Threshold source: `reports/deployment_ood_reference_summary.csv` (knn_distance_q90 per task).

The OOD metric is computed in the 180-dimensional active descriptor space. It captures compositional, physical, thermodynamic, mechanism-proxy, and context descriptor displacement — NOT just composition.

### 5. Track A/B Robustness Interpretation

- **Track A**: model performance on literature test folds (standard CV metric)
- **Track B**: three degradation metrics applied to the frozen model without retraining:
  - **B1 (DOI)**: performance drop when evaluated on held-out DOI-clustered source groups
  - **B2 (Family)**: performance drop when evaluated on unseen alloy families
  - **B3 (Phase source)**: performance drop across different phase-annotation sources
- **Worst_B**: minimum of B1, B2, B3
- **Robustness**: severe_drop (>0.15), moderate_drop (0.05-0.15), mild_drop (<0.05)

Track B metrics are computed read-only from frozen models — no retraining. They characterize the expected degradation under deployment shift, which is typical for literature-derived ML in alloy design.

### 6. Calibration Interpretation

- **Isotonic calibration** is applied post-hoc to OOF predictions
- **Brier score** measures mean squared error between predicted probability and binary label
- **Ranking use recommendation**: calibration is sufficient for ranking (relative ordering) even when Brier is moderate; hard thresholding at e.g. p=0.5 should be avoided for tasks with Brier > 0.10

### 7. Rejection of Causal or Predictive Over-Interpretation

None of the following claims are supported by T5 evidence:
- "Candidate X will have hardness Y"
- "Candidate X will form phase Z"
- "Candidate X is the best alloy"
- "The model discovered the optimal composition"
- "T5 guarantees experimental success for near_domain candidates"
- "out_of_domain candidates are invalid"

### 8. Protected Artifacts Confirmation

The following were NOT modified during this T5 source package assembly:
- Frozen model pipelines (6 joblib files)
- Feature selection outputs
- Candidate predictions
- T1-T5 scores
- Pareto rank assignments
- Reference profile scalarization
- VC selections
- Experimental data

All T5 summary tables were derived read-only from existing CSV files. No model was retrained, no feature subset was changed, no ranking was recomputed.

### Status: CLAIM BOUNDARIES DEFINED
