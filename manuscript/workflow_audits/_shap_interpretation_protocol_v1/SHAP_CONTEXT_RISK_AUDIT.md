# Part 4: Context-Feature Risk Audit

## Method

For each task, computed across 10 seeds:
- Average context features in top 10
- Average context features in top 20
- Context contribution ratio (context |SHAP| / total |SHAP| in top 20)
- Whether context features occupy top 3 positions in any seed

## Results

| Task | avg ctx top10 | avg ctx top20 | avg ctx ratio | Top3 dominated? | Full-feature in main text? | SI? |
|---|---|---|---|---|---|---|
| HV-high | 0.0 | 0.0 | 0.000 | No | **Intrinsic-only possible** | Safe |
| YS-high | 3.0 | 3.0 | 0.468 | **YES** | **DO NOT USE** | Only with explicit context separation |
| UTS-high | 3.0 | 3.0 | 0.259 | **YES** | **DO NOT USE** | Only with explicit context separation |
| EL-good | 2.0 | 3.0 | 0.189 | No | **DO NOT USE** | Only with explicit context separation |

## Per-task detailed assessment

### HV-high — SAFE
- Zero context features in top 20 across all 10 seeds
- All top features are physical descriptors (atomic radius, VEC, modulus, etc.)
- **Recommendation:** Intrinsic SHAP may be considered for main text Section 4.3. No context contamination.

### YS-high — CRITICAL
- `test_temperature_C` is the **#1 feature by a large margin** (0.076 mean |SHAP| vs #4 physical descriptor at 0.029)
- Temperature indicators dominate the model's sensitivity landscape
- This is **expected and correct physics** — yield strength IS temperature-dependent
- But the model learned this from the literature data context, not from alloy composition
- **The model is essentially telling us: "yield strength depends heavily on test temperature" — which is trivial physical metallurgy, not a screening insight**
- **Recommendation:** Do NOT show YS-high full-feature SHAP in manuscript. The dominant signal is a known physical fact, not a design discovery. Intrinsic-only SHAP (excluding temperature features) may be shown in SI with explicit caveat.

### UTS-high — SIMILAR TO YS-HIGH
- Temperature flags occupy positions #1, #3, #4
- `is_room_temperature_test` is the #1 feature
- Same interpretive issue as YS-high
- **Recommendation:** Same as YS-high — do not use in main text

### EL-good — MODERATE
- `test_temperature_C` is #1 with a modest margin over #2
- Temperature features appear but don't completely dominate
- Melting-point features (intrinsic) dominate the remaining top positions
- **Recommendation:** SI only; requires explicit context separation panel

## Key insight

The context-feature dominance is NOT a model defect. It reflects a real data artifact: the literature contains mechanical tests at different temperatures, and the model correctly identifies temperature as predictive. But for a manuscript about **alloy composition design for laser-cladding coatings** (which operate under specific thermal conditions), temperature-dominated SHAP is a data-context signal, not an alloy-design insight.

## Recommended safe interpretation language

"SHAP analysis of the frozen surrogate models reveals that test-temperature indicators dominate the sensitivity landscape for YS-high and UTS-high classification tasks, reflecting the temperature dependence of mechanical properties in the underlying literature data. Among intrinsic alloy descriptors, atomic radius mismatch, VEC, and modulus-related features show consistent model sensitivity across tasks."

## Forbidden interpretation language

"SHAP analysis proves that test temperature controls yield strength in FeCoNiCrAlTi alloys."
"Temperature is the most important design variable for high-strength HEA coatings."
"The model discovered that room-temperature testing optimizes UTS."
