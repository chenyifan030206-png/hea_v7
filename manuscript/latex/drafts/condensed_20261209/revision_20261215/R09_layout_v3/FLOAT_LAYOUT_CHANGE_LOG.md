# Layout V3 review | 2026-12-15

Baseline: Draft PR #76, 47784b0d99ac19c1340238624bc567b73d985b23; 20-page Layout V2. This pass only changes float placement and the main/SI external-document paths for the matched local build. No V2 replay and no scientific edits.

## Layout changes

- V3 replaces the V2 parameter input. It top-aligns float-only pages and retains the existing elsarticle, stfloats and placeins setup. Figure heights and margins are unchanged. Canvas extents are estimated from a white-composited thumbnail for Fig. 4/7/10–13; no crop applied.
- Removed the V2 SHAP and alloy-transition barriers. A targeted 3.4 barrier was retained after a trial showed Table 3 overtaking Fig. 8 while Fig. 7 was still pending. Methods, 3.5 and Conclusions boundaries retain their barriers. Fig. 8 then Table 3 enqueue at the start of 3.4. They remain on adjacent pages to maintain order.
- Fig. 4 and Fig. 7 prefer double-column page tops. Earlier D/B/A queue anchors reduce drift without moving paragraphs. B's Fig. 11 is one page before its first callout; the last D discussion is below the figure on p13 and B starts on p14. D/B/C/A image order is unchanged. Fig. 13 precedes the Conclusions heading, which starts below it on p16, not on a separate page.

## Measured result

Main: 19 pages, 32,708,096 bytes, SHA-256 cdb4898fd40f798efe7c052c3024c4d8b68e9dc88943fcd2f529632b43c53f34. Companion SI: 10 pages, 3,518,665 bytes, SHA-256 a1dbb278c30b1d806e901ad95b1678db0c6649d86d1b5c05b840482d7904f615. SI was incrementally rebuilt for the V3 external document destinations; its text, figures and numbering are unchanged. Main retains 49 bibliography entries, and the 13 main plus two SI scientific image objects are 400 × 400 PPI. All 13 main images reused the V2 cache with matching original-source hashes; no re-sampling or new crop.

Mean forward figure delay is 0.92 pages (V2 0.77); maximum remains two pages. The earlier Methods mention of Table 3 remains on p4. Its actual appearance is p11 next to 3.4, not a new reference error.

- p6: Fig. 4 now shares its page with text, and its image-box top offset is 0.22 pt instead of 55.76 pt.
- p7: right-column longest gap falls from 383.49 to 81.62 pt. p13: the former fully empty right column is occupied; longest gap falls from 682 to 12.61 pt.
- Fig. 7 remains on a dedicated page; it and the dedicated Fig. 6 page have image boxes within 0.22 pt of the approximate text top. Fig. 11 and Fig. 13 now share their pages with text. The former late mechanism-page gap is no longer present.
- Not all whitespace targets are met: pp8–9 have residual space beneath the large figures; on p10, the long gap is in the left rather than right column (about 450 pt). The retained 3.4 ordering and natural column break take priority over forcing this last column to fill. No blank page.

PAGE_SPACE_UTILIZATION.csv measures PyMuPDF image and line rectangles in the 81–763 pt template band, excludes page numbers and distinguishes caption/figure boxes from body lines. The blank metrics are geometric estimates; table rows count as occupied text in this estimate. Same-figure pages are paired when the page figure set matches.

## Compile and visual QA

Lightweight XeLaTeX no-PDF measurement and preview, then final latexmk/XeLaTeX/BibTeX main/SI builds until convergence. Results: zero fatal errors, unresolved references/citations, duplicated labels, missing glyphs/images or overfull boxes; 15 main underfull boxes and one inherited xeCJK font-family notice per file. All 19 main pages rendered and inspected: pp1–5 frontmatter/Methods; pp6–10 Fig. 4–8 and discussion; pp11–16 Table 3, validation, D/B/C/A and entry to Conclusions; pp17–19 conclusion and references. No visible overlap, cropping or duplicated images. Final PDF files, render sheets and logs stay local.

## Source protection

Mechanical parity against V2: prose, formulas, tables, inline figure captions, active section titles and bibliography number/key map unchanged. Fig. 4/7/8 wrappers differ only in float placement specifier. SHA-256 of the original 19-page R09 PDF and the 20-page V2 PDF remains b32559a162da1ba91a4940d99c7afebf298687607838c4951026e7d949b11200 and 4073539e89a33d96e2ef01e1d008da792640cbbfb7852e0a33c305d3dfaa33aa, respectively. Formal manuscript, existing bibliography, figures, experimental data, frozen ML results and earlier outputs unchanged; proprietary B/C derivatives not staged.
