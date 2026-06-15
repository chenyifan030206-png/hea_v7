# S4.3 Applicability Evidence Status
## 2026-06-10

### 1. File existence check

| File | Exists | Path |
|---|---|---|
| deployment_ood_reference_summary.csv | YES | `reports/deployment_ood_reference_summary.csv` |
| deployment_probability_calibration.csv | YES | `reports/deployment_probability_calibration.csv` |
| track_a_track_b_integrated_table.csv | YES | `reports/track_a_track_b_integrated_table.csv` |

### 2. Integration into Fig.7

**Not included in Fig.7.** The current Fig.7 composite image (6 panels) covers only task-wise SHAP attribution:
- (a) HV regression
- (b) HV-high
- (c) YS-high
- (d) UTS-high
- (e) EL-good
- (f) phase-risk

The OOD deployment reference, probability calibration curves, and Track A/B boundary evidence are separate applicability-domain diagnostics that complement — but are not part of — the SHAP descriptor attribution.

### 3. Recommendation

The three applicability-domain evidence files represent **T5 boundary evidence**:

- `deployment_ood_reference_summary.csv` — OOD scores for the candidate space vs. literature reference distribution. Quantifies how far candidate compositions are from the training domain.
- `deployment_probability_calibration.csv` — Probability calibration curves for binary classifiers. Quantifies prediction confidence reliability.
- `track_a_track_b_integrated_table.csv` — Integrated Track A (surrogate evidence) and Track B (boundary/applicability evidence). Provides final candidate screening convergence table.

**Recommendation for S4.3 manuscript prose:**

These three evidence types should be addressed in S4.3 text (alongside SHAP) but do not need their own full figure. Options:

1. **Short paragraph in S4.3** — Summarize OOD thresholds, calibration Brier scores, and Track B convergence in 2-3 sentences. Cite a summary table in SI if needed.
2. **SI table** — Place `track_a_track_b_integrated_table.csv` in Supplementary Information as a concise convergence summary.
3. **Separate Fig.8** — Only if the user wants OOD/calibration as a dedicated visual panel. Not recommended unless strong visual narrative needed (these are mostly tabular).

**Default recommendation: Option 1 (text paragraph) + Option 2 (SI table).**

### 4. S4.3 readiness: SHAP_READY / AD_PARTIAL

S4.3 is classified as **SHAP_READY / AD_PARTIAL**:
- SHAP: COMPLETE — all 6 task-wise panels generated, source tables traceable, Fig.7 composite exists
- Applicability domain: PARTIAL — OOD/calibration/Track B data exists but not yet integrated into manuscript prose or SI
- Citation plan: PENDING — S4.3 needs a citation plan (recommend 6-8 references covering SHAP method, HEA descriptor interpretation, and applicability domain)

### Status: SHAP READY — AD + Citations Pending
