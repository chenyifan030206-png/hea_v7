# hea_v7 plotting templates

These templates are reusable plotting skeletons only. They do not load project data, do not retrain models, and do not create scientific results.

## Files

- `matplotlib_style_hea_v7.py`: shared style helpers.
- `plot_regression_parity_template.py`: parity + residual plotting function with dummy-data demo.
- `plot_shap_summary_template.py`: placeholder wrappers for SHAP-style plots.

## Use policy

1. Copy a template into a branch-local plotting script.
2. Replace dummy arrays with real artifacts only after confirming the source path and metric provenance.
3. Export PDF/SVG plus 600 dpi PNG.
4. Do not invent metrics, SHAP values, uncertainty values, or experimental results.
5. Keep captions claim-safe.
