# Layout V4: continue text into the long gap

Baseline: Layout V3, 1bf7b2104f91f4afe93709b8d8e0c9eb20b2f7ef. Removed the barrier before 3.4 and delayed only the Table 3 float anchor. No paragraph, caption, heading, formula, data or figure pixels changed. New main/SI cross-reference destinations keep the V3 pair intact.

V3 p10 left-column longest geometric gap measured 449.57 PDF pt. V4 p10: 16.35 pt left, 34.75 pt right. Fig. 8 and Table 3 now appear together on p10, and 3.5 text continues immediately below; Fig. 9 remains on p11. Fig. 6/7 also share their pages with prose. The Fig. 8 discussion now starts on p7, ahead of its p10 placement. SEM figures retain D/B/C/A order on pp12–15; on pp12–13 the next alloy's text continues below the outgoing figure. Conclusions starts on p16 after the last mechanism figure. The main remains 19 pages; matched SI remains 10.

Checked the rendered affected pages, exact section-text and float-block parity, main/SI citation maps, and Poppler embedded image sizes/PPI. All 13 main and 2 SI images retained 400 × 400 PPI. No undefined citation/reference, overfull box, missing glyph or fatal error. Local logs, PDFs and figure assets are not committed. Formal manuscript, original images, frozen results, data and bibliography are untouched.
