# FIGURE_PLACEMENT_QA
## 2026-06-10

### Fig.5: Feature-optimization gain
- **Wrapper**: `manuscript/latex/figures/fig5/fig5.tex`
- **Type**: `figure[!t]` (single-column, top)
- **Width**: `\columnwidth`
- **Label**: `fig:feature_optimization_gain`
- **Image**: `figures/fig5/fig5.png`
- **Image generation**: `scripts/draw_fig5a_feature_gain_only_v7.py` (two-layer: FS0 grey + gain blue)
- **Metric source**: `s4_2_fig5_plotting_layer_alignment_20260609/`
- **Placement**: S4.2 paragraph 2 (after feature engineering discussion)
- **LaTeX check**: PASS — renders in-column, caption attached

### Fig.6: Final OOF diagnostics
- **Wrapper**: `manuscript/latex/figures/fig6/fig6.tex`
- **Type**: `figure*[p]` (page-wide, float page)
- **Width**: `\textwidth`
- **Height**: `0.91\textheight` (adjusted from 0.92 to fix "Float too large" warning)
- **Label**: `fig:surrogate_oof_diagnostics`
- **Image**: `figures/fig6/fig6.png`
- **Image generation**: `scripts/shap_code_pool/generate_shap_formal_final.py`
- **Placement**: S4.2 paragraph 3 (before OOF diagnostic details)
- **LaTeX check**: PASS with height fix — no more "Float too large" warning

### Cross-reference Verification
- `\ref{fig:feature_optimization_gain}` used in S4.2 text (2 refs): VERIFIED
- `\ref{fig:surrogate_oof_diagnostics}` used in S4.2 text (6 refs): VERIFIED
- Labels are unique (confirmed by grep on main_elsevier.aux): PASS

### No Duplicate Labels
- `fig:feature_optimization_gain` — unique
- `fig:surrogate_oof_diagnostics` — unique (old `fig:surrogate_performance_readiness` removed)

### Figure File Existence
- `figures/fig5/fig5.png` — EXISTS
- `figures/fig6/fig6.png` — EXISTS
