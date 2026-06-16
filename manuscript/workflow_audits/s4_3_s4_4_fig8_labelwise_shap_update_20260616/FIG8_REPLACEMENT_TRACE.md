# Fig.8 Replacement Trace

Wrapper path:
- `manuscript/latex/figures/fig8/fig8.tex`

Active Fig.8 image path:
- `manuscript/latex/figures/fig8/fig8.png`
- `manuscript/latex/figures/fig8/fig8_candidate_prioritization_20260616.png` (wrapper-referenced final raster for this task)

User-confirmed panel order:
- (a) \(S_{1-4}\) response landscape
- (b) Pareto rank overlay
- (c) \(T_5\) applicability-boundary support

Backup made before replacement:
- `manuscript/workflow_audits/s4_3_s4_4_fig8_labelwise_shap_update_20260616/fig8_active_before_replacement.png`
- `manuscript/workflow_audits/s4_3_s4_4_fig8_labelwise_shap_update_20260616/fig8_active_before_replacement.psd`

Replacement operation:
- The active raster already contained the three required panels.
- No Fig.8 plotting script was run.
- No candidate data, ranks, scores, profiles, or validation compositions were recomputed or modified.
- A panel-level raster operation placed the Pareto rank overlay in the middle panel and the \(T_5\) support landscape in the right panel, matching the user-confirmed panel order.

Caption:
- Updated in `fig8.tex` to describe (a) \(S_{1-4}\), (b) Pareto rank overlay, and (c) \(T_5\) applicability-boundary support.

Wrapper change:
- The wrapper was pointed to `fig8_candidate_prioritization_20260616.png` after PDF QA showed stale same-name image embedding from `fig8.png`.
