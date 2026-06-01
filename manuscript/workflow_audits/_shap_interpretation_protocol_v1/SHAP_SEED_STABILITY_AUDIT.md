# Part 2: SHAP Seed Stability Audit

**Seeds tested:** 0, 1, 2, 3, 4, 8, 16, 32, 42, 2026
**Explanation samples per seed:** 1,500
**Method:** Frozen TreeExplainer, exact Tree SHAP, no refit

## Key finding: SHAP rankings are PERFECTLY STABLE across seeds

| Task | Top-10 overlap | Top-20 overlap | Spearman rho (mean) |
|---|---|---|---|
| HV-high | 1.00 | 1.00 | 1.00 |
| YS-high | 1.00 | 1.00 | 1.00 |
| UTS-high | 1.00 | 1.00 | 1.00 |
| EL-good | 1.00 | 1.00 | 1.00 |

**All 4 tasks show perfect rank correlation (rho=1.00) across all 10 seeds.** When the model is frozen and Tree SHAP is exact, the explanation sample affects only the magnitude, not the ranking. The top-20 feature ordering is completely stable.

## Per-task stability summary

### HV-high: CLEAN — no context contamination
- Context ratio in top 20: **0.000**
- Context features in top 10: **0/10**
- All top features are physical descriptors
- **Verdict: Safe for manuscript use**

### YS-high: CRITICAL — context dominates top 3
- Context ratio in top 20: **0.468** (nearly half of total |SHAP|)
- Context features in top 10: **3/10** (positions #1, #2, #3)
- `test_temperature_C`, `is_high_temperature_test`, `is_room_temperature_test` are the TOP 3 features
- **Verdict: Full-feature SHAP must NOT appear in main text without explicit context separation**

### UTS-high: HIGH — context in top 3
- Context ratio in top 20: **0.259**
- Context features in top 10: **3/10** (positions #1, #3, #4)
- Temperature flags dominate
- **Verdict: Full-feature SHAP must NOT appear in main text without explicit context separation**

### EL-good: MODERATE — context present but not dominant
- Context ratio in top 20: **0.189**
- Context features in top 10: **2/10** (position #1 and #9)
- `test_temperature_C` is #1 but contributes less
- **Verdict: SI only; requires context flagging**

## Frequency of stable features (across 10 seeds)

### HV-high top features (10/10 seeds):
1. atomic_radius_weighted_mean (10x)
2. metallic_radius_weighted_mean (10x)
3. metallic_radius_weighted_std (10x)
4. FCC_stabilizer_sum (10x)
5. VEC (10x)
6. valence_electrons_weighted_mean (10x)
7. shear_modulus_GPa_weighted_std (10x)
8. atomic_size_mismatch_delta (10x)
9. atomic_radius_weighted_std (10x)
10. valence_electrons_weighted_std (10x)

### YS-high top features (10/10 seeds):
1. test_temperature_C (10x) — **CONTEXT**
2. is_high_temperature_test (10x) — **CONTEXT**
3. is_room_temperature_test (10x) — **CONTEXT**
4. atomic_radius_weighted_std (10x)
5. atomic_radius_weighted_mean (10x)
6. melting_point_K_weighted_std (10x)
7. shear_modulus_GPa_weighted_std (10x)
8. FCC_stabilizer_sum (10x)
9. BCC_B2_stabilizer_sum (10x)
10. bulk_modulus_GPa_weighted_std (10x)

### UTS-high top features (10/10 seeds):
1. is_room_temperature_test (10x) — **CONTEXT**
2. FCC_stabilizer_sum (10x)
3. is_high_temperature_test (10x) — **CONTEXT**
4. test_temperature_C (10x) — **CONTEXT**
5. atomic_radius_weighted_std (10x)
6. valence_electrons_weighted_mean (10x)
7. BCC_B2_stabilizer_sum (10x)
8. shear_modulus_GPa_weighted_std (10x)
9. FeCoNi_sum (10x)
10. atomic_radius_weighted_mean (10x)

### EL-good top features (10/10 seeds):
1. test_temperature_C (10x) — **CONTEXT**
2. atomic_radius_weighted_std (10x)
3. melting_point_K_weighted_std (10x)
4. melting_point_K_range (10x)
5. metallic_radius_weighted_std (10x)
6. melting_point_weighted_mean (10x)
7. melting_point_K_weighted_mean (10x)
8. electronegativity_pauling_weighted_mean (10x)
9. is_high_temperature_test (10x) — **CONTEXT**
10. metallic_radius_max (10x)

## Conclusion

**SHAP rankings are perfectly deterministic across seeds** — no randomness concern. The problem is not instability but **interpretive validity**: 3 of 4 tasks have context features that dominate or heavily influence SHAP rankings, which cannot be presented as alloy-design insights.
