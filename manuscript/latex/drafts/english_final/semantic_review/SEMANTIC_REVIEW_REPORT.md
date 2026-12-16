# English semantic and style pass | 2026-12-16

English integration base: 12fb90b7211e5437eea43d087500fcbd5b75678f (Draft PR #78). Translation reference: 749f3e328d1a460556bd422c80b2d39027cdbeb7. Locked Chinese source: 39d7e0d5639596a597c328e692441282575266b4. Author JSON: HEA_v7_English_semantic_style_patch.json, SHA-256 640959b7ee0c35c42628bef9392ae0ae5ddc8acbccb49ea96f6cab71bc7ee9be.

All ten expected translation blobs matched. Applied 71 section and two abstract replacements (73 unique matches, no skipped or unmatched items). The historical approved abstract file and translation sources remain intact; the revised abstract is separately captured. PATCH_COMPARISON.tsv identifies each exact change; SEMANTIC_TEXT.diff excludes technical cross-document path updates. No global wording substitutions.

## Semantic review

Compared the affected clauses to the locked Chinese sections. The intended changes distinguish processing states from test conditions, restore the link from single-property prediction to multi-objective screening, distinguish phase-risk penalties from labels, retain the physical comparisons for D/B/C/A and separate measured responses from literature-supported interpretations. The 6–9 pm range still uses an approximation (around); other numerical approximations and relative signals remain in context. The abstract still describes SHAP and microstructural interpretation as suggestive, not causal proof. No new phase assignment or defect-origin claim was introduced. Mechanics terms, model terms and the Conclusions’ four-part evidence chain were preserved.

Tracked full active prose (main sections/frontmatter + SI, excluding TeX comments): while 44 → 14, whereas 20 → 20, further 19 → 16. Significantly, significant, remarkably and dramatically remain absent. Deformation compatibility 1 → 2; damage accommodation 7, dislocation storage 3, elemental partitioning 8, solidification substructure(s) 3 and applicability domain (including hyphenated spelling) 19 remain. Statistics are descriptive, not word quotas.

## Conditional items: reviewed but not applied

1. FCC descriptors: SI S5.5 and frozen Data S13 distinguish `valence_electrons_weighted_mean`, `VEC` and `atomic_radius_weighted_mean`. Expanding the shortened main description requires authorization as a source-level correction.
2. A's selection rationale: frozen Data S5 confirms A/B/C T4 = 0.9786717 (each rounds to 0.979). Do not infer that A has lower risk than B/C. Retained current wording pending approval of the proposed clarification.
3. C local EDS spectra: the locked text supports local-region comparisons; no verified acquisition record for those three C spectra established the proposed summation method in this pass. Retain existing wording.
4. Tensile speed: the formal release/instrument reports did not establish crosshead speed from the recorded 0.8 mm/min description. Do not add that interpretation.
5. Captions: keep the 24 approved versions. D continues to use normalized scan position; C uses a digitized window; B/A use the first 6.96 µm. The approximation, plot abbreviations and existing image/legend suggestions remain author decisions; no caption, panel, scale or table-cell edits.

## Build and verification

Apply via apply_patchset.py (dry run by default), then run semantic_review/build.ps1 from manuscript/latex with the same Chinese asset cache location as the baseline build. Paired English AUX paths and final PDFs are isolated in build/semantic_review/. qa.py repeats the frozen-record and compiled checks. Source parity passed for numeric tokens, citation/input/label order, reference multisets and protected equation/table/figure blocks. Rechecked the 75,885 candidates, 978 first-front records, key performance metrics and authoritative tensile crosswalk. 49 main and five SI bibliography entries retain exact order. All 13 main and two SI images reuse the verified asset cache at 400 × 400 PPI; no resizing or redrawing.

Main 22 pages; SI 11. Review of all rendered pages found no new graphic displacement, clipping, overlap or blank page. All figure/table pages match the previous English build. Final logs show no undefined links/citations, fatal errors, duplicate labels, missing glyphs or overfull boxes. Main reports 25 underfull boxes; SI none. The compiled English baseline PDFs, locked Chinese manuscript, original images, references, experimental records and frozen numerical results were not overwritten. Local outputs are not uploaded to GitHub.
