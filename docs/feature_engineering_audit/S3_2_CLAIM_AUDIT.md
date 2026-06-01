# S3.2 Claim Audit — Feature Engineering Wording

## Claim 1: "以元素含量为底层的分层描述符体系"

**Verdict: SUPPORTED**

Evidence: `feature_group()` in `run_fullsearch.py` defines 5 groups. `at_{Element}` columns form the composition layer. Feature manifests show ~50 composition features and ~130 derived descriptor features. The descriptor hierarchy is flat (5 groups), not strictly layered, but "分层" is a reasonable description of the logic.

## Claim 2: "composition, physical, thermodynamic, mechanism-proxy, processing/testing context 五类描述符"

**Verdict: NEEDS REPHRASING**

Evidence: The 5 groups are real and verified. However:
- "thermodynamic" → project code uses "active_thermo". Fine as manuscript term.
- "processing/testing context" → project code uses "context". Fine.
- The group counts are: composition=50, physical_descriptor=113, active_thermo=5, mechanism_proxy=6, context=6. The vast majority are physical descriptors. The manuscript should not imply equal weight across groups.

**Recommendation:** Keep the 5-group description but note that physical descriptors form the largest group.

## Claim 3: "相关性剪枝公式 |rho(x_i,x_j)| > tau"

**Verdict: PARTIALLY SUPPORTED**

Evidence: `corr_prune()` uses `corr(method="spearman").abs()` — Spearman rank correlation, not Pearson's rho. The manuscript should say "Spearman rank correlation" or "|r_s| > tau" rather than "|rho| > tau" (which implies Pearson).

**Recommendation:** Use "Spearman rank correlation |r_s| > tau" in the manuscript.

## Claim 4: "重要性排序、扰动稳定性、交叉验证表现联合筛查"

**Verdict: PARTIALLY SUPPORTED**

Evidence:
- Importance ranking: `top_importance_subset()` uses ExtraTrees feature_importances_. SUPPORTED.
- 扰动稳定性 (perturbation stability): The `hybrid_subset()` function uses ≥2 votes across methods (consensus, not perturbation). There is no explicit bootstrap/repeated-CV stability assessment for individual features. PARTIALLY SUPPORTED.
- 交叉验证表现 (CV performance): OOF CV is used for model evaluation, not for feature subset selection directly. Subset selection uses a multi-criteria score (`selection_score = primary - 0.15*stability_penalty + 0.02*parsimony_bonus`). PARTIALLY SUPPORTED.

**Recommendation:** Replace "扰动稳定性" with "多方法共识筛选" (multi-method consensus). Note that OOF CV evaluates subset performance, not individual feature stability.

## Claim 5: "HV regression 和 HV-high 采用 importance-stability consensus"

**Verdict: NEEDS REPHRASING**

Evidence: HV regression uses FS5 (top-50 by importance). HV-high uses FS5 (top-120 by importance). Both use `top_importance_subset()` — pure importance ranking, not "importance-stability consensus." The term "stability" suggests bootstrap/repeated-CV variance which is not implemented.

**Recommendation:** Rephrase to "HV regression and HV-high use importance-ranked feature subsets selected by ExtraTrees importance scores (top-50 and top-120 respectively)."

## Claim 6: "YS-high 和 UTS-high 采用 correlation-pruned subset"

**Verdict: SUPPORTED**

Evidence: Both use FS1_correlation_pruned_t0p95. Spearman correlation pruning at threshold 0.95. Verified in final model composition.

## Claim 7: "EL-good 采用 multi-objective feature search"

**Verdict: PARTIALLY SUPPORTED**

Evidence: EL-good uses FS4 (GA pilot) which includes group-coverage penalty and parsimony. The method is described as "GA-style multi-objective pilot" in the code. It is a single guided search with multiple evaluation criteria, not a full multi-objective optimization.

**Recommendation:** Rephrase to "EL-good uses a GA-style multi-objective pilot search balancing importance rank, group coverage, and feature parsimony."

## Claim 8: "phase-risk 采用 correlation-pruned multilabel subset"

**Verdict: SUPPORTED**

Evidence: phase-risk uses FS1_correlation_pruned_t0p975. Verified in final model composition.

## Claim 9: "最终特征数 50/120/135/137/62/148"

**Verdict: SUPPORTED**

All counts verified against `02_final_model_composition.csv` and `05_selected_feature_subsets.csv`.

---

## Summary

| Claim | Status |
|---|---|
| 1. Hierarchical descriptor system | SUPPORTED |
| 2. Five descriptor groups | NEEDS REPHRASING (note uneven group sizes) |
| 3. Correlation pruning formula | PARTIALLY SUPPORTED (use Spearman, not Pearson) |
| 4. Joint screening (importance + stability + CV) | PARTIALLY SUPPORTED (consensus, not perturbation stability) |
| 5. HV tasks: importance-stability consensus | NEEDS REPHRASING (pure importance, not stability consensus) |
| 6. YS/UTS: correlation-pruned | SUPPORTED |
| 7. EL-good: multi-objective search | PARTIALLY SUPPORTED (GA pilot, not full multi-objective) |
| 8. phase-risk: correlation-pruned | SUPPORTED |
| 9. Final feature counts 50/120/135/137/62/148 | SUPPORTED |
