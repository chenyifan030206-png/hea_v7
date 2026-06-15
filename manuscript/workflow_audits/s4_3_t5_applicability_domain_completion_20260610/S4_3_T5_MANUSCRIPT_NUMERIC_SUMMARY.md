# S4.3 T5 Applicability-Domain Numeric Summary for Manuscript Prose
## 2026-06-10

### 1. OOD / Domain Support — paragraph-ready summary

The applicability-domain evidence (T5) evaluates how far each candidate composition lies from the literature-derived training distribution, using PCA-based k-nearest-neighbor distances computed per task reference. Of the 75,885 virtual candidates in the Fe--Co--Ni--Cr--Al--Ti composition space (1 at.% step), **17.0% (12,927) are classified as near_domain**, **66.4% (50,388) as out_of_domain**, and **16.6% (12,570) as extreme_ood**. The T5 evidence is binned into three discrete levels mapped from OOD status: T5 = 0.75 for near_domain, T5 = 0.35 for out_of_domain, and T5 = 0.05 for extreme_ood. Among the Pareto-optimal front (rank 0, n = 978), only 12.7% of candidates are near_domain, indicating that the highest multi-objective scores tend to arise in composition regions with limited or no literature coverage. By reference profile, the exploration_boundary profile has the highest near_domain fraction (80.3%), while the high_strength profile has the lowest (7.0%). Four of the ten validation compositions (REP_01, REP_02, REP_08, REP_09, REP_10) lie in near_domain territory; the remaining six are out_of_domain and serve as boundary-exploration VCs.

### 2. Calibration — paragraph-ready summary

Isotonic probability calibration was evaluated on out-of-fold predictions for all binary and multilabel classifiers. For the four binary threshold tasks, Brier scores range from **0.058 (HV-high)** to **0.146 (EL-good)**, indicating that high-hardness and high-strength classifiers produce relatively well-calibrated probability estimates, while the ductility-safety classifier exhibits a broader transition zone consistent with the more heterogeneous strength--ductility response in literature records. All binary classifiers are calibrated via isotonic regression and are suitable for ranking and evidence-line construction, but not for hard probabilistic thresholding. For the phase-risk multilabel task, per-label Brier scores range from 0.007 (AM_present, lowest prevalence) to 0.111 (SS_only, highest prevalence), with label prevalence as the dominant driver of calibration quality. The global micro-averaged phase-risk score is used for ranking; individual label probabilities require label-specific calibration inspection.

### 3. Track A/B Convergence — paragraph-ready summary

Track A surrogate evidence and Track B boundary evidence are integrated via a robustness assessment that compares the primary model metric (Track A, e.g., PR-AUC on literature test folds) against the worst-performing domain-robustness metric (Track B, e.g., DOI generalizability, alloy-family transfer, or phase-source stability). Across the six task lines, absolute drops from Track A to worst Track B range from **0.110 (YS-high, moderate_drop)** to **0.226 (HV regression, severe_drop)**. Three tasks show severe drops (HV regression, HV-high, UTS-high), and three show moderate drops (YS-high, EL-good, phase-risk). These drops reflect the expected degradation when surrogate models are deployed beyond their literature-training distribution and motivate the use of T5 as a boundary-evidence term alongside T1--T4 surrogate scores in validation-composition prioritization. The convergence table shows that **5 of 10 VCs are in the high_response_supported class** (near_domain, high Track A, supported Track B), while 4 are classified as exploration_boundary and 2 as boundary_high_response. This stratification ensures that experimental validation spans both literature-supported and boundary-exploration composition regions.

### 4. Table of exact numbers for S4.3 citation

| Quantity | Value | Source |
|---|---|---|
| Total candidates | 75,885 | `candidate_ranking_full.csv` |
| Near-domain fraction | 17.0% (12,927/75,885) | same |
| Pareto-0 near-domain fraction | 12.7% (124/978) | `11_REP_CAND_FULL_RANKING.csv` |
| O5 bins | 0.75 (near_domain), 0.35 (out_of_domain), 0.05 (extreme_ood) | same |
| HV-high Brier | 0.0576 | `deployment_probability_calibration.csv` |
| YS-high Brier | 0.0817 | same |
| UTS-high Brier | 0.0919 | same |
| EL-good Brier | 0.1461 | same |
| HV regression Track A/B drop | 0.226 (severe) | `track_a_track_b_integrated_table.csv` |
| HV-high Track A/B drop | 0.152 (severe) | same |
| YS-high Track A/B drop | 0.110 (moderate) | same |
| UTS-high Track A/B drop | 0.199 (severe) | same |
| EL-good Track A/B drop | 0.142 (moderate) | same |
| phase-risk Track A/B drop | 0.127 (moderate) | same |
| VCs near_domain | 5/10 | `12_REP_CAND_SHORTLIST.csv` |
| VCs out_of_domain | 5/10 | same |
| REP_01 T1-T5 | 0.844, 0.945, 0.349, 0.979, 0.75 | same |
| REP_07 T1-T5 (boundary extreme) | 1.000, 0.999, 0.215, 0.223, 0.35 | same |

### 5. Claim Boundaries

- T5 is **applicability-boundary evidence**, not a Pareto objective. It constrains the review and selection of candidates from T1--T4, but is not itself maximized.
- OOD/domain scores indicate **similarity to the training/reference distribution**; they do not prove that out-of-domain candidates will fail experimentally.
- Calibration describes the **reliability of probability scores as ranking signals**; it does not convert classifier probabilities into experimental truth values.
- Track B constrains **review priority and validation role assignment**; it does not replace experimental validation of any specific composition.
- No experimental phase constitution, hardness, tensile property, XRD pattern, TEM/SAED observation, or coating-composition conclusion may be inferred from T5 evidence alone.
- The numeric values in this report are derived from the REP-CAND v1 collaborative screening workflow (derived, not mainline). The manuscript mainline should use these values only after verification against the frozen VC selection table.

### Status: T5 EVIDENCE PACKAGE COMPLETE
