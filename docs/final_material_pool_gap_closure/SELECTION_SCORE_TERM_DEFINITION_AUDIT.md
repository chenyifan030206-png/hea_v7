# Selection Score Term Definition Audit

## Source: `run_fullsearch.py` lines 663–679, `primary_col()` line 416–417

### Formula (verified from code)

```
selection_score = primary_for_selection - 0.15 × stability_penalty + 0.02 × parsimony_bonus
```

### Term-by-term definition

| Term | Code source | Definition |
|---|---|---|
| `primary_for_selection` | `tdf[pcol]` where `pcol = TASKS[task]["primary"] + "_mean"` | Mean of the primary metric across 2 seeds (20260509, 20260510). Each seed's metric is already aggregated from 3-fold OOF CV. |
| `stability_penalty` | `tdf.get(primary + "_std", ...).fillna(0)` | Standard deviation of the primary metric across seeds (not folds). Available as `<metric>_std` column in the aggregated benchmark summary. |
| `parsimony_bonus` | `1.0 / max(feature_count, 1)` | Inverse of the number of selected features. Fewer features → higher bonus. Max bonus for feature_count=1 is 1.0; for 50 features it's 0.02; for 148 features it's ~0.0068. |

### Weights: Fixed constants in code

- `0.15`: weight on stability penalty. No documented justification beyond standard practice.
- `0.02`: weight on parsimony bonus. No documented justification beyond standard practice.

### Primary metrics per task

| Task | Primary metric |
|---|---|
| HV regression | R² |
| HV-high | PR_AUC |
| YS-high | PR_AUC |
| UTS-high | PR_AUC |
| EL-good | PR_AUC |
| phase-risk | macro_PR_AUC |

### How the primary metric mean is computed

The `summarize_scores()` function (lines 385–413) groups benchmark rows by (task, subset_family, subset_id, model, feature_count) and applies `.agg(['mean', 'std'])` across the 2 seeds. Each seed's value is the OOF metric from 3-fold CV (single prediction per sample via `cross_val_predict`).

### S3.3 Replacement Text

If the current draft describes the selection score imprecisely, use:

"The selection score S = M - 0.15·σ + 0.02·(1/N_feat) combines the primary OOF metric M (R² for regression, PR_AUC for classification, macro PR_AUC for multilabel phase-risk) averaged across two fixed seeds, a cross-seed stability penalty σ, and a parsimony bonus proportional to the inverse of the feature count N_feat."
