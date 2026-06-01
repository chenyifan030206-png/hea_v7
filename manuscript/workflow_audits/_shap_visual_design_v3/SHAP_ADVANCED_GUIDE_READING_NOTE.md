# SHAP Advanced Guide Reading Note

**Guide source:** Task specification (reference file `hea_v7_SHAP_advanced_visual_guide_v1.md` not found in project; proceeding with task-level specifications which define all graphical requirements)

## Q1. Left panel "mean |SHAP| bar + beeswarm" fusion — what does it express?

The fusion panel integrates two information layers on a shared y-axis:

1. **Background horizontal bars = mean |SHAP|** — global aggregate importance. Shows which features the model relies on most heavily, averaged across all explained samples.

2. **Foreground jittered scatter = per-sample SHAP values** — local distribution. Each point is one sample; horizontal position = SHAP value (impact magnitude and direction); color = feature value (low-to-high). Shows whether a feature's effect is consistently positive, consistently negative, or bimodal across samples.

**Why this fusion is superior to either alone:**
- Bar-only: loses direction and distribution
- Beeswarm-only: harder to read aggregate importance at a glance
- Fusion: reader sees both "how important" (bar length) AND "how it works" (scatter direction/spread) in one panel

## Q2. Right dependence mini-panels — what do they express?

Each panel shows SHAP value (y) vs. feature value (x) for one descriptor:
- **Scatter points** = per-sample SHAP response
- **Median vertical line** = central tendency of feature distribution
- **y=0 horizontal line** = reference (no impact)
- **LOWESS/trend line** = smoothed model sensitivity curve

This reveals whether the model's sensitivity is monotonic, threshold-like, U-shaped, or flat — without overclaiming physical mechanism.

## Q3. Why ordinary SHAP bar chart is insufficient as final main-text figure

1. No direction information — loses "does high Al+Ti push prediction up or down?"
2. No distribution — loses "is this effect consistent across all compositions?"
3. Context features and intrinsic features visually indistinguishable
4. Single-number ranking oversimplifies for a top-journal materials paper
5. Standard SHAP red-blue colormap is aesthetically incompatible with SCI manuscript style

## Q4. Why intrinsic-only SHAP view is required for this project

Per SHAP Context Risk Audit (`SHAP_CONTEXT_RISK_AUDIT.md`):
- YS-high: context features occupy positions #1, #2, #3
- UTS-high: context features occupy positions #1, #3, #4
- EL-good: `test_temperature_C` is #1

These are literature-data artifacts, not alloy-design insights. Showing them alongside intrinsic descriptors would mislead readers into thinking test temperature is an alloy composition variable. The task specification requires intrinsic-only for main text.

## Q5. What must NOT be fabricated

| Element | Why not fabricate |
|---|---|
| delta / Δ annotations | Requires real before-after comparison data |
| Threshold lines | Requires project-defined thresholds with audited source |
| Target variable color mapping | Requires `predicted_score` or `objective_score` with traceable source |
| Dependence trend direction claims | Must be computed from real SHAP data, not drawn by hand |

## Q6. What CAN be computed from real data

- Mean |SHAP| per feature (from SHAP values array)
- Per-sample SHAP scatter (from SHAP values + feature values)
- LOWESS/smoothed trend (from feature values vs. SHAP values)
- Median vertical line position (from feature value distribution)
- y=0 horizontal reference line (mathematical zero)
- Feature value color mapping (from actual feature values with 2nd–98th percentile clipping)

## Q7. What must be OMITTED if real data is absent

- Threshold lines without audited project thresholds
- Delta annotations without before-after comparison source
- Target variable coloring without `predicted_score` column
- Any line drawn by hand to "look scientific"

## Q8. Which evidence line for this prototype?

**Strengthening benefit / HV-high.** Reasons:
1. SHAP context audit confirmed zero context features in HV-high top 20
2. HV-high is a classification task with clear positive-class interpretation
3. Binary classification SHAP values are well-defined
4. Results are most immediately interpretable for materials scientists
5. Serves as the cleanest prototype before extending to other evidence lines
