# SHAP Visual Design Research for HEA_v7

## Sources consulted
1. SHAP official documentation: `shap.readthedocs.io` — `shap.plots.beeswarm`, `shap.plots.bar`, `shap.plots.heatmap`, `shap.plots.scatter` (dependence), `shap.plots.waterfall`
2. SHAP GitHub example notebooks (`shap/notebooks`)
3. Matplotlib rcParams configuration for publication-quality vector output
4. Prior HEA_v7 SHAP audits: seed stability, context risk, intrinsic descriptor summary

## Q1. Beeswarm / summary plot — what does it express?

**Expresses:** Per-sample SHAP value distribution for each feature. Each dot = one sample. X = SHAP value (impact on prediction for that sample). Color = feature value (high/low). Shows both direction (positive/negative impact) and magnitude spread.

**Best for:** Understanding HOW features influence predictions — not just "which features matter" but "in which direction and for which samples."

**Limitations:** Requires adequate horizontal space per feature. Top journals (Nature Materials, Acta Materialia) often use 8–12 features. Too many features → unreadable. Colorbar must be perceptually effective.

## Q2. Bar plot — what does it express and what are its weaknesses?

**Expresses:** Mean absolute SHAP value per feature (aggregate importance). Simple ranking.

**Weaknesses:**
- Loses sign information (does this feature push prediction up or down?)
- Loses distribution information (is the effect consistent across samples?)
- Context features and intrinsic features look identical — no visual cue that `test_temperature_C` is not an alloy design variable
- Overly simplistic for a top-journal Materials Science paper

**Best for:** Quick overview, SI supplement. NOT sufficient as the sole SHAP visualization in main text.

## Q3. Heatmap — what does it express and why not abuse it?

**Expresses:** Feature × sample matrix of SHAP values. Reveals clustering patterns.

**Limitations for HEA_v7:**
- Requires many samples to be meaningful — visually dense
- Feature names become illegible on Y axis
- Not standard in Materials Science ML papers
- Better for diagnostic exploration than for main-text communication

**Verdict:** Not recommended for HEA_v7 main text. SI diagnostic only.

## Q4. Dependence plot — what does it express?

**Expresses:** SHAP value vs. feature value for a single feature. Reveals functional form of model sensitivity. Can color by a second interacting feature.

**Best for:** 2–3 carefully chosen, physically meaningful features. Showing whether SHAP trend is monotonic, threshold-like, or interaction-dependent.

**Recommended for HEA_v7:** 2–3 dependence mini-panels in SI or as optional main-text inset, for features with clear materials-physics interpretation (e.g., Al+Ti, VEC, atomic-size mismatch).

## Q5. Which plot types suit HEA_v7 main text?

| Rank | Type | Why |
|---|---|---|
| **1** | **Beeswarm atlas (2×2)** | Shows direction + distribution + feature value; standard in Materials ML papers; interpretable by materials scientists |
| **2** | **Beeswarm + side importance** (combo) | Best single-task visualization: direction on left, importance on right |
| **3** | **Group-level contribution bar** | Already covered by intrinsic comparative v2; can supplement |

## Q6. Which plot types suit SI only?

| Type | Why SI |
|---|---|
| Full-feature bar chart | Context contamination in 3/4 tasks |
| Per-task heatmap | Too dense; diagnostic value only |
| Waterfall (single prediction) | Not generalizable to candidate screening narrative |

## Q7. Which types are NOT suitable?

| Type | Why |
|---|---|
| Force plot | Requires interactive JS; not suitable for static manuscript |
| Decision plot | Multi-sample version too dense; single-sample not generalizable |
| Default SHAP red-blue bar | Aesthetically incompatible with SCI manuscript style |
| Unfiltered full-feature beeswarm | context features dominate 3/4 tasks visually |

## Q8. Key code parameters for customization

```python
# Beeswarm
shap.plots.beeswarm(shap_values, max_display=10, show=False, color_bar=True, plot_size=(8,5))

# Bar
shap.plots.bar(shap_values, max_display=10, show=False)

# Heatmap
shap.plots.heatmap(shap_values, max_display=12, show=False)

# Dependence
shap.plots.scatter(shap_values[:, "feature_name"], color=shap_values[:, "color_feature"], show=False, alpha=0.5)

# Custom colormap
import matplotlib.pyplot as plt
cmap = plt.cm.RdYlBu_r  # or custom LinearSegmentedColormap

# Post-processing
fig, ax = plt.subplots()
# ... SHAP plot with show=False ...
ax.spines[["top","right"]].set_visible(False)
ax.set_xlabel("SHAP value", fontsize=7)
ax.tick_params(labelsize=6)
fig.savefig("output.svg", dpi=300, bbox_inches="tight")
```

## Q9. 2–3 executable figure scheme sketches

### Scheme 1: 2×2 Beeswarm Atlas (RECOMMENDED FOR MAIN TEXT)
- 4 panels: HV-high, YS-high, UTS-high, EL-good
- Each: top 8 intrinsic features, custom colormap, shared x-axis style
- Panel labels: a, b, c, d
- Caption: "Intrinsic descriptor SHAP beeswarm for frozen surrogate classification models"

### Scheme 2: HV-high Combo (RECOMMENDED FOR MAIN TEXT)
- Left panel: beeswarm top 10 intrinsic features
- Right panel: mean |SHAP| slim bar
- Shows both distribution AND importance
- Best for single-task deep dive

### Scheme 3: Dependence mini-panels (SI or optional main text)
- 3 small panels: Al+Ti, VEC, atomic-size mismatch vs. SHAP
- LOWESS trend lines, y=0 reference
- Caption: "SHAP dependence for selected intrinsic descriptors"
