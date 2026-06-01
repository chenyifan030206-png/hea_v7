# Stage 1 Real-Data Plotting Compliance Check

**Date:** 2026-05-19
**Scope:** Read-only compliance check. No files modified.
**Sources audited:** 8 project files + 4 SHAP top-feature extractions from frozen models

---

## A. Feature Subset Size Plot — COMPLIANCE VERDICT

### A1. Data correctness: CORRECT
All 6 feature counts match `02_MODEL_FAMILIES_AND_HYPERPARAMETERS.csv`:
50 / 120 / 135 / 137 / 62 / 148. Source: Methods 3.2 source pack. Confidence: HIGH.

### A2. Workflow correctness: INSUFFICIENT SEMANTICS

**Problem:** The plot shows only final selected subset sizes — it does NOT show the original active feature pool size (~180 for performance tasks, ~179 for phase-risk). This makes the plot read as "6 different models use 6 different feature counts" rather than the correct narrative: **"All tasks start from a shared ~180-descriptor pool, then task-specific feature optimization reduces each to its own compact subset."**

The `static_feature_subsets()` function in `run_fullsearch.py` explicitly defines:
- **FS0_active_current** = full active pool (~180 features) — the baseline
- **FS1–FS7** = various selection methods producing reduced subsets

The current plot omits the baseline. This is a visualization semantic error, not a data error.

### A3. Recommended fix

**Redraw as before-after / retained-fraction plot:**
- Left bar: baseline pool size (180 for performance tasks, 179 for phase-risk)
- Right bar/dot: selected subset size
- Or: horizontal lollipop with a faint baseline reference line at ~180
- This expresses "task-specific feature optimization" correctly — the reader sees both where we started and where we ended.

**Decision: Redraw for Figure 1**

---

## B. SHAP Plots — COMPLIANCE VERDICT

### B1. Data correctness: CORRECT — but feature interpretation is UNSAFE

All SHAP values computed from frozen TreeExplainer models with real `X_all_active.parquet` data. Confidence: HIGH for computation, but LOW for manuscript-safe interpretation.

### B2. Workflow correctness: CRITICAL GAP — context features not distinguished

Per `feature_group()` in `run_fullsearch.py`, the project descriptor pool has 5 groups:
1. **composition** — elemental at.%
2. **physical_descriptor** — atomic radius, VEC, shear modulus, etc.
3. **active_thermo** — entropy, enthalpy, omega
4. **mechanism_proxy** — L12/B2/Laves/Sigma signals, Al/Ti ratios
5. **context** — processing, temperature, cast, anneal, route

**The Stage 1 SHAP bar charts strip feature names and do NOT group features by category.** This is a claim-boundary risk because:

