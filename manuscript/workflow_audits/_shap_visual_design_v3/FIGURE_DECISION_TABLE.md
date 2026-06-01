# Figure Decision Table — Advanced SHAP v3

| Figure | Main text? | SI? | Reason | User decision needed? |
|---|---|---|---|---|
| `shap_HV_high_advanced_intrinsic_panel_v3` | **YES — Section 4.3** | YES | Cleanest task; zero context contamination; fusion of importance + distribution + dependence | No — ready for review |
| `shap_HV_high_intrinsic_dependence_grid_v3` | — | **YES** | Detailed dependence view; supplementary to main panel | No — ready for review |
| `shap_beeswarm_atlas_intrinsic_v3` (v3 earlier) | YES | YES | 2×2 atlas; good overview but less information-dense than advanced panel | Compare with advanced panel |
| `shap_HV_high_beeswarm_plus_importance_v3` (v3 earlier) | Conditional | YES | Superseded by advanced panel which integrates dependence | Deprecated if advanced panel accepted |
| `shap_intrinsic_comparative_overview_v2` (v2) | Conditional | YES | Group-level only; no distribution/direction information | Deprecated if advanced panel accepted |

## Recommendation

Use **`shap_HV_high_advanced_intrinsic_panel_v3`** as the primary main-text SHAP figure for Section 4.3. Most information-dense, best-designed SHAP visualization for HEA_v7.

For SI: dependence grid + per-task intrinsic panels (YS-high, UTS-high, EL-good) with explicit context-exclusion annotations.

## Caption drafts (advanced panel)

"Intrinsic descriptor SHAP analysis for the HV-high frozen surrogate classification model (Strengthening benefit evidence line). Left: global mean |SHAP| (background bars) and per-sample SHAP distribution (colored points). Point color indicates feature value (blue: low, gold: high); horizontal position indicates SHAP value for the positive class. Right: SHAP dependence for the top six intrinsic descriptors showing how model sensitivity varies with descriptor value (solid curves: rolling-mean trend; dashed vertical: median feature value). Context and test-condition descriptors were excluded from this intrinsic-descriptor view for interpretability; their contributions are documented separately in the SHAP interpretation audit. SHAP values indicate frozen-model sensitivity and should not be interpreted as causal strengthening evidence. The frozen model and candidate ranking were not modified for this analysis."

## Forbidden caption language
- "SHAP reveals the most important design variables"
- "Feature X controls hardness"
- "The model discovered physical mechanisms"
- "High Al+Ti causes higher hardness"
- "Temperature was removed"
- Any implication of causal discovery
