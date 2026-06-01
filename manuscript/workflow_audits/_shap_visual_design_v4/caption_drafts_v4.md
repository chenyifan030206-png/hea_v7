# Caption Drafts v4

## Figure A: HV-high Advanced SHAP Panel v4

**Recommended for:** Main text Section 4.3 (Descriptor interpretation and applicability domain)

**Caption:**

"Intrinsic descriptor SHAP analysis for the HV-high frozen surrogate classification model (Strengthening benefit evidence line). Left: mean |SHAP| (top axis, background bars) indicating global model sensitivity per feature, overlaid with per-sample SHAP distributions (bottom axis, colored dots). Dot color: feature value from low (deep blue) to high (muted gold). Right: SHAP dependence for the top six intrinsic descriptors (solid trend line: smoothed model sensitivity; dashed vertical: median feature value; y = 0: no-impact reference). No thresholds were fabricated. Context and test-condition descriptors were excluded from this intrinsic-descriptor view for interpretability; their contributions are documented separately in the SHAP interpretation audit (Supplementary Information). SHAP values indicate frozen-model sensitivity and should not be interpreted as causal strengthening evidence. The frozen surrogate model and candidate ranking were not modified for this analysis."

## Figure B: HV-high Dependence Grid v4

**Recommended for:** Supplementary Information

**Caption:**

"SHAP dependence grid for the top six intrinsic descriptors of the HV-high frozen surrogate model. Each panel shows SHAP value versus descriptor value for 1500 explanation samples (solid trend: smoothed model sensitivity; dashed vertical: median feature value). Context and test-condition descriptors were excluded. No thresholds were fabricated. SHAP dependence indicates model sensitivity as a function of descriptor value and should not be interpreted as a physical mechanism curve."

## Universal caption requirements

**Must include:**
1. "frozen surrogate model" — identifies the model as read-only
2. "intrinsic descriptors" — signals that context features were excluded
3. "model sensitivity" — not "feature importance"
4. "should not be interpreted as causal evidence"

**Must never include:**
1. "reveals", "discovers", "proves"
2. "controls", "causes", "determines"
3. "HPO", "Optuna", "tuned"
4. "best model" or "optimal"
5. Any implication that SHAP = physical mechanism