**YS-high top 12:** 3 context features in top 3 positions:
- `test_temperature_C` (#1, 0.0761)
- `is_high_temperature_test` (#2, 0.0549)
- `is_room_temperature_test` (#3, 0.0424)

**UTS-high top 12:** 3 context features in top 4 positions:
- `is_room_temperature_test` (#1, 0.0323)
- `is_high_temperature_test` (#3, 0.0297)
- `test_temperature_C` (#4, 0.0282)

**EL-good top 12:** 3 context features appear:
- `test_temperature_C` (#1, 0.0325)
- `is_high_temperature_test` (#9, 0.0191)
- `is_room_temperature_test` (#12, 0.0180)

**HV-high top 12:** No context features — all physical descriptors. Clean.

### B3. Claim-boundary risk: HIGH

The Stage 1 SHAP plots, if placed in the manuscript without feature-group annotation, would risk:
1. **Readers interpreting `test_temperature_C` as an alloy mechanism** — when it's a test condition artifact
2. **The model appearing to "discover" temperature-dependent yield strength** — which is trivial physical metallurgy, not a modeling insight
3. **Violating the content verification report's explicit warning:** "SHAP解释被用作模型行为解释工具, 而不是机制证明工具" (descriptor interpretation is model-behavior evidence, not mechanism proof)

The `clean_feature_name()` function in the plotting script abbreviates feature names but does NOT add group annotations, nor does it flag context features. This makes all 4 SHAP bar charts **unsafe for manuscript use as-is**.

### B4. Visual quality and styling

Per-task bar charts are adequately styled but the comparative heatmap's feature-name abbreviations are aggressive (e.g., `metallic_radius_weighted_mean` → unclear abbreviation). Color bar is readable. Font sizes are appropriate.

### B5. SHAP placement recommendations

| Plot | Data OK? | Interpretation safe? | Visual OK? | Decision |
|---|---|---|---|---|
| SHAP HV-high (top 12) | YES | YES — no context in top 12 | Adequate | Move to SI after group annotation |
| SHAP YS-high (top 12) | YES | **NO — context #1, #2, #3** | Adequate | **Do not use** — context-dominant; requires redesign |
| SHAP UTS-high (top 12) | YES | **NO — context #1, #3, #4** | Adequate | **Do not use** — context-dominant; requires redesign |
| SHAP EL-good (top 12) | YES | **NO — context #1** | Adequate | **Do not use** — context-dominant; requires redesign |
| SHAP comparative overview | YES | **NO — mixes context with intrinsic** | Adequate | **Do not use** — inherits contamination from per-task rankings |

### B6. Required fix before manuscript use

All SHAP plots must:
1. **Color-code bars by descriptor group** (composition / physical / thermo / mechanism-proxy / context)
2. **Visibly separate context features** (gray or distinct color) from alloy-intrinsic descriptors
3. **Add a legend or annotation** explaining that context features reflect test conditions, not alloy physics
4. **Caption must state:** "SHAP values indicate model sensitivity, not physical mechanism proof"
5. **Consider excluding context features from top-N display** if the narrative is about alloy design, not test-condition extrapolation — or show them in a separate panel

---

## C. Pareto Projection — COMPLIANCE VERDICT

### C1. Data correctness: CORRECT
- O1 (Strengthening benefit) vs O4 (Phase compatibility) — correct per content verification report
- 75,885 real candidates from `08_PARETO_FRONT_ASSIGNMENT.csv`
- Pareto front membership from `pareto_front_rank` column
- 7/7 VCs matched and highlighted in gold
- No fake front curve

### C2. Workflow correctness: CORRECT
Axes label "Strengthening benefit" and "Phase compatibility" match the project's O1/O4 definitions. Not using "Strength vs. Ductility" — this is correct.

### C3. Claim-boundary risk: LOW
The legend says "Non-dominated" — this is accurate Pareto terminology. VCs are labeled as VC-1 through VC-S1 — correct manuscript-facing labels. No "best alloy" or "global optimum" language.

### C4. Visual quality: ADEQUATE FOR DRAFT, BELOW SUBMISSION STANDARD
- Point sizes and alphas are reasonable
- Legend placement is functional
- But: the color scheme could be more refined; gray background points may be too light in print
- The inset version at 3.2×2.4 inches is very compact

**Decision: Redraw for Figure 1** — data correct, visual style needs refinement for submission

---

## D. Reference-Profile Consensus Heatmap — COMPLIANCE VERDICT

### D1. Data correctness: CORRECT
- Real data from `09_REFERENCE_PROFILE_SCALARIZATION.csv` (379,425 rows)
- 7 VCs × 5 profiles with actual scalarization scores
- Profile names cleaned to manuscript-facing labels

### D2. Workflow correctness: CORRECT
- Profile names: Balanced, High-strength, Ductility-safe, Phase-conserv., Exploration — match project's 5 profiles
- Row/column orientation: VCs as rows, profiles as columns — readable

### D3. Claim-boundary risk: LOW
- Uses real scalarization scores — not fake radar
- "Phase-conserv." abbreviated from "phase_safe" — acceptable for space

### D4. Visual quality: ADEQUATE FOR DRAFT, BELOW SUBMISSION STANDARD
- Yellow-Orange-Brown (`YlOrBr`) colormap is functional but not elegant for a top journal
- Cell text is very small (5.5pt) — may be illegible at final size
- Color scale 0–1 is appropriate

**Decision: Redraw for Figure 1** — data correct, visual refinement needed

---

## E. Protection Boundary Check

| Rule | Status |
|---|---|
| No model retraining | ✓ CONFIRMED — `joblib.load` + `shap.TreeExplainer` only |
| No HPO/Optuna | ✓ CONFIRMED |
| No candidate screening rerun | ✓ CONFIRMED |
| No datasets modified | ✓ CONFIRMED |
| No models modified | ✓ CONFIRMED |
| No candidate artifacts modified | ✓ CONFIRMED |
| No SHAP artifacts modified (read-only) | ✓ CONFIRMED |
| No rankings modified | ✓ CONFIRMED |
| No frozen artifacts modified | ✓ CONFIRMED |
| No old ML outputs modified | ✓ CONFIRMED |
| No experimental files modified | ✓ CONFIRMED |
| No references.bib modified | ✓ CONFIRMED |
| No LaTeX sections modified | ✓ CONFIRMED |
| Outputs only in allowed directories | ✓ CONFIRMED — `manuscript/figures/real_data_plots_v1/` and `_real_data_plotting_v1/` |

**Protection boundary: FULLY COMPLIANT**

---

## F. Stage 1 Plot-by-Plot Verdict Table

| Plot | Data correctness | Workflow correctness | Claim-boundary risk | Visual quality | Decision |
|---|---|---|---|---|---|
| Feature subset size (inset) | CORRECT | **INSUFFICIENT** — missing baseline pool size | LOW | Adequate | **Redraw for Figure 1** |
| Feature subset size (standalone) | CORRECT | **INSUFFICIENT** — same as above | LOW | Adequate | **Redraw for Figure 1** |
| Pareto projection (inset) | CORRECT | CORRECT | LOW | Draft-level | **Redraw for Figure 1** |
| Pareto projection (standalone) | CORRECT | CORRECT | LOW | Draft-level | **Redraw for Figure 1** |
| Profile consensus (inset) | CORRECT | CORRECT | LOW | Draft-level | **Redraw for Figure 1** |
| Profile consensus (standalone) | CORRECT | CORRECT | LOW | Draft-level | **Redraw for Figure 1** |
| SHAP HV-high mean\|SHAP\| | CORRECT | CORRECT — no context in top 12 | LOW | Adequate | **Move to SI** after group annotation |
| SHAP YS-high mean\|SHAP\| | CORRECT | **UNSAFE** — context #1, #2, #3 | **HIGH** | Adequate | **Do not use** — redesign required |
| SHAP UTS-high mean\|SHAP\| | CORRECT | **UNSAFE** — context #1, #3, #4 | **HIGH** | Adequate | **Do not use** — redesign required |
| SHAP EL-good mean\|SHAP\| | CORRECT | **UNSAFE** — context #1 | **HIGH** | Adequate | **Do not use** — redesign required |
| SHAP comparative overview | CORRECT | **UNSAFE** — inherited contamination | **HIGH** | Adequate | **Do not use** — redesign required |

---

## G. Next-Stage Redraw Priority (3–4 plots only)

### Priority 1: Feature subset selection before-after plot
**What to fix:** Show baseline pool (~180) vs selected subset size for each task.
**Graphic:** Paired bar chart, or lollipop with a dashed vertical reference line at ~180.
**Why first:** This is the simplest fix and directly impacts Figure 1 inset C readability.

### Priority 2: Pareto projection v2
**What to fix:** Refine visual style — point sizes, alpha, legend, font hierarchy. Keep all data logic unchanged.
**Why second:** Data is correct; only needs visual refinement for submission. Core Figure 1 panel.

### Priority 3: Reference-profile consensus heatmap v2
**What to fix:** Improve colormap (consider `cividis` or `viridis`), adjust cell text size, refine layout.
**Why third:** Data is correct; visual refinement needed. Core Figure 1 panel.

### Priority 4: SHAP comparative overview v2 — ONLY after solving context-feature contamination
**What to fix:** 
1. Group features by descriptor category with color-coding
2. Separate context features (temperature, processing) from intrinsic alloy descriptors
3. Add clear annotation: "SHAP indicates model sensitivity, not mechanism proof"
4. Consider excluding context-dominated tasks (YS-high, UTS-high, EL-good) or showing them in a separate "data limitation" panel
**Why last:** This is the most complex fix and requires design decisions about how to handle the context-feature dominance.

---

## H. Overall Stage 1 Verdict

**Stage 1 plots CANNOT be used as manuscript figures without revision.**

The core problems are:
1. **Feature subset size plot:** Semantic gap — doesn't express "feature optimization from a shared baseline pool"
2. **SHAP plots (3 of 4 tasks):** Claim-boundary risk from context-feature contamination — `test_temperature_C` and `is_high_temperature_test` dominate YS-high, UTS-high, and EL-good SHAP rankings but are not alloy-design features
3. **Pareto and consensus plots:** Data correct but visual style below submission standard

**Data integrity:** All data sources are correct and project-authentic. No fake data was generated. The problems are in **visualization semantics** (plots don't tell the right story) and **claim-boundary safety** (SHAP could be misread as mechanism proof).

**Scripts and source trace:** Complete and auditable. All data paths documented. No protected files modified.
