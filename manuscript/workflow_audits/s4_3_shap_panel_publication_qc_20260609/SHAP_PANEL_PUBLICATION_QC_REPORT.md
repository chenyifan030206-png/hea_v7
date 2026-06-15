# SHAP Panel Publication QC Report

## Root cause: why left bars were green
`plot_beeswarm_importance.py` uses `from .plotting_style import BAR_COLOR` which captures
the value at import time. Monkey-patching `ps.BAR_COLOR` did NOT propagate to `pbi.BAR_COLOR`.
Fix: directly set `pbi.BAR_COLOR = style['bar_color']` etc. for ALL dependent modules.

## Styles applied
- HV-high: bar=#9C6B30, cmap_low=#4B2E83, cmap_high=#E57200 ¡ú PASS
- YS-high: bar=#2F6F8F, cmap_low=#084C61, cmap_high=#F2B134 ¡ú PASS
- UTS-high: bar=#8C2D3E, cmap_low=#2C7BB6, cmap_high=#B2182B ¡ú PASS
- EL-good: bar=#6E4A8E, cmap_low=#542788, cmap_high=#E08214 ¡ú PASS
- phase-risk: bar=#6B5A7A, cmap_low=#FFF7BC, cmap_high=#2D004B ¡ú PASS

## Dependence features
- HV-high panel 1: r_at mean (n=530, ux=350)
- HV-high panel 2: G std (n=530, ux=348)
- HV-high panel 3: r_met mean (n=530, ux=346)
- HV-high panel 4: delta (n=530, ux=369)
- YS-high panel 1: r_at mean (n=1067, ux=366)
- YS-high panel 2: r_at std (n=1067, ux=377)
- YS-high panel 3: G std (n=1067, ux=353)
- YS-high panel 4: BCC/B2 prox. (n=1067, ux=184)
- UTS-high panel 1: chi std (n=538, ux=221)
- UTS-high panel 2: r_at mean (n=538, ux=221)
- UTS-high panel 3: BCC/B2 prox. (n=538, ux=109)
- UTS-high panel 4: r_at std (n=538, ux=228)
- EL-good panel 1: r_at std (n=617, ux=241)
- EL-good panel 2: chi mean (n=617, ux=240)
- EL-good panel 3: T melt std (n=617, ux=253)
- EL-good panel 4: atomic_radius_weighted_std (n=617, ux=241)
- phase-risk panel 1: VEC mean (n=1500, ux=495)
- phase-risk panel 2: chi mean (n=1500, ux=657)
- phase-risk panel 3: G mean (n=1500, ux=685)
- phase-risk panel 4: r_at mean (n=1500, ux=673)

## Phase-risk
SHAP: multilabel global aggregation (mean|SHAP| across 9 OvR estimators).
No models, data, SHAP values, or candidate artifacts modified.
HV regression unchanged.
