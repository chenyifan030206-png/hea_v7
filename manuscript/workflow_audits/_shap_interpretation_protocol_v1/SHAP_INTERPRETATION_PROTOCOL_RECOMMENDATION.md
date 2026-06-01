# Part 8: SHAP Interpretation Protocol — Final Recommendation

**Date:** 2026-05-21
**Status:** Recommendation only — no plots generated, no modifications made

---

## 1. Should SHAP enter the main text?

**YES, but only with strict constraints.**

SHAP analysis can appear in Section 4.3 (Descriptor interpretation and applicability domain) as **model-behavior evidence**, NOT as mechanism proof. The framework plan explicitly allows this: "Descriptor interpretation...用于检查模型是否依赖材料上有意义的信号" (checking whether the model relies on materials-meaningful signals).

## 2. Which SHAP figure type is recommended for main text?

**Recommendation: GROUP-LEVEL SHAP contribution summary**

A single panel showing, for each task, the fraction of total |SHAP| attributable to each descriptor group (composition, physical_descriptor, active_thermo, mechanism_proxy, context). This:
- Shows the model relies primarily on physical descriptors (true)
- Makes context-feature contribution visible and interpretable (honest)
- Avoids the ranking-contamination problem of full-feature bar charts
- Is compact enough for a single main-text figure panel

**NOT recommended for main text:**
- Per-task full-feature SHAP bar charts (context contamination in 3/4 tasks)
- SHAP beeswarm/dependence plots (too dense; context features dominate visually)
- "Top 10 most important features" ranked list (misleading when context features are #1)

## 3. Which tasks can appear in main text?

| Task | Main text? | Condition |
|---|---|---|
| HV-high | **YES** — intrinsic-only SHAP | No context features in top 20; safe |
| YS-high | **NO** as full-feature | Intrinsic-only may appear in SI with caveat |
| UTS-high | **NO** as full-feature | Intrinsic-only may appear in SI with caveat |
| EL-good | **NO** as full-feature | Intrinsic-only may appear in SI with caveat |

**For main text, recommend showing:**
1. Group-level SHAP contribution bar chart (all 4 tasks)
2. Intrinsic-only top-8 features for HV-high (clean task)

## 4. Which tasks are SI only?

- Per-task intrinsic-only SHAP bar charts for YS-high, UTS-high, EL-good
- With explicit annotation: "Context features (test temperature indicators) excluded; shown in SI Figure SX"

## 5. Which SHAP should NOT be shown?

- Full-feature (including context) SHAP bar charts for YS-high, UTS-high, EL-good
- Any SHAP plot that presents context features and alloy descriptors in the same unlabeled ranking
- Any SHAP plot labeled "Model feature importance" without the "model sensitivity, not mechanism proof" caveat

## 6. Recommended figure caption language

**Safe:**
"SHAP analysis of frozen surrogate models. (a) Group-level contribution: fraction of total |SHAP| attributable to each descriptor group. Context features (test temperature, processing route) are shown separately from alloy-intrinsic descriptors. (b) Intrinsic descriptor sensitivity for HV-high classification: top features by mean |SHAP| among composition, physical, thermodynamic, and mechanism-proxy descriptors."

**Also safe:**
"SHAP values indicate model sensitivity to input features and should not be interpreted as direct causal evidence for strengthening or phase-selection mechanisms."

## 7. Forbidden figure caption language

- "SHAP analysis reveals the most important features for alloy design"
- "The model discovered that atomic radius controls hardness"
- "Feature importance ranking proves that VEC is the dominant strengthening factor"
- Any caption that does not distinguish context features from alloy-intrinsic descriptors
- Any caption implying SHAP = physical mechanism

## 8. Do we need a no-context diagnostic model?

**YES, as a sensitivity analysis only — NOT as a mainline replacement.**

A diagnostic model retrained WITHOUT context features would answer: "If we removed temperature/processing features, would the model still find meaningful alloy-intrinsic signals?"

**Boundary (strict):**
- This would be a DERIVED DIAGNOSTIC only
- Outputs go to a new audit directory labeled `derived_diagnostic_not_mainline`
- It does NOT replace the frozen mainline models
- It does NOT change VC ranking or candidate selection
- It only informs the SHAP interpretation narrative

**If approved by user:**
- Use same frozen feature sets, same CV protocol, same model families
- Exclude context-group features from training
- Compare intrinsic-only model performance vs frozen mainline
- Report as: "A diagnostic model excluding context features was trained to assess whether alloy-intrinsic descriptors alone carry predictive signal. This diagnostic model does not replace the manuscript mainline."

**If not approved:** The group-level contribution summary (Recommendation #2) already makes the context contribution visible without requiring a diagnostic model.

## 9. Implementation priority

1. **Group-level SHAP contribution summary** — can be generated immediately from existing audit data. Ready for main text.
2. **HV-high intrinsic SHAP bar chart** — can be generated from existing frozen model. Ready for main text or SI.
3. **Per-task intrinsic SHAP (SI)** — deferred until user approves placement.
4. **No-context diagnostic model** — requires user approval; do not train until authorized.

## 10. Summary verdict

**SHAP CAN enter the main text** — but only as group-level contribution + intrinsic HV-high, with explicit context-feature separation, and with "model sensitivity, not mechanism proof" language in the caption. Full-feature per-task SHAP bar charts for YS-high, UTS-high, and EL-good must NOT appear in the manuscript without context separation.
