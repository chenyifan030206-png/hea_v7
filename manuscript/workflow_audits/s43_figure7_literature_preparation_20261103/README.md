# HEA_v7 Section 4.3: literature-first review / Figure 7 argument and citation pool

**Status:** RESEARCH_AND_CITATION_PLANNING_ONLY. **Not author-approved prose, not Codex writeback instructions.** Created 2026-11-03.

**Pinned active reference**: PR #28 commit f75c3797c13e77a641d80229b9dbd6be39e7d930. The seven-paragraph author-approved §4.2 was already integrated there; §4.3 remains the original mixed-language, citation-heavy version. This planning PR must stay Draft/unmerged.

## Four deliverables

1. `S43_DOI_CLAIM_EVIDENCE_POOL.csv`: 13 DOI-identified existing/new papers, accurate reference functions, fit and limitations, duplicates in previous chapters, L2/L3 status, and **official 2025 IF pending flags**.
2. `FIG7_ARGUMENT_AND_CITATION_PLACEMENT.md`: detailed Figure7 panel-by-panel claim map, proposed evidence positions, lessons from specific published discussion structures, minimum necessary references, and verification hazards.
3. `CODEX_RESEARCH_ONLY_S43.md`: read-only source-frozen SHAP artifact and figure audit, reference acquisition and per-sentence claim-to-paper work package; output a separate Draft PR for later author review. **No formal §4.3 writeback.**
4. `README.md`: this entry point.

## Highest priority before Chinese drafting

- Read actual SHAP rank and dependence source for **all six panels**. Former audit completely resolves mainly HV regression; it does not certify all other panels. The accessible GitHub connector did not fully return multi-megabyte Fig7 SVG text, so full plot/rank checks are still needed in local Codex.
- Prefer direct original studies: Giles et al. 2022 temperature-dependent RHEA YS SHAP; Lee et al. 2022 global vs class-local MPEA interpretation; Tao et al. 2025 multiprincipal superalloy L12-specific SHAP + experimentally validated composition rules; JMRT 2025 AlCoCrFeNiTi_x laser cladding Ti→B2/Laves. Distinguish processed states, temperature and mechanics. Keep physical strengthening theory Varvenne 2016 where specifically relevant.
- Current §4.3 has ~17 unique cited BibTeX keys and 12 \cite groups. These are not an improvement target by their count; avoid ref clutter and repeated claims used in 4.1.
- SHAP is model attribution, not physical causality or observed A–D ordered precipitates. Unknown or sparse class labels require an explicit evidence limit. VEC mapping used for individual class labels must not automatically be interpreted as the direction of the aggregated phase-risk global SHAP.

**Next user gate:** approve the literature and Figure7 argument map, then proceed to full Chinese §4.3 author review. Formal GitHub LaTeX backfill + compile requires its own explicit later authorization.
