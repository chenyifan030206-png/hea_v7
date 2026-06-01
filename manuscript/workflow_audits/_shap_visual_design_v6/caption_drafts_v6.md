# Caption Drafts v6

## Figure A: HV-high Advanced SHAP Panel v6 (main text)

**Fig. X. Intrinsic descriptor SHAP analysis for the HV-high frozen surrogate classification model (Strengthening benefit evidence line).**

Left: mean |SHAP| (top axis, warm bars with annotated values) overlaid with density-aware beeswarm showing per-sample SHAP distributions (bottom axis). Each dot represents one of 1,500 explanation samples; horizontal position indicates SHAP value for the positive (P(HV-high)) class; dot color indicates feature value from low (deep purple) to high (yellow-green), using the perceptually uniform cool-reference colormap. Right: SHAP dependence for the top six intrinsic descriptors. Each sub-panel shows SHAP value versus descriptor value, colored by predicted P(HV-high). Trend fit (solid dark line), median feature value (dashed grey vertical), and descriptive transition marker (dotted red line, defined as the point of maximum smoothed SHAP slope near the SHAP-zero crossing) are shown where applicable. This transition is a descriptive model-sensitivity marker and does not represent a physical or metallurgical threshold. Context and test-condition descriptors were excluded from this intrinsic-descriptor view; their contributions are documented separately in the SHAP interpretation audit (Supplementary Information). Feature name abbreviations are defined in the SI abbreviation table. SHAP values indicate frozen-model sensitivity and should not be interpreted as causal strengthening evidence. The frozen surrogate model and candidate ranking were not modified for this analysis.

## Figure B: HV-high Dependence Grid v6 (SI)

**Fig. SX. SHAP dependence grid for the top six intrinsic descriptors of the HV-high frozen surrogate model.**

Each panel shows SHAP value versus descriptor value for 1,500 explanation samples, colored by predicted P(HV-high) (deep purple: low; yellow-green: high). Trend fit (solid dark line), median feature value (dashed grey vertical), and descriptive transition marker (dotted red line, defined as maximum smoothed SHAP slope) are shown where applicable. This transition is descriptive and does not represent a physical threshold. Feature name abbreviations are defined in the SI abbreviation table. Context and test-condition descriptors were excluded. SHAP dependence indicates model sensitivity as a function of descriptor value and should not be interpreted as a physical mechanism curve.

## Universal requirements

**Must include:**
- "frozen surrogate model"
- "intrinsic descriptors only"
- "context/test-condition excluded from display"
- "model sensitivity, not causal mechanism proof"
- "transition is descriptive, not physical threshold" (if transition shown)
- "no model training or candidate ranking changed"

**Must never include:**
- "reveals", "discovers", "proves"
- "controls", "causes", "determines"
- "threshold" (for transition line — use "transition" or "descriptive marker")
- "HPO", "Optuna", "tuned"
- "best model", "optimal"
