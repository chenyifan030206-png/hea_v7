# Caption Drafts v3

## Figure A: HV-high Advanced SHAP Panel

**Recommended for:** Main text Section 4.3

**Caption:**

"Intrinsic descriptor SHAP analysis for the HV-high frozen surrogate classification model (Strengthening benefit evidence line). Left: global mean |SHAP| (background bars) and per-sample SHAP distribution (colored points). Point color indicates feature value (blue: low, gold: high); horizontal position indicates SHAP value for the positive class. Right: SHAP dependence for the top six intrinsic descriptors showing how model sensitivity varies with descriptor value (solid curves: rolling-mean trend; dashed vertical: median feature value; y = 0: no-impact reference). Context and test-condition descriptors were excluded from this intrinsic-descriptor view for interpretability; their contributions are documented separately in the SHAP interpretation audit. SHAP values indicate frozen-model sensitivity and should not be interpreted as causal strengthening evidence. The frozen model and candidate ranking were not modified for this analysis."

**Forbidden language in this caption:**
- "SHAP reveals feature importance ranking"
- "Feature X controls hardness"
- "High descriptor value causes strengthening"
- "The model discovered physical mechanism"
- Any implication of causal discovery

## Figure B: HV-high Dependence Grid

**Recommended for:** Supplementary Information

**Caption:**

"SHAP dependence grid for the top six intrinsic descriptors of the HV-high frozen surrogate model. Each panel: SHAP value vs. descriptor value; solid curve: rolling-mean trend; dashed vertical: median feature value; horizontal dashed: y = 0 reference. No thresholds were fabricated. Context descriptors were excluded. SHAP dependence indicates model sensitivity as a function of descriptor value and should not be interpreted as a physical mechanism curve."

## Notes on all captions

**Must always include:**
1. "frozen surrogate model" — not "trained model" or "optimized model"
2. "intrinsic descriptors" — signals context exclusion
3. "model sensitivity" — not "feature importance" or "mechanism"
4. "should not be interpreted as causal evidence"

**Must never include:**
1. "reveals", "discovers", "proves"
2. "most important features for alloy design"
3. "controls", "causes", "determines"
4. "HPO", "Optuna", "tuned"
5. "best model", "optimal hyperparameters"
