# Five-Line SHAP Style Proposal

## Color philosophy
Low-saturation, perceptually uniform, colorblind-aware. No high-saturation defaults. No rainbow.

## Line 1 — Strengthening benefit (HV-high)

| Property | Value |
|---|---|
| Audited SHAP data? | **YES** — HV-high, full intrinsic SHAP computed |
| Can draw advanced panel? | **YES** — zero context contamination |
| Main text? | **YES** — cleanest task |
| SI? | Can supplement |
| Bar color | Muted steel blue `#3B6FA0` |
| Beeswarm colormap | Blue-grey to muted gold (custom `shap_sci`) |
| Caption caveat | "SHAP values indicate model sensitivity, not causal strengthening evidence" |

## Line 2 — Strength threshold (YS-high / UTS-high)

| Property | Value |
|---|---|
| Audited SHAP data? | **YES** — both tasks, full intrinsic SHAP computed |
| Can draw advanced panel? | **YES — intrinsic-only view** |
| Main text? | **NO** — full-feature SHAP context-dominant (context #1, #2, #3). Intrinsic-only may appear in main text ONLY with explicit context-separation annotation |
| SI? | **YES** — intrinsic-only beeswarm + dependence |
| Bar color | Muted teal `#2C8C8C` |
| Beeswarm colormap | Teal-ivory-coral (custom) |
| Caption caveat | "Full-feature SHAP is context-sensitive; this intrinsic-descriptor view excludes test-temperature indicators for interpretability" |

## Line 3 — Ductility safety (EL-good)

| Property | Value |
|---|---|
| Audited SHAP data? | **YES** — full intrinsic SHAP computed |
| Can draw advanced panel? | **YES — intrinsic-only view** |
| Main text? | **NO** — `test_temperature_C` is #1 intrinsic feature; context-sensitive |
| SI? | **YES** |
| Bar color | Muted purple `#8C6BB1` |
| Beeswarm colormap | Lavender-grey to deep purple |
| Caption caveat | "Intrinsic-descriptor view; full-feature SHAP is context-sensitive" |

## Line 4 — Phase compatibility (phase-risk)

| Property | Value |
|---|---|
| Audited SHAP data? | **NO** — not computed |
| Can draw advanced panel? | **NOT YET** — multi-output multilabel (9 phase labels); SHAP aggregation across outputs not designed |
| Main text? | **NO** |
| SI? | **NO** — requires design decision first |
| Recommended approach | Aggregate |SHAP| across 9 phase labels, select top intrinsic features, then apply advanced panel |
| Bar color | Muted amber `#D9872B` (when ready) |
| Caption caveat | "Phase-risk SHAP aggregated across 9 phase labels; each output's individual SHAP is documented in SI" |

## Line 5 — Applicability-domain boundary

| Property | Value |
|---|---|
| Audited SHAP data? | **NO** — applicability domain is not a model task |
| Can draw advanced panel? | **NO** — AD is computed from OOD/calibration indicators, not from SHAP |
| Main text? | **NO** — not appropriate for SHAP |
| SI? | **Alternative visualization recommended** (OOD distance vs. prediction confidence scatter, candidate-space AD boundary map) |
| Recommended approach | Separate AD-specific figure, not SHAP-based |

## Summary

| Line | SHAP ready? | Main text? | SI? |
|---|---|---|---|
| 1 — Strengthening benefit | YES | **YES** (prototype done) | YES |
| 2 — Strength threshold | YES (intrinsic) | Conditional | **YES** |
| 3 — Ductility safety | YES (intrinsic) | Conditional | **YES** |
| 4 — Phase compatibility | **NOT YET** | NO | After design |
| 5 — Applicability domain | **N/A** | NO | Non-SHAP viz |
