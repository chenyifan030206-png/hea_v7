# Codex task: expand the Chapter 4 research literature pool ONLY

Repository: `chenyifan030206-png/hea_v7`
Reference commit: `cfe8ef97eb56f9719300d48b4ed93224938845a4` (Draft PR #12, unmerged)
Planning branch: `planning/ch4-reference-pool-20261029`.

## Absolute limits

**DO NOT draft, rewrite or edit Chapter 4 text, active references.bib, any figure, table, frozen score/model, data release or experimental source. DO NOT compile PDF as a pretense of writing completion. This phase is bibliographic planning and source verification only.** Maintain current PRs unmerged.

Read: AGENTS.md, latest manuscript/PROJECT_HANDOFF_LOG.md, `.agents/skills/hea-v7-literature-discovery/SKILL.md`, `.agents/skills/hea_citation_evidence_gate/SKILL.md`, `local_skills/hea-v7-literature-writing-audit/SKILL.md` and its references.

Read these files in this folder:
1. `SECTION_CLAIM_CHAIN_AND_POOL_PLAN.md`;
2. `CANDIDATE_PUBLISHER_VERIFIED_27.csv`;
3. This `CODEX_DISCOVERY_AND_FULLTEXT_BRIEF.md`.

Then read the latest actual `manuscript/latex/sections/04_results_discussion.tex` 4.1–4.5 AND Chapters 1–3 (do not rely on the old remote PR#7). **No Chapter1–3 cited DOI may enter the new pool**, even if it is the seed PDF already uploaded. Remove duplicate DOI, title/preprint aliases across all seeds and candidate expansions. Paper names in 4.1–4.3 that reuse Chapter1–3 must be separately marked for future source-backed replacement, NOT edited now.

## Work-order / proof-specific retrieval gaps

| gap | section | what exact new evidence is missing | search expression / comparator | required gate |
|---|---|---|---|---|
| G01 | 4.1 | directly observed cross-paper missing-property/phase labels & variation in test conditions | multi-principal element alloy literature dataset phase hardness elongation incomplete labels processing | L3 for claims about mismatch, not our counts |
| G02 | 4.2 | group-disjoint and OOD evaluation versus ordinary K-fold, tail risks and calibration | materials machine learning grouped leave-composition-out validation PR AUC imbalanced | L3 methodological |
| G03 | 4.2 | phase-label rare-class PR-AUC vs micro-aggregates and false positives | HEA phase rare label multilabel ML phase classifier performance | L3 for any numerical analogy |
| G04 | 4.3 | SHAP correlated-descriptor stability, testing context versus true physical causation | shapley materials ML multicollinearity correlation local explanation caveat | L3 method |
| G05 | 4.3 | Ni-Al-Ti L12 / B2 competition under *as-built* vs *aged* state; measured TEM if claiming actual precipitates | CoCrFeNi AlTi laser deposition B2 L12 STEM XRD as built vs aged | L3/L4 only for precise microstructure |
| G06 | 4.4 | Pareto and applicability-domain trade-offs for expensive experiment validation, not equal to active learning | constrained multi objective materials BO Pareto extrapolation calibration HEA experiments | L3 |
| G07 | 4.4/4.6 | genuine local 1 at.% elemental-perturbation alloy validation vs model stability examples | high entropy alloy composition sensitivity local perturbation model experiment Fe Co | L3; no external validation of our 1 at.% scores |
| G08 | 4.5 | 316L/SS316 substrate dilution, measured powder→coating element transfer, composition-gradient sampling | FeCoNiCrAlTi clad SS316 316L dilution powder EDS mid-layer | L3/L4 for spatial/elemental numbers |
| G09 | 4.5 | cellular vs columnar growth with thermal G/R and cyclic remelting in multilayer HEA | laser cladding HEA multi-track heat accumulation G/R columnar cellular epitaxial | L3 direct processing evidence |
| G10 | 4.5 | XRD detection versus minor B2/L12/weak phase not observed; distinguish FCC-major from phase-free | laser clad FCC NiCoCrAlTi XRD weak B2 TEM detection limit | L3 microscopy plus diffraction |
| G11 | 4.6 reserved | HV0.2 middle-layer 10 fixed positions, measured tensile and actual crack/fractography | laser DED HEA tensile true vs engineering strain brittle fracture porosity defects | L3/L4 |
| G12 | 4.7 reserved | model-to-laser-coating transfer and honest iterative experimental feedback with distinct alloy domains | active learning surrogate validation experimental alloy feedback transfer learning | L3 |

## Discovery expansion and quantity

1. Use the user's supplied **unique full-text PDFs** as 6–12 citation-tree seeds; inspect the REFERENCES section, preserve original bibliographic metadata, and extract 1-hop backward + forward citing literature; extend 1 extra hop only for 2022–2026 high relevance. Track each actual edge with `seed_doi,target_doi,direction,reference_locator`. The seed itself is not automatically an admissible new paper.
2. Start with the **27 unique DOI-verified first-three-chapter-excluded candidates**. Aim for >=35 screened papers total by finding **>=8 additional genuine, independent high-IF papers**. Do NOT invent them or lower the threshold to hit a count; any failure should be an explicit remaining gap.
3. Eligibility: 2025 JCR **Journal Impact Factor >= 6** (not CiteScore); prioritize original 2022–2026 research; permit older essential source only when irreplaceable. Verified journal examples: npj Computational Materials, Acta Materialia, Materials Science and Engineering A, Journal of Alloys and Compounds, Surface and Coatings Technology, Applied Surface Science, Journal of Materials Science & Technology, Scientific Data, npj Materials Degradation. Article must have REAL DOI matching title/year/authors.
4. Upgrade **>=12 top A-priority candidates to L3 full-text** if legally accessible. User-provided PDFs may already be available in local material pool; find physical files and hash them; for other sources use publisher OA and legal institutional manuscripts. Keep paid/restricted PDF bytes out of GitHub. If blocked, label `L2 ABSTRACT_ONLY` and stop, never fabricate page details.
5. For every paper independently record alloy composition, manufacturing process, substrate, as-clad/as-cast/aged/annealed state, target output (hardness/YS/UTS/EL/phase), measured-vs-predicted, direct evidence locator (page/section/fig/table), exact claim it can support, and its limitation compared with A–D. Assess A same-alloy/process; B related experimental; C method; D adjacent; X unsupported.
6. For >6 JIF gate, retain journal name, JCR reporting year, JIF and provenance link; record unknown as `JIF_UNVERIFIED`, not passed.
7. Keep quantitative claims internal: n counts, Pareto front sizes, PR-AUC values and SHAP rankings come from frozen project sources; references support methodological precedents and independent external experiments, not internal scores.

## Mandatory deliverables (reviewable planning-only PR)

Write into `manuscript/workflow_audits/ch4_literature_pool_codex_20261029/`:
- `SOURCE_SEEDS.csv`: 6–12 user PDFs by actual path/hash/DOI and allowed access.
- `SEARCH_LOG.csv`: queries, filters, date, result counts and exclusions.
- `REFERENCE_GRAPH.csv`: source-to-target DOI edges (backward/forward).
- `VERIFIED_LIBRARY.csv`: all unique candidates, JIF proof, DOI, L0–L4 evidence, URL/full-text locator and validity.
- `CLAIM_TO_SOURCE.csv`: Section4.1–4.5 paragraph/figure → **specific** external citation(s) and rationale; no assertion that our own results were verified by those studies.
- `REPLACEMENT_FOR_CH1_3_DUPLICATES.csv`: 4.1–4.4 current over-reused citation keys and alternative source and exact claim adjustments.
- `PENDING_VERIFICATION.csv`: missing L3/L4 or insufficient alloy/process matching, priority G01–G12.
- `BIB_PROPOSALS_UNAPPLIED.bib`: only source-validated BibTeX **proposals**, NOT appended to active references.bib.
- `CITATION_POOL_REVIEW.md`: short scientific argument-chain report, evidence strength and point of manuscript insertion, GO/NO-GO per section.

Never upload ineligible papers or unsupported citation to make the pool larger. Branch must remain draft/unmerged and make no scientific/figure/data changes. Return exact sources reached, how many genuinely >=6 JIF, how many L3 verified, all exclusions/overlaps, PR link and open gaps. No PDF compilation is required because manuscript source MUST stay unchanged.
