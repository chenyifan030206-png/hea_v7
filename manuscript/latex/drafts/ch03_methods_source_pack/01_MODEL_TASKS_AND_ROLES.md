# 01_MODEL_TASKS_AND_ROLES.md — Model Tasks and Evidence-Line Roles

## Evidence-line to task mapping

The multi-objective collaborative screening framework integrates five evidence lines. Each is supported by one or more ML tasks:

| Evidence line | Task(s) | Task type | Role in screening |
|---|---|---|---|
| **Strengthening benefit** | `performance_hv_regression` | Regression (HV) | Continuous hardness/strengthening-potential signal |
| | `performance_hv_high_cls` | Binary classification | High-hardness threshold satisfaction |
| **Strength threshold** | `performance_ys_high_cls` | Binary classification | Yield-strength sufficiency gate |
| | `performance_uts_high_cls` | Binary classification | Ultimate-tensile-strength sufficiency gate |
| **Ductility safety** | `performance_elong_good_cls` | Binary classification | Ductility-informed safety signal (not direct elongation prediction) |
| **Phase compatibility** | `phase_risk_internal` | Multilabel classification | Phase-compatibility risk control (B2, Laves, Sigma, etc.) |
| **Applicability domain** | (not a model task) | OOD/calibration/uncertainty indicators | Prediction-boundary marking; extrapolation awareness |

## Task definitions

### Strengthening benefit
- **HV regression:** Predicts continuous Vickers hardness from composition and descriptors. Provides a graded strengthening-potential signal.
- **HV-high classification:** Binary gate — is the predicted hardness above a defined high-hardness threshold? Used in conjunction with HV regression to identify candidates with both high continuous signal and threshold satisfaction.

### Strength threshold
- **YS-high classification:** Binary gate — does the candidate meet yield-strength sufficiency?
- **UTS-high classification:** Binary gate — does the candidate meet ultimate-tensile-strength sufficiency?

YS-high and UTS-high are correlated but distinct: a candidate may satisfy one but not the other, so both are retained as separate evidence inputs.

### Ductility safety
- **EL-good classification:** Binary gate for elongation compatibility. This is explicitly NOT a direct elongation prediction for laser-clad coatings. It functions as a ductility-informed safety signal to reduce the risk of selecting brittle or crack-sensitive candidates. Its role is conservative exclusion, not positive ductility certification.

### Phase compatibility
- **phase-risk internal:** Multilabel classification across 9 phase labels (FCC, BCC, SS, IM, B2, L12, Laves, Sigma, unknown_phase). The output is a phase-compatibility risk signal, NOT a quantitative phase fraction prediction. It helps avoid candidates with high predicted probability of detrimental phases (B2, Laves, Sigma).

### Applicability domain
- OOD indicators derived from feature-space distance and prediction-confidence proxies.
- Calibration proxies from OOF prediction metrics.
- These are prediction-boundary markers, not model certification.

## Task-role design principle

Each task provides one specific evidence function. Tasks are NOT combined into a single black-box score. The evidence lines enter the validation-composition prioritization protocol (Section 3.3) as separate, interpretable inputs.
