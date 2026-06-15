# Fig.4 Redesign Log

**Date:** 2026-06-04

## Design evolution

### v1 (this version)
- Panel (a): 6 metric cards showing frozen model, primary metric + secondary diagnostic
- Panel (b): Compact diagnostic heatmap (tasks × metrics)
- Panel (c): Task-to-evidence mapping strip

### Rationale
- Per-sample OOF predictions not available → scatter plots and PR curves not possible
- Metric heatmap provides compact multi-metric view
- Evidence-line mapping uses consistent T1-T5 terminology

## Style decisions
- Clean white background, no 3D effects
- T1-T5 evidence-line colors: muted blues, oranges, greens, purples, greys
- Panel labels (a), (b), (c) in bold
- Consistent serif fonts matching manuscript style
- No internal audit terms in any figure text

## Forbidden terms check
- No "no-dummy"
- No "greenleaf"
- No "deconflicted"
- No "post-freeze challenger"
- No "protected artifact"
- No "internal audit"

## Color scheme
```python
COLORS = {
    "T1": "#5B8DB8",
    "T2": "#D79A52",
    "T3": "#6FA87A",
    "T4": "#8172B3",
    "T5": "#8C8C8C",
}
```
