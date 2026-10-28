# Section 3.5 source-preserving review — 2026-10-28

## Status
**AUTHOR-APPROVED SECTION INTEGRATED INTO ACTIVE 03_materials_methods.tex ON review/s35-polish-20261028 BRANCH; not merged, final local formal synchronization pending.** Source of previous polished manuscript text is **formal 21-page PDF extraction**, committed for audit in:
- \`manuscript/workflow_audits/s34_final_integration_20261028/formal_PDF_EXTRACTED.txt\`, search heading \`3.5. Laser-cladding validation and characterization\` (compiled from local P08 formal text)
- \`manuscript/workflow_audits/s34_final_integration_20261028/PDF_READABILITY_QA.md\` confirms local formal 3.5 and Table 4
- PR #1 retains the old Section 3.5 placeholder. On the separate review branch, the placeholder was replaced after explicit author approval. The more current formal-local P08 source must be synchronized separately by Codex.

## Scope and changes
- Reconstruct the already polished formal subsection into natural, concise Chinese while retaining its **actual reported facts**, source order, labels and units.
- A–D four validation alloys; nominal-at.% table; 316L plate; P/v laser parameters; XRD, OM/SEM, EDS, HV0.2, tensile and post-tensile SEM.
- Remove redundant planning phrases and defensive “不能/不是” statements; maintain 3.4/3.5 division.
- Do **not** use earlier historical seven-VC routes, synthetic active-learning results, or coherent nanoprecipitation mechanism.
- No merge, no change to 3.4 or bibliography, models, frozen scores, ranking, figures, images or experimental files.

## Key verified discrepancy
- Former formal manuscript says '**每组合金选取 10 个有效压痕**'.
- Source \`manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/CANDIDATE_LEVEL_EXPERIMENTAL_SUMMARY_V1.csv\` documents A/VC-4 **20** valid HV0.2 indents and B/VC-1 **10** valid HV0.2 indents (one specimen each).
- Draft now uses “按各组合金经质量检查的有效压痕数统计均值和样本标准差”; retains HV0.2 load, measurement area and method. C/D counts require candidate-level original files.

## Evidence grades
- Four nominal A–D compositions and 316L active substrate: latest \`PROJECT_HANDOFF_LOG.md\` plus frozen candidate mapping.
- 200×200×5 mm substrate, 1800 W, 5 mm/s, line energy 360 J/mm, XRD Cu-Kalpha 40 kV/40 mA, 2theta 10–90 step 0.01945 deg, 3:1 HCl:HNO3 30 s×2, EDS scanning orientations, HV 0.2kgf, tensile 1.5×2mm at 0.8mm/min and fracture SEM: **from previously polished formal manuscript's compiled PDF extraction**, not independently from instrument export / signed laboratory original. Preserve as manuscript-reported methods and flag primary-provenance needs.
- A(n=20)/B(n=10) HV0.2 source: project candidate-level audit, independently available and consistent with archived measurement CSV.
- Powder inventory route: \`experimental_feedback_candidate_route_v1_20260720/POWDER_ASSUMPTION_AND_COA_STATUS.md\` describes prealloy+elemental recipe assumptions as PROVISIONAL; no COA for original prealloy found. Do not present those assumptions as verified experimental mixing facts.

## Missing instrument/protocol metadata before formal release
1. Powder source, purity/particle size, batch numbers, actual mixing procedure and COA for FeCoNiCr prealloy.
2. Laser equipment model, beam/spot diameter, powder-feed rate, shielding gas and flow, path overlap and interlayer treatment. Author-confirmed: three cladding layers and total thickness ≥6 mm, pending original laboratory source.
3. XRD instrument/model, scan time or scan rate, specimen preparation, phase indexing criteria.
4. OM/SEM/EDS model, accelerating voltage, calibration/quantification settings; whether composition map gives quantitative at.% mean±SD.
5. HV0.2 dwell time, location spacing, C/D effective-indent counts, independent sample count per alloy.
6. Tensile gauge length, complete dogbone specimen dimensions (grip length, transition radius), strain-measurement definition, number of independent tests, applicable standard and equipment. Author-confirmed: wire-cut dogbone-shaped tensile specimens.
7. Whether formal 21-page Section 3.5 text can be recovered verbatim as \`.tex\`; currently only compiled text extraction is available in the repository.

## Cross-chapter edits excluded
- Historic S4 seven-VC prose remains outside 3.5 scope.
- The original base bibliography has preexisting Git conflict markers; do not repair by accident while writing 3.5.
- PR #1 is unmerged; new work is on an isolated follow-on review branch from PR #1 HEAD.

## Build status
The active Section 3.5 LaTeX and matching draft have now been updated on the separate review branch. The complete preceding Section 3.1–3.4 prefix was byte-identical after replacement. **No full-document compilation/PDF QA was completed during this GitHub edit.** Codex must compile and visually inspect before merge.

## Author-approved targeted changes (2026-10-28)
- Three laser-cladding layers, coating thickness ≥6 mm, and wire-cut dogbone-shaped room-temperature tensile specimens: directly authorized by the current user. The user omitted the earlier derived 360 J/mm line-energy wording; it has not been reintroduced.
- Table 4 converted to unique booktabs table with automatic cross-reference; A-D composition values preserved.
- Prior formal 21-page PDF is a different, more current baseline. Codex must synchronize the same confirmed edits into its local Section 3.5 without overwriting any unrelated local revisions.
- Old n=10-for-all HV0.2 conflict corrected by recording per-alloy valid indentation counts; archived A n=20, B n=10. C/D require original data.
- No build is claimed; audit current until compile and review complete.
