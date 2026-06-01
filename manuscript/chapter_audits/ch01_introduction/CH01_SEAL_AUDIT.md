# Chapter 1 Introduction Seal Audit

## Chapter Function

Chapter 1 should introduce the engineering validation scene, HEA/MPEA design challenge, FeCoNiCrAlTi composition-space complexity, the limitations of trial-and-error and single-objective ML, and the motivation for a multi-objective collaborative screening framework that outputs validation-priority CAND compositions for a planned 316L laser cladding validation route.

## Seal Status

**YELLOW**

## One-Sentence Judgment

The Introduction logic is structurally sealable under `Framework_v2_final`, but it still needs a verified paragraph-level citation map, final Fig. 1 text, and careful claim-boundary wording before manuscript prose should be written.

## Current Logic Chain

1. 316L laser cladding provides the engineering validation route, not the main novelty.
2. HEA/MPEA design offers large composition-space opportunity, but FeCoNiCrAlTi introduces composition, phase-compatibility, and property-balance complexity.
3. Trial-and-error is inefficient for this search space, motivating ML-assisted HEA design.
4. Single-objective ranking is insufficient because the manuscript must balance hardness/strength signals, ductility safety, phase-compatibility support, and applicability-domain warnings.
5. The manuscript therefore motivates a multi-objective collaborative screening framework.
6. The framework output is validation-priority CAND compositions, to be validated by planned 316L laser cladding and later characterization.

## Unreasonable Or Weak Logic Points

- Starting too strongly from 316L may make 316L appear as the main novelty; it must be framed as the validation carrier.
- Introducing CAND identities too early risks turning the Introduction into a Results preview.
- L1_2 motivation can be mentioned only as a verification target if verified references support precipitation-strengthened HEA logic.
- The currently available files do not include a paragraph-level citation map, so the exact claim-to-reference mapping is not yet sealed.
- Laser cladding references exist in `references.bib`, but the Introduction still needs paragraph-specific citation placement rather than a bulk citation cluster.

## Missing Evidence

- `literature/06_LITERATURE_AND_CITATION_STATUS.md`
- `source_snapshots/paragraph_level_citation_map_intro_section2.md`
- `source_snapshots/reference_map_v2.md`
- `08_CLAIM_BOUNDARY_AND_FORBIDDEN_WORDING.md`
- final Fig. 1 artwork/text/caption
- direct verified references for FeCoNiCrAlTi or CoCrFeNi-Al-Ti L1_2/gamma-prime evidence, if the Introduction needs a system-specific L1_2 motivation sentence

## Main-Text / SI / Forbidden Decision

| Item | Decision | Reason |
|---|---|---|
| HEA/MPEA design challenge | Main text | Core motivation for Chapter 1 |
| FeCoNiCrAlTi composition complexity | Main text | Defines manuscript material system |
| ML-assisted HEA design background | Main text | Required to motivate framework |
| Single-objective limitation | Main text | Required to justify collaborative screening |
| Fig. 1 framework introduction | Main text | Introduction should end by introducing Fig. 1 |
| CAND identities and full compositions | Not in Introduction; reserve for later sections | Avoid Results leakage |
| Full model metrics | SI or later Results | Not Introduction content |
| SHAP/descriptors | Not in Chapter 1 except broad mention of interpretability need | Avoid mechanism overclaim |
| Corrosion/wear | Forbidden in current main line | Not current manuscript route |
| Completed coating validation | Forbidden unless real data exists | Current status is planned/route-based |

## Final Recommendation

Chapter 1 can proceed to outline-level sealing but should not be prose-sealed until the paragraph-level citation map, Fig. 1 final text/caption, and direct L1_2 motivation citation status are confirmed. The safest next action is to finalize paragraph-by-paragraph citation placement using only verified `references.bib` keys and TODO placeholders for missing evidence.
