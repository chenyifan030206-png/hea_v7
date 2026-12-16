# SI translation and concise captions — delivery record

Author instruction (2026-12-16): approve concise V2 captions, upload, and translate the full Supplementary Information in one pass without further author review. Caption V2 is explicitly approved. SI is complete under delegated review waiver; no claim of author line-by-line approval of the newly translated prose.

Locked source: manuscript/latex/drafts/condensed_20261209/supplementary_information.tex @ 39d7e0d5639596a597c328e692441282575266b4, blob 7af6abd55216ca82f7d5d81644d37b06c7f58292.
English SI: supplementary_information_en.tex @ b60e4dbffafdc6da49e6e31d86e71c5ec5597372, blob b4a3dd471fa4c566bcd6d68f29981789901a4cea. Covers S1–S5, 18 subsections, all 71 Chinese prose paragraphs (approximately 3,725 English words in translated prose).
Caption registry: caption_approved_v2.json, blob efea8ddda2b6b9faee6c6613b80e5c8a2d9880f3, explicitly approved V2. All 24 captions (13 main figures, 3 main tables, 2 SI figures, 6 SI tables). The 13 main figure captions decrease from 570 to 276 words by whitespace counting (51.6%). V1 registry remains unchanged.

## Source fidelity
- 71/71 prose paragraphs translated; no remaining CJK text in the staged SI.
- All 56 cite/ref/eqref/label/input command arguments retained in order.
- All inline mathematical expressions and numeric tokens in each translated paragraph retained.
- All 31 displayed equation, align, table and figure environments match source byte-for-byte after masking the seven inline caption arguments. Table cells, formulas and labels are unchanged.
- S2 section heading follows US spelling "modeling"; title and numbering preserved.
- Explicitly preserve six inactive thermodynamic fields, feature selection on development data rather than invented nested CV, seeds 20260509/20260510/20260514/42, distinct per-seed and averaged-OOF metrics, phase-label evaluation missing-value treatment, macro AP sensitivity check, T1–T4 Pareto objectives and T5 domain assessment, distinct ordinary and perturbed scores, representative ranking, CLR/PCA/asinh display-only transformations, 10 valid indentations and one formal tensile test per alloy, signed-SHAP aggregation before absolute values and per-label attribution.
- Use the source Table 2 reference-profile identifiers (Balanced strong-tough, high-strength, ductility-safe, phase-safe, boundary-exploration). Renaming table entries or graphic labels is not part of this caption approval. The earlier figure_table_review.md remains a suggestion list, not authorization to change image pixels or table entries.
- Fig. S1 correlation-map interpretation, FDR correction and Fig. 7 gray-region meaning remain in SI prose. Fig. 3 selection score is defined in Methods/S2; model-name abbreviations removed from caption V2 should be checked against the plotted legends, definitions in the main/SI text or an abbreviation key at integration. Preserve source distinction between mean valence electron count and VEC.
- The seven inline SI captions use approved V2. Fig. S2 is loaded via the existing external wrapper in the source; figS2_approved_wrapper.tex is the exact source wrapper with only its caption replaced (source blob eae92a2c74ae2ce79be3bf033c4751a488504010; wrapper staging commit afa7ae8993ab88252aa35d82ddbf2abad270db20). Codex must substitute this caption by label at integration, retaining the figure input/graphics path and layout.
- The source preamble, xr external-document target, original figure inputs and bibliography are retained as requested. At final English assembly, point xr to the actual English main auxiliary file and apply the approved caption registry exactly once. Main source and all research assets remain untouched.
- No new calculations, independent literature audit or LaTeX compilation performed. Final integrated build and cross-reference checks remain necessary; this does not require another SI wording review.
