# Chapter 2 / Section 2 Seal Audit

## Chapter Function

- Section name: Multi-objective collaborative screening framework.
- Function: Define the conceptual core of `Framework_v2_final`.
- Scope: Explain why FeCoNiCrAlTi candidate discovery uses multi-objective collaborative prioritization rather than single-property maximization.
- Boundary: Prepare Methods and Results without reporting detailed model metrics, CAND ranking results, or experimental validation.

## Seal Status

**YELLOW**

## One-Sentence Judgment

The Section 2 logic is necessary and compatible with the current `feature_optimized_mainline_final_innovation_seal` branch, but it should remain at skeleton/planning level until final Fig. 1 text and a compact Table 1 signal-role mapping are confirmed.

## Logic Validity

- Logically necessary after Chapter 1: yes.
- Rationale: Chapter 1 motivates the design problem; Section 2 must define the framework before Methods explain implementation.
- Core logic is valid: single-property maximization cannot safely represent hardness potential, strength potential, ductility safety, phase-compatibility support, applicability-domain indicators, and validation route.
- Current evidence source is available: final innovation seal report, model composition, performance synthesis, candidate shortlist/scores/ranking, plotting protocol, and verified bibliography.

## Unreasonable Or Weak Points

- Fig. 1 final artwork/caption was not present in the checked paths; Section 2 depends heavily on Fig. 1.
- Table 1 is conceptually needed but not yet finalized.
- The section could become too close to Methods 3.1/3.2 if it lists data processing, feature subsets, or model details.
- The section could become premature Results 4.1-4.4 if it reports task metrics, candidate ranks, or CAND composition details.
- Paragraph-level citation map for Intro/Section 2 is missing.

## Overlap With Methods

- Safe Section 2 content: conceptual signal layers, evidence roles, claim-boundary logic, Fig. 1 overview, Table 1 compact mapping.
- Move to Methods 3.1: release construction, task definitions, label construction, data harmonization.
- Move to Methods 3.2: feature subsets, model types, training/evaluation protocol, feature optimization details.
- Move to Methods 3.3: candidate-space construction, ranking protocol, score formula details.

## Premature Results Risk

- Do not report detailed metrics from `03_performance_synthesis.csv`.
- Do not list full final ranks or score values from `05_candidate_scores.csv` / `05_candidate_ranking.csv`.
- Do not present CAND compositions as discoveries in this section.
- Do not show Fig. 5, Fig. 6, Fig. 7, Table 2, or experimental validation figures here.

## Missing Evidence

- final Fig. 1 artwork/text/caption.
- finalized Table 1 signal-role table.
- `source_snapshots/paragraph_level_citation_map_intro_section2.md`.
- `source_snapshots/references.bib`.
- `08_CLAIM_BOUNDARY_AND_FORBIDDEN_WORDING.md`.
- direct confirmation from user/main planner that Section 2 should be a standalone conceptual section rather than merged into Introduction or Methods.

## Final Recommendation

- Keep Section 2 as a short conceptual bridge.
- Seal status remains **YELLOW** until Fig. 1 and Table 1 are finalized.
- It can move to Chinese skeleton writing later, but not to final prose.
- Use only verified `references.bib` keys and TODO placeholders for missing citation needs.
