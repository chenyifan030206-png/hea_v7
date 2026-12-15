# 400 DPI review: second layout pass (2026-12-15)

Scope: the independent condensed draft at 07d612ddf5dab6e8cdb88145cf49ef2f83d7ee8c, Draft PR #76 / Issue #73. No R01–R09 text was reapplied. Inputs: the final R09 main/SI sources, image and page manifests, prior 19-page PDF and assets, existing graphicx measurement helper and elsarticle setup, and author-approved layout directions.

## Changes and trials

- Main layout settings are centralized in float_layout.tex, loaded after elsarticle, stfloats and placeins. No H placement, forced page breaks, negative space, font changes or margin adjustments.
- Fig. 1 and Table 1 retained. Fig. 2/3 now queue near the start of 2.3/2.4, and Table 2 queues immediately before its first weight-profile introduction. Methods floats are drained before the Results heading. Fig. 2/3 still land two pages after their first callouts and retain their original sizes.
- Fig. 4/5/7/8/9 queue at their section openings; Fig. 6 retains its anchor adjacent to its model-performance analysis. Fig. 4 and Fig. 7 caps are 0.78 and 0.77 textheight. Table 3 remains anchored to composition selection; its earlier Methods callout remains on p4, so the literal first-to-float gap increases, even though the table now sits on p11, one page after the selection discussion and before the 3.5 heading.
- Fig. 10–13 remain after their respective composition introductions and before their SEM discussion in source order. All four use 0.74 textheight. First lightweight pass exposed crossover at the SHAP/selection and overview/alloy boundaries. Added local FloatBarriers before 3.3, 3.4 and each alloy transition, in addition to the main barriers before Chapter 3, 3.5 and Conclusions. No further reduction to 0.72 was necessary.

## Actual verification

- PDF: HEA_v7_review_400dpi_layout_v2.pdf, 20 pages, 32,708,323 bytes. Prior 19-page PDF retained. Mean positive Fig. 1–13 delay: 2.46 → 0.77 pages; maximum delay: 4 → 2. Comparison is based on first body callouts in extracted PDF text and actual float pages from AUX, with Chinese 表 included for Table 3.
- Seven unchanged raster derivatives were reused. Six changed graphics (4, 7, 10–13) rendered directly from the intact original sources; source hashes match v1. pdfimages reports 400 × 400 PPI for all 13 scientific image objects. Alpha masks are not new figures.
- Source parity and AUX comparison: prose, modeled results, table contents, captions, figure/table/equation numbers and all 49 bibliography entries unchanged. SI source unchanged; its external calls use numbers, not page references, and imported label numbers and destinations are stable, so SI was not recompiled. Existing SI companion remains linked to the first review build where external links are applicable.
- Actual commands in build-layout.ps1: XeLaTeX lightweight graphicx box measurement, cached 400 DPI mapping generation, latexmk/XeLaTeX/BibTeX for the final main, then pdfinfo, pdfimages, pdftotext and pdftoppm. Zero fatal errors, undefined references or citations, duplicate labels, missing glyphs/images or overfull boxes. Main has 15 underfull and the inherited xeCJK font-family notice.
- All 20 pages rendered and inspected: pp1–5 frontmatter/Methods, Fig. 1–3 and Tables 1–2; pp6–10 Fig. 4–8 with Figure 7 alone on p9; p11 Table 3 and Fig. 9 with 3.5 overview; pp12–17 D/B/C/A in order and before Conclusions, with B and A figure-only pages; pp18–20 Conclusions and references, no mechanism floats. No blank page, repeated float, visible clipping or overlap. The right column of p13 and the end of p10 have unused space due to the boundary barriers; this is a tradeoff for keeping large figures at the requested scale and out of subsequent scientific sections.

Final CSVs in this directory. Local build logs, full page renders, QA sheets and the two review PDF versions remain in the independent build tree. No original figures, official manuscript, experimental data, models, scores, or bibliography edits.
